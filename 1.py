import mne
import matplotlib.pyplot as plt

# Load the EEG file
raw = mne.io.read_raw_edf("EEG_data.edf", preload=True)

# Print basic info
print(raw.info)

# Plot 10 seconds of EEG data
raw.plot(duration=10, n_channels=10, scalings='auto')

# Force the plot window to stay open
plt.show()
