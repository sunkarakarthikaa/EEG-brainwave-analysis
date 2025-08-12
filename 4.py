import mne
import numpy as np
import matplotlib.pyplot as plt

# Load and filter EEG data (Alpha band)
raw = mne.io.read_raw_edf("EEG_data.edf", preload=True)
raw_alpha = raw.copy().filter(l_freq=8, h_freq=13)

# Extract data
data, times = raw_alpha[:]

# Calculate features
mean_amplitude = np.mean(data, axis=1)
power = np.sum(data ** 2, axis=1)

# Define simple thresholds (adjust these based on your data)
mean_thresh_low = 0.1
mean_thresh_high = 1.0
power_thresh_low = 10
power_thresh_high = 100

# Check for anomalies
for i, ch_name in enumerate(raw_alpha.info['ch_names']):
    mean_val = mean_amplitude[i]
    power_val = power[i]
    if mean_val < mean_thresh_low or mean_val > mean_thresh_high:
        print(f"Anomaly detected in {ch_name}: Mean amplitude {mean_val:.2f}")
    if power_val < power_thresh_low or power_val > power_thresh_high:
        print(f"Anomaly detected in {ch_name}: Power {power_val:.2f}")

# Optional: Plot Alpha waves
raw_alpha.plot(duration=10, n_channels=10, scalings='auto')
plt.show()
