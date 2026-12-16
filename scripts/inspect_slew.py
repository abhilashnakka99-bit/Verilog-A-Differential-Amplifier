import sys
import numpy as np

# Locate VACASK raw-file reader
sys.path.insert(0, "/foss/tools/vacask/lib/vacask/python")

from rawfile import rawread

# Read transient simulation results
data = rawread("slew_tran.raw").get()

# Extract time and output voltage
time = np.real(data.data[:, data.names.index("time")])
vout = np.real(data.data[:, data.names.index("out")])

# Calculate output voltage rate of change
slew_rate = np.gradient(vout, time)

# Select rising and falling transitions
rising = (time >= 10e-6) & (time <= 20e-6)
falling = (time >= 40e-6) & (time <= 50e-6)

# Convert V/s to V/us
rise_rate = np.max(slew_rate[rising]) / 1e6
fall_rate = np.min(slew_rate[falling]) / 1e6

print("\nSLEW RATE VERIFICATION")
print("-----------------------------")
print(f"Output minimum: {np.min(vout):.6f} V")
print(f"Output maximum: {np.max(vout):.6f} V")
print(f"Maximum rising slew rate: {rise_rate:.5f} V/us")
print(f"Maximum falling slew rate: {abs(fall_rate):.5f} V/us")
print("Configured slew rate: 0.10000 V/us")
