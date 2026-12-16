# Simulation results

The uploaded development archive contains these VACASK result files:

- `ac1.raw` — AC small-signal frequency response.
- `op1.raw` — AC testbench operating point.
- `tran1.raw` — transient response.
- `offset_op.raw` — input-offset operating point.
- `cmrr_op.raw` — common-mode rejection operating point.
- `slew_tran.raw` — slew-rate transient response.

It also contains the generated plots:

- `bode_plot.png`
- `transient_plot.png`

**Repository status:** The source files and analysis scripts have been committed. The PNG plots and VACASK `.raw` files are present in the uploaded ZIP but have not been added to this GitHub repository yet.

The artifacts in the archive were generated on December 16, 2026. They are run outputs and should be associated with the exact model and testbench revision that generated them. The transient plot corresponds to an 8 mV drive condition; its output approaches the voltage limits.
