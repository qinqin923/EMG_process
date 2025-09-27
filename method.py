import pandas as pd
import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d

# 均值滤波（移动平均滤波）
def mean_filter(data, window_size=5):
    """
    对EMG数据应用均值滤波
    
    参数:
    data: pandas DataFrame - 包含EMG数据的DataFrame
    window_size: int - 滑动窗口大小
    
    返回:
    pandas DataFrame - 滤波后的EMG数据
    """
    return data.rolling(window=window_size, center=True).mean()

# 中值滤波
def median_filter(data, window_size=5):
    """
    对EMG数据应用中值滤波
    
    参数:
    data: pandas DataFrame - 包含EMG数据的DataFrame
    window_size: int - 滑动窗口大小
    
    返回:
    pandas DataFrame - 滤波后的EMG数据
    """
    # 使用pandas的rolling方法应用中值滤波
    return data.rolling(window=window_size, center=True).median()

# 高斯滤波
def gaussian_filter(data, sigma=1.0, window_size=None):
    """
    对EMG数据应用高斯滤波
    
    参数:
    data: pandas DataFrame - 包含EMG数据的DataFrame
    sigma: float - 高斯核的标准差
    window_size: int, optional - 窗口大小（默认为None，根据sigma自动计算）
    
    返回:
    pandas DataFrame - 滤波后的EMG数据
    """
    # 创建一个副本以避免修改原始数据
    filtered_data = data.copy()
    
    # 对每一列应用高斯滤波
    for col in filtered_data.columns:
        filtered_data[col] = gaussian_filter1d(filtered_data[col], sigma=sigma, mode='nearest')
    
    return filtered_data

# 双边滤波
def bilateral_filter(data, spatial_sigma=2.0, range_sigma=1.0, window_size=5):
    """
    对EMG数据应用双边滤波
    
    参数:
    data: pandas DataFrame - 包含EMG数据的DataFrame
    spatial_sigma: float - 空间域标准差
    range_sigma: float - 值域标准差
    window_size: int - 窗口大小
    
    返回:
    pandas DataFrame - 滤波后的EMG数据
    """
    # 创建一个副本以避免修改原始数据
    filtered_data = data.copy()
    
    # 对每一列应用双边滤波
    for col in filtered_data.columns:
        signal_array = filtered_data[col].values
        result = np.zeros_like(signal_array)
        n = len(signal_array)
        
        # 计算窗口半宽
        half_window = window_size // 2
        
        for i in range(n):
            # 确定窗口范围
            start = max(0, i - half_window)
            end = min(n, i + half_window + 1)
            window_indices = np.arange(start, end)
            
            # 计算空间权重（高斯核）
            spatial_weights = np.exp(-0.5 * ((window_indices - i) / spatial_sigma) ** 2)
            
            # 计算值域权重（基于像素值差异的高斯核）
            range_weights = np.exp(-0.5 * ((signal_array[window_indices] - signal_array[i]) / range_sigma) ** 2)
            
            # 组合权重
            combined_weights = spatial_weights * range_weights
            combined_weights /= np.sum(combined_weights)  # 归一化
            
            # 应用加权平均
            result[i] = np.sum(signal_array[window_indices] * combined_weights)
        
        filtered_data[col] = result
    
    return filtered_data

# 保留原有函数以保持向后兼容性
def smooth_filter(data, window_size=5):
    return median_filter(data, window_size)
