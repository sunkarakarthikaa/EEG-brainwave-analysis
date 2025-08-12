import mne
import matplotlib.pyplot as plt

# Load EEG data (you already did this)
raw = mne.io.read_raw_edf("EEG_data.edf", preload=True)

# Filter data for Alpha band (8-13 Hz)
raw_alpha = raw.copy().filter(l_freq=8, h_freq=13)

# Plot filtered Alpha waves (10 seconds, 10 channels)
raw_alpha.plot(duration=10, n_channels=10, scalings='auto')

plt.show()  # Keep plot open
