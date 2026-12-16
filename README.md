# Verilog-A Differential Amplifier

A parameterized behavioural differential-amplifier model written in Verilog-A and simulated with OpenVAF and VACASK.

> **Scope:** This repository describes a behavioural analog model. It is not a transistor-level CMOS implementation and does not include transistor sizing, custom layout, DRC, or LVS.

## Features

- Differential-mode gain with a dominant-pole response
- Finite output resistance
- Output voltage limiting
- Input-referred offset voltage
- Common-mode feedthrough / finite CMRR
- Slew-rate limiting
- DC operating-point, AC, and transient testbenches
- Python post-processing for Bode and transient plots

## Toolchain

- Verilog-A
- OpenVAF compiler
- VACASK analog simulator
- Python 3, NumPy, Matplotlib

## Design parameters used in the testbenches

| Parameter | Nominal/test value |
|---|---:|
| Differential gain | 100 V/V |
| Dominant pole | 100 kHz |
| Output resistance | 1 kΩ |
| Output common-mode reference | 0.9 V |
| Output limits | 0.1 V to 1.7 V |
| CMRR test ratio | 10,000 (80 dB) |
| Input-offset test | 1 mV |
| Slew-rate test setting | 0.1 V/µs |

The slew-rate parameter in the model has a default value; the slew testbench overrides it to 0.1 V/µs.

## Repository layout

```text
.
├── README.md
├── diffamp.va
├── testbenches/
│   ├── diffamp_ac.sim
│   ├── diffamp_tran.sim
│   ├── diffamp_offset.sim
│   ├── diffamp_cmrr.sim
│   └── diffamp_slew.sim
├── scripts/
│   ├── plot_bode.py
│   ├── plot_tran.py
│   ├── inspect_tran.py
│   └── inspect_slew.py
└── results/
    ├── bode_plot.png
    ├── transient_plot.png
    └── (optional simulator .raw output files)
```

## Simulation flow

1. Compile the Verilog-A model using OpenVAF.
2. Run the VACASK testbenches for AC, transient, offset, CMRR, and slew-rate analyses.
3. Use the Python scripts to inspect simulation outputs and generate plots.

The exact commands and paths depend on the installed IIC-OSIC-TOOLS/VACASK environment. Keep generated simulator binaries (for example, `.osdi`) out of version control; retain the Verilog-A source.

## Verification summary

The development session reported the following measured results:

| Check | Reported result |
|---|---:|
| Low-frequency gain | approximately 100 V/V (40 dB) |
| Dominant pole | approximately 100 kHz |
| Unity-gain frequency | approximately 10 MHz |
| 10 kHz, 1 mV transient input | approximately 99.5 mV output amplitude |
| Phase difference at 10 kHz | approximately −5.71° |
| Input offset test (1 mV) | approximately 1.0 V output |
| CMRR test | approximately 80 dB |
| Slew-rate test | approximately 0.1 V/µs |

These are reported development-session measurements. Re-run the included testbenches and analysis scripts from the checked-in source to reproduce them. Do not treat this table as a substitute for committed raw data or plots.

## Notes on reproducibility

- The simulation testbenches and Python scripts should be committed from the actual working directory.
- Raw `.raw` files are simulator-generated and may be environment/version dependent; include them only when useful for reproducibility.
- The plots should be regenerated from the corresponding latest raw files.
- Check that each plot reflects the intended test condition before publishing it.

## License

No license has been selected yet. All rights reserved by default unless a license is added explicitly.
