# Testbenches

The testbenches in this folder exercise the behavioural Verilog-A differential amplifier with VACASK.

| File | Analysis | Test condition |
|---|---|---|
| `diffamp_ac.sim` | Operating point + AC | 1 mV differential AC input, sweep from 1 Hz to 100 MHz |
| `diffamp_tran.sim` | Transient | 10 kHz sine input, actual amplitude 8 mV, 300 µs stop time |
| `diffamp_offset.sim` | Operating point | Equal 0.9 V inputs, 1 mV input-referred offset |
| `diffamp_cmrr.sim` | Operating point | Equal 0.91 V inputs, CMRR ratio set to 10,000 |
| `diffamp_slew.sim` | Transient | 0.9 V to 0.908 V pulse, configured slew rate 0.1 V/µs |

**Important:** The comment in `diffamp_tran.sim` says 1 mV, but the active `ampl=8m` setting is 8 mV. The resulting output approaches the 0.1 V and 1.7 V limits. Do not use that run as a small-signal linear-gain measurement.
