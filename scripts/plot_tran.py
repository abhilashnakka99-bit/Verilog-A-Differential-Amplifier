import sys
import numpy as np
import matplotlib.pyplot as plt

# 1. Locate VACASK raw-file reader
sys.path.insert(
    0,
    "/foss/tools/vacask/lib/vacask/python"
)

from rawfile import rawread

# 2. Read transient simulation data
data = rawread("tran1.raw").get()

# 3. Extract simulation signals
time = np.real(
    data.data[:, data.names.index("time")]
)

vinp = np.real(
    data.data[:, data.names.index("inp")]
)

vinn = np.real(
    data.data[:, data.names.index("inn")]
)

vout = np.real(
    data.data[:, data.names.index("out")]
)

# 4. Calculate differential input and output variation
vin_diff = (vinp - vinn) * 1000
vout_ac = (vout - 0.9) * 1000

# Convert time from seconds to microseconds
time_us = time * 1e6

# 5. Exclude initial startup period for amplitude measurement
steady_state = time >= 50e-6

input_amplitude = (
    np.max(vin_diff[steady_state])
    - np.min(vin_diff[steady_state])
) / 2

output_amplitude = (
    np.max(vout_ac[steady_state])
    - np.min(vout_ac[steady_state])
) / 2

measured_gain = output_amplitude / input_amplitude

print("\nTRANSIENT ANALYSIS RESULTS")
print("--------------------------------")
print(f"Input amplitude:  {input_amplitude:.3f} mV")
print(f"Output amplitude: {output_amplitude:.3f} mV")
print(f"Measured gain:    {measured_gain:.3f} V/V")

# 6. Plot input and output waveforms
plt.figure(figsize=(11, 6))

plt.plot(
    time_us,
    vin_diff,
    label="Differential Input"
)

plt.plot(
    time_us,
    vout_ac,
    label="Amplifier Output"
)

plt.xlabel("Time (microseconds)")
plt.ylabel("Voltage (mV)")

plt.title("CMOS Differential Amplifier - Transient Response")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("transient_plot.png", dpi=150)

print("\nPlot saved as transient_plot.png")

# 7. Measure phase difference using sine-wave fitting

# Use only steady-state data after 50 microseconds
t = time[steady_state]

# Known input frequency
frequency_hz = 10000

omega = 2 * np.pi * frequency_hz

# Fit a sine wave:
# y = DC + a*sin(wt) + b*cos(wt)

matrix = np.column_stack([
    np.ones_like(t),
    np.sin(omega * t),
    np.cos(omega * t)
])

# Fit input signal
input_coeff = np.linalg.lstsq(
    matrix,
    (vinp - vinn)[steady_state],
    rcond=None
)[0]

# Fit output signal
output_coeff = np.linalg.lstsq(
    matrix,
    (vout - 0.9)[steady_state],
    rcond=None
)[0]

# Calculate phase angles
input_phase = np.degrees(
    np.arctan2(input_coeff[2], input_coeff[1])
)

output_phase = np.degrees(
    np.arctan2(output_coeff[2], output_coeff[1])
)

# Calculate relative phase
phase_difference = (
    (output_phase - input_phase + 180) % 360
) - 180

# Calculate time delay
time_delay = (
    abs(phase_difference) / 360
) / frequency_hz

print(f"Input phase: {input_phase:.3f} degrees")
print(f"Output phase: {output_phase:.3f} degrees")
print(f"Phase difference: {phase_difference:.3f} degrees")
print(f"Time delay: {time_delay * 1e6:.3f} microseconds")
