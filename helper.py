import matplotlib.pyplot as plt

def contrast(emg_before_filter, emg_after_filter = None):
    plt.figure(figsize=(8, 6))
    plt.plot(emg_before_filter, color='#1f77b4', linewidth=1.5, label='Before Filter')
    if emg_after_filter is not None:
        plt.plot(emg_after_filter, color='#ff7f0e', linewidth=1.5, label='After Filter')
    plt.title('EMG Signal Before and After Filtering')
    plt.xlabel('Sample Point')
    plt.ylabel('EMG Signal Value')
    plt.ylim(-200, 1420)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

