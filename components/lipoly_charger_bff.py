"""Adafruit LiIon or LiPoly Charger BFF Add-On for QT Py (#5397), revision C.

Rows come from Adafruit's EAGLE board file for rev C (the DATASHEET link), same
outline and coordinates as the QT Py: origin at the corner on the STEMMA QT end,
Y along the length toward the USB end. The battery socket and the slide switch
are on the face that points away from the QT Py.

Battery socket (JST PH, side entry): centred at (JST_CENTRE_X, JST_CENTRE_Y);
its mouth is JST_BODY_FRONT toward the USB end, its back JST_BODY_BACK the other
way. Revision A had the socket further toward the USB end, so read the revision
on the silkscreen. JST_H is JST's figure for S2B-PH-SM4-TB. Slide switch
(EG1390): centred at (SWITCH_CENTRE_X, SWITCH_CENTRE_Y), long axis along Y.
Nothing here is calipered yet.
"""
UNIT = "mm"
PCB_W = 17.78  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
PCB_L = 20.701  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
JST_CENTRE_X = 8.89  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
JST_CENTRE_Y = 15.494  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
JST_BODY_FRONT = 4.651  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
JST_BODY_BACK = 2.849  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
JST_BODY_W = 8.0  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
JST_H = 5.5  # DATASHEET https://www.jst-mfg.com/product/pdf/eng/ePH.pdf
SWITCH_CENTRE_X = 8.89  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
SWITCH_CENTRE_Y = 3.81  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
SWITCH_BODY_L = 7.2  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
SWITCH_BODY_W = 3.5  # DATASHEET https://github.com/adafruit/Adafruit-Charger-BFF-PCB/blob/2acd339ac575/Adafruit%20LIPoly%20Charger%20BFF%20rev%20C.brd
