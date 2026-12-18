"""GY-BNO08X: the generic BNO080/BNO085 breakout (purple board, no STEMMA QT socket).

Jared's boards are EC Buying's, Amazon B0CDGZMLPP, ordered 2026-08-31. Calipered
in inches, so the file stays in inches.

One row of ten pads runs along one long edge: VCC, GND, SCL, SDA, ADO, CS, INT,
RST, PS1, PS0. Two mounting holes sit at the corners of the opposite long edge
(the seller's photo; Jared confirmed it on the board in hand, 2026-12-18).
HOLE_EDGE_GAP is from each board edge to the NEAR EDGE of the hole, so a hole
centre is HOLE_EDGE_GAP + HOLE_DIA / 2 in from each of its two edges.

This is not the Adafruit board (bno085_breakout): narrower, bigger holes, no
sockets, and the seller's photo shows no voltage regulator, so feed it 3.3 V.
"""
UNIT = "in"
PCB_W = 0.61  # CALIPER 2026-12-18 JR
PCB_L = 1.013  # CALIPER 2026-12-18 JR
THICKNESS = 0.06  # CALIPER 2026-12-18 JR
HOLE_DIA = 0.115  # CALIPER 2026-12-18 JR
HOLE_EDGE_GAP = 0.049  # CALIPER 2026-12-18 JR
CHIP_TOP_FROM_BOARD_BOTTOM = 0.105  # CALIPER 2026-12-18 JR
