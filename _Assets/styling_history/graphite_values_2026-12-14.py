"""Graphite styling values. GENERATED: do not edit by hand.

Edit Graphite/tokens.json, then run Graphite/tools/broadcast.py.
Broadcast 2026-12-14 from tokens.json 1.0.0 (updated 2026-12-14).
Earlier values are in styling_history/, one file per day they changed.
"""

# ---- values (everything above this line is ignored by --check)
# Base and text
BG = '#212121'
INK = '#FFFFFF'
MUTED = '#696969'
CAPTION = '#9E9E9E'
TITLE = '#4A8FF0'
DEFINITION = '#E5C044'
FOCUS = '#FFE14D'
RED_TEXT = '#F2959B'

# Marks: the six persistent colors. These names replace manim's own on import.
BLUE = '#128A9B'
ORANGE = '#E2803A'
GREEN = '#34B57A'
RED = '#C63944'
PURPLE = '#A99CF2'
PINK = '#C95AC0'

# Roles: market
DEMAND = BLUE
SUPPLY = ORANGE
TOTAL = PURPLE
DWL = MUTED
GOV = GREEN
EXT = PINK
GUIDE = RED
GUIDE_TEXT = RED_TEXT

# Roles: part_a
MOLLY = BLUE
ANDREW = RED
CO_OP = PURPLE
GUILD = CO_OP
CARROTS = ORANGE
SPINACH = GREEN
TRADE = PINK
ATTAINABLE = MOLLY
LOST = MUTED
GAINED = TRADE
ON_FILL = BG

# Roles: games
ROW_PLAYER = PINK
COL_PLAYER = BLUE
NASH = RED
EFFICIENT = GREEN

# Roles: consumer
GOOD_A = BLUE
GOOD_B = GREEN
INCOME = RED
BUDGET = RED
BUDGET_TEXT = RED_TEXT
INDIFFERENCE = BLUE

# Opacity
AREA_OPACITY = 0.35
DWL_OPACITY = 0.5

# Frame
PIXEL_HEIGHT = 1080
FPS = 15

# Type scale by role (multiply a body-size Tex)
SCALE_EPISODE = 1.5
SCALE_TITLE = 1.2
SCALE_BODY = 1.0
SCALE_CAPTION = 0.8
SCALE_SUBTITLE = 0.6
SCALE_TICK = 0.7
SCALE_CARD = 3.0

# Narrator voice
NARRATOR_SANS = True
