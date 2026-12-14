"""AS7343 14-channel spectral sensor breakout, the Adafruit STEMMA QT board (#6477).

Every row comes from Adafruit's own EAGLE board file (the DATASHEET link), not a
product page: outline, hole centres, part placements. Board coordinates put the
origin at the header-row corner; the LED edge is the far long edge.

Rows this file does not restate, because the AS7341 board (#4698) shares the part
or the process and was calipered: STEMMA QT socket height (as7341_breakout.QT_SOCKET_H,
same JST SH 4-pin socket), board thickness, and the finished size of a plated
2.5 mm drill (as7341_breakout.HOLE_DIA, 2.29: an M2.5 does not pass, an M2 does).
The AS7343 uses the AS7341's footprint in the board file, the same OLGA package.

The chip is centred along the board (12.7) and sits 8.601 from the LED edge,
0.23 and 0.16 from the AS7341's calipered position. The window is the circle the
footprint draws 0.67 off the package centre, toward the LED.
"""
UNIT = "mm"
PCB_L = 25.4  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
PCB_W = 17.78  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
HOLE_PITCH_X = 20.32  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
HOLE_PITCH_Y = 12.7  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
HOLE_DRILL = 2.5  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
SENSOR_X_FROM_EDGE = 12.7  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
SENSOR_Y_FROM_LED_EDGE = 8.601  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
QT_BODY_FROM_END = 4.7  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
QT_BODY_W = 6.1  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
QT_BODY_CENTRE_Y = 8.89  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
LED_Y_FROM_LED_EDGE = 1.905  # DATASHEET https://github.com/adafruit/Adafruit-AS7343-14-Channel-Light-Color-Sensor-PCB/blob/ce4bb797425e/Adafruit%20AS7343%2014%20Channel%20Light%20Color%20Sensor%20Breakout.brd
