"""Adafruit BNO085 9-DOF orientation IMU breakout (#4754).

Rows come from Adafruit's EAGLE board file (the DATASHEET link). Origin at a
corner; X along the length, Y across the width. Four mounting holes sit
HOLE_INSET in from each edge. The two STEMMA QT sockets are on the two short
ends, centred at QT_CENTRE_Y, their centres QT_CENTRE_FROM_END in from the end.
The chip is centred at (CHIP_X, CHIP_Y).

HOLE_DRILL is the drill, not the finished hole: the AS7341 board's plated hole
of the same drill calipered smaller (as7341_breakout.HOLE_DIA). Socket height
and board thickness are not calipered on this board.
"""
UNIT = "mm"
PCB_L = 25.4  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
PCB_W = 22.86  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
CORNER_R = 2.54  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
HOLE_INSET = 2.54  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
HOLE_DRILL = 2.5  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
QT_CENTRE_Y = 11.43  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
QT_CENTRE_FROM_END = 2.54  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
CHIP_X = 12.7  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
CHIP_Y = 12.255  # DATASHEET https://github.com/adafruit/Adafruit-BNO08x-PCB/blob/be9dc9984bb1/Adafruit_BNO08x.brd
