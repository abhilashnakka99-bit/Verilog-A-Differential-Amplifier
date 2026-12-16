import sys

import numpy as np

sys.path.insert(0, "/foss/tools/vacask/lib/vacask/python")
from rawfile import rawread

data = rawread("slew_tran.raw").get()

time = np.real(data.data[:, data.names.index("time")])
vout = np.real(data.data[:, data.names.index("out")])

if time.size < 3:
    raise ValueError("Not enough transient samples to estimate slew rate.")

# Numerical derivative in V/s.
slew_rate_v_per_s = np.gradient(vout, time)

# Windows around the rising and falling transitions in this testbench.
rising = (time >= 10e-6) & (time <= 20e-6)
falling = (time >= 40e-6) & (time <= 50e-6)

if not np.any(rising) or not np.any(falling):
    raise ValueError("Slew measurement windows are empty; check the testbench timing.")

rise_v_per_us = np.max(slew_rate_v_per_s[rising]) / 1e6
fall_v_per_us = abs(np.min(slew_rate_v_per_s[falling])) / 1e6

print("\nSLEW-RATE VERIFICATION")
print("-----------------------------")
print(f"Output minimum: {np.min(vout):.6f} V")
print(f"Output maximum: {np.max(vout):.6f} V")
print(f"Maximum rising slew rate:  {rise_v_per_us:.5f} V/us")
print(f"Maximum falling slew rate: {fall_v_per_us:.5f} V/us")
print("Configured slew rate:      0.10000 V/us")
