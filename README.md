# Verilog-A Differential Amplifier

A parameterized behavioural differential-amplifier model written in Verilog-A and simulated with OpenVAF and VACASK.

> **Scope:** This is a behavioural analog model, not a transistor-level CMOS implementation. It does not contain MOSFET sizing, transistor-level schematics, custom layout, DRC, or LVS.

## Features

- Differential-mode gain with a dominant-pole response
- Finite output resistance
- Output voltage saturation
- Input-referred offset voltage
- Finite common-mode rejection ratio (CMRR)
- Slew-rate limiting
- VACASK operating-point, AC, and transient testbenches
- Python scripts for analysing raw simulation data and generating plots

## Toolchain

- Verilog-A
- OpenVAF
- VACASK
- Python 3, NumPy, Matplotlib

## Model parameters

| Parameter | Default / configured value |
|---|---:|
| Differential gain | 100 V/V |
| Dominant pole | 100 kHz |
| Output resistance | 1 kΩ |
| Output reference | 0.9 V |
| Output limits | 0.1 V to 1.7 V |
| Input-referred offset | 0 V default; 1 mV in offset test |
| Linear CMRR ratio | 10,000 in CMRR test (80 dB) |
| Slew rate | 1 V/µs default; 0.1 V/µs in slew test |

## Repository structure

```text
.
├── README.md
├── .gitignore
├── diffamp.va
├── testbenches/
│   ├── diffamp_ac.sim
│   ├── diffamp_tran.sim
│   ├── diffamp_offset.sim
│   ├── diffamp_cmrr.sim
│   ├── diffamp_slew.sim
│   └── README.md
├── scripts/
│   ├── plot_bode.py
│   ├── plot_tran.py
│   ├── inspect_tran.py
│   └── inspect_slew.py
└── results/
    └── README.md
```

## Simulation workflow

1. Compile `diffamp.va` with OpenVAF to produce the simulator model.
2. Run the VACASK decks in `testbenches/`.
3. Run the corresponding Python analysis scripts in `scripts/` from a working directory containing the generated `.raw` files.

The scripts currently locate VACASK's `rawfile` reader at:

```text
/foss/tools/vacask/lib/vacask/python
```

Change this path when running in a different installation.

## Testbench conditions

- **AC:** 1 mV differential AC input, swept from 1 Hz to 100 MHz.
- **Transient:** 10 kHz sine input with an actual amplitude setting of 8 mV.
- **Offset:** 1 mV input-referred offset with both input pins at 0.9 V.
- **CMRR:** Both input pins at 0.91 V and `cmrr_lin=10000`.
- **Slew rate:** 0.9 V to 0.908 V pulse, with `sr=100k` (0.1 V/µs).

**Transient test note:** The comment in `diffamp_tran.sim` says 1 mV, but its active source parameter is `ampl=8m`. At this input level, the output approaches the 0.1 V and 1.7 V limits. The included transient plot is therefore a large-signal/saturation illustration, not a small-signal gain plot.

## Results

The uploaded development archive contains Bode and transient plots, along with VACASK raw data for AC, operating point, transient, offset, CMRR, and slew-rate analyses. These are run artifacts from December 16, 2026; use the checked-in testbenches and rerun the simulations to reproduce them.

The Bode plot shows approximately 40 dB low-frequency gain, a dominant pole near 100 kHz, and unity gain near 10 MHz. The transient plot is generated from the 8 mV drive condition described above.

## Limitations

This project models the amplifier's behaviour at the Verilog-A level. It is useful for behavioural simulation and testbench development, but it is not a transistor-level design and cannot be passed directly through a conventional RTL-to-GDS flow.

## License

No license has been selected yet. Add a license file if you intend to grant reuse or redistribution permissions.
