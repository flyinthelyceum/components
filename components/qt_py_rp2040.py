"""Adafruit QT Py RP2040 (#4900).

Every row comes from Adafruit's EAGLE board file (the DATASHEET link): outline
and part placements. Board coordinates as drawn there: origin at the corner on
the STEMMA QT end, X across the width, Y along the length toward USB-C.

USB-C: the shell is centred at (USBC_CENTRE_X, USBC_CENTRE_Y) and its front face
is USBC_BODY_FRONT beyond that centre, so it stands USBC_CENTRE_Y +
USBC_BODY_FRONT - PCB_L past the board edge. NeoPixel and STEMMA QT centres are
on the top face. Nothing here is calipered yet: board thickness and every
height are open.
"""
UNIT = "mm"
PCB_W = 17.78  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
PCB_L = 20.701  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
CORNER_R = 2.54  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
NEOPIXEL_X = 13.348  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
NEOPIXEL_Y = 6.401  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
QT_CENTRE_X = 7.01  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
USBC_CENTRE_X = 8.89  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
USBC_CENTRE_Y = 17.92  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
USBC_BODY_FRONT = 3.81  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
USBC_BODY_W = 8.94  # DATASHEET https://github.com/adafruit/Adafruit-QT-Py-RP2040-PCB/blob/5b6ebd1661fd/Adafruit%20QT%20Py%20RP2040.brd
