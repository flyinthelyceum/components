"""INMP441 I2S microphone breakout: a ROUND board with two small NOTCHES (not flats).

FLATS is the distance across the two notch bottoms (12.15, 2026-12-11); the round
edge is 13.72 to 13.89 with breakaway-tab stubs, and DIA is that maximum. A cup with
flat walls at the notch distance cannot take it: only the notches are that narrow.

Measured 2026-09-14 (node-platform 2bbbd22, after c1b987b found it round).
Six pads in two rows of three, sound port at the disc centre (offset measured
at zero), package on the far face. THICKNESS is PCB plus package.
"""
UNIT = "mm"
DIA = 13.89  # CALIPER 2026-12-11 JR
FLATS = 12.15  # CALIPER 2026-12-11 JR
THICKNESS = 2.03  # CALIPER 2026-09-14 JR
PORT_OFFSET = 0.0  # CALIPER 2026-09-14 JR
PCB_THICKNESS = 0.99  # CALIPER 2026-09-14 JR
PORT_DIA = 0.76  # CALIPER 2026-09-14 JR
PAD_SPAN = 5.18  # CALIPER 2026-09-14 JR
ROW_PITCH = 8.005  # CALIPER 2026-12-14 JR
HEADER_SPACER_H = 2.61  # CALIPER 2026-12-14 JR
HEADER_SPACER_L = 7.5  # CALIPER 2026-12-14 JR
HEADER_SPACER_W = 2.5  # CALIPER 2026-12-14 JR
HEADER_SPAN_IN = 5.38  # CALIPER 2026-12-14 JR
HEADER_SPAN_OUT = 10.63  # CALIPER 2026-12-14 JR
HEADER_PIN_L = 5.55  # CALIPER 2026-12-14 JR
BACK_MAX_H = 0.9  # CALIPER 2026-12-14 JR
