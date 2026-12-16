import sys
import numpy as np
import matplotlib.pyplot as plt

# 1. Locate the VACASK raw-file reader
sys.path.insert(0, "/foss/tools/vacask/lib/vacask/python")

from rawfile import rawread

# 2. Read AC simulation results
simulation = rawread("ac1.raw").get()

# 3. Extract frequency and voltage data
frequency = np.real(
    simulation.data[:, simulation.names.index("frequency")]
)

vinp = simulation.data[:, simulation.names.index("inp")]
vinn = simulation.data[:, simulation.names.index("inn")]
vout = simulation.data[:, simulation.names.index("out")]

# 4. Calculate differential voltage gain
vin_diff = vinp - vinn
gain = vout / vin_diff

# 5. Convert gain to decibels and calculate phase
gain_db = 20 * np.log10(np.abs(gain))
phase = np.angle(gain, deg=True)

# 6. Print selected simulation results
print("\nDIFFERENTIAL AMPLIFIER RESULTS")
print("-" * 60)
print(f"{'Frequency (Hz)':>15} {'Gain (V/V)':>15} {'Gain (dB)':>12} {'Phase':>10}")

for target in [1, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8]:

    index = np.argmin(np.abs(frequency - target))

    print(
        f"{frequency[index]:15.2f} "
        f"{abs(gain[index]):15.4f} "
        f"{gain_db[index]:12.3f} "
        f"{phase[index]:10.3f}"
    )

# 7. Generate Bode plots
fig, axes = plt.subplots(2, 1, figsize=(10, 8))

axes[0].semilogx(frequency, gain_db)
axes[0].set_title("Differential Amplifier - Bode Plot")
axes[0].set_ylabel("Gain (dB)")
axes[0].grid(True, which="both")

axes[1].semilogx(frequency, phase)
axes[1].set_xlabel("Frequency (Hz)")
axes[1].set_ylabel("Phase (degrees)")
axes[1].grid(True, which="both")

plt.tight_layout()
plt.savefig("bode_plot.png", dpi=150)

print("\nBode plot saved as bode_plot.png")
