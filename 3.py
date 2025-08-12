import mne
import numpy as np
import matplotlib.pyplot as plt

# Load EEG data
raw = mne.io.read_raw_edf("EEG_data.edf", preload=True)

# Filter Alpha band (8-13 Hz)
raw_alpha = raw.copy().filter(l_freq=8, h_freq=13)

# Plot Alpha waves
raw_alpha.plot(duration=10, n_channels=10, scalings='auto')
plt.show()

# Extract features
data, times = raw_alpha[:]

mean_amplitude = np.mean(data, axis=1)
power = np.sum(data ** 2, axis=1)

for i, ch_name in enumerate(raw_alpha.info['ch_names']):
    print(f"Channel: {ch_name}, Mean amplitude: {mean_amplitude[i]:.2f}, Power: {power[i]:.2f}")
