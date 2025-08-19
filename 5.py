import mne
import numpy as np
import matplotlib.pyplot as plt

# Load and filter EEG data (Alpha band)
raw = mne.io.read_raw_edf("C:/Users/sunka/OneDrive/Desktop/NBF/EEG-brainwave-analysis/EEG_data.edf", preload=True)

raw_alpha = raw.copy().filter(l_freq=8, h_freq=13)

# Extract data
data, times = raw_alpha[:]

# Calculate features
mean_amplitude = np.mean(data, axis=1)
power = np.sum(data ** 2, axis=1)

# Print actual mean and power values for first 5 channels
print("Feature values for first 5 channels:")
for i, ch_name in enumerate(raw_alpha.info['ch_names'][:5]):
    print(f"{ch_name} - Mean: {mean_amplitude[i]:.6f}, Power: {power[i]:.6f}")

# Define anomaly thresholds (adjust these based on your data scale)
mean_thresh_low = -0.001
mean_thresh_high = 0.001
power_thresh_low = 0.0001
power_thresh_high = 0.01

# Check for anomalies
for i, ch_name in enumerate(raw_alpha.info['ch_names']):
    mean_val = mean_amplitude[i]
    power_val = power[i]
    if mean_val < mean_thresh_low or mean_val > mean_thresh_high:
        print(f"Anomaly detected in {ch_name}: Mean amplitude {mean_val:.6f}")
    if power_val < power_thresh_low or power_val > power_thresh_high:
        print(f"Anomaly detected in {ch_name}: Power {power_val:.6f}")

# Plot only Fc5 channel (changed part)
raw_alpha.plot(picks=['Fc5.'], duration=10, scalings='auto')

plt.show()
