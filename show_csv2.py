import pandas as pd
import matplotlib.pyplot as plt

# 读取CSV文件
csv_path = r'.\data\020\two\0_action_4.csv'
df = pd.read_csv(csv_path)

# === 添加中文字体支持 ===
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']  # 设置中文字体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 读取CSV文件

# 只保留设备编号和两路肌电信号
df = df[['DeviceID', 'EMG_Raw1', 'EMG_Raw2']]

# 创建4个子图
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
colors = ['#1f77b4', '#ff7f0e']  # EMG1和EMG2的颜色
titles = ['设备 0', '设备 1', '设备 2', '设备 3']

for i, device_id in enumerate([0, 1, 2, 3]):
    # 确定子图位置
    row = i // 2
    col = i % 2
    ax = axes[row, col]
    
    # 获取设备数据
    device_data = df[df['DeviceID'] == device_id].reset_index(drop=True)
    
    # 绘制两路肌电信号
    ax.plot(device_data.index, device_data['EMG_Raw1'], 
            color=colors[0], linewidth=1.5, label='EMG1')
    ax.plot(device_data.index, device_data['EMG_Raw2'], 
            color=colors[1], linewidth=1.5, label='EMG2')
    
    # 设置子图标题和标签
    ax.set_title(titles[i], fontsize=14, fontweight='bold')
    ax.set_xlabel('采样点')
    ax.set_ylabel('肌电信号值')
    ax.legend()
    ax.grid(True, alpha=0.3)

# 调整布局并显示
plt.tight_layout()
plt.tight_layout(rect=[0, 0, 1, 0.95])  # 上边保留5%空间给标题
plt.suptitle('走路', fontsize=20, fontweight='bold')
plt.show()
plt.show()