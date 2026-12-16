# Testbenches

This folder contains the VACASK simulation decks for the model.

Included decks:

- `diffamp_tran.sim` — 10 kHz transient test with an 8 mV input amplitude (near the output swing limit).
- `diffamp_offset.sim` — DC operating point with a 1 mV input-referred offset.
- `diffamp_cmrr.sim` — common-mode test with a linear CMRR ratio of 10,000.
- `diffamp_slew.sim` — pulse-response test with the instance slew rate set to 100 kV/s (0.1 V/us).

The original AC testbench used during the development session was not available in the conversation files when this repository was populated. Add the exact validated `diffamp_ac.sim` from the local project directory rather than substituting an unverified deck.
