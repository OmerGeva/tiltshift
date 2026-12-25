"""30 East 22nd Street, a narrow buff-brick apartment house in a party-wall row.

Local +x runs east-southeast along the frontage, +y faces East 22nd Street.
Heights are metres above the front sidewalk.
"""
from art import brick, glass, metal, rectangle, warm, window

PLACE = dict(name="30 East 22nd Street", at=[-73.9880619, 40.7398315],
             angle=-29.5, group="building", detail=52, replace=[[0, 0, 4, 12]],
             view=[0, 4, 11, 20.25, 31, 200], anchor=[0, 0, 22.5])

# Survey outline, inset 3 cm at the party walls so neighbours keep their faces.
W, E, N, S = -3.80, 3.80, 10.89, -10.90
FRONT_ROOF, REAR_ROOF = 17.65, 17.15
PARAPET, REAR_TOP, CURB = 18.75, 18.25, 17.95

BUFF = brick("d6bd8f")
REAR = brick("b89c7c")
SHADOW = "94794f"
TRIM = "cdb88f"
COPING = "b9ab95"
ROOF = "a9acab"
FRAME = metal("3d3833")
DARK = glass("394a57")
METAL = metal("8f9594")
AWNING = "24483c"

# Frontage bays, metres from the east end. The door is below the first one.
BAYS = (1.25, 2.87, 4.62, 6.25)
FLOORS = [3.32 + 2.86*i for i in range(5)]
ROOMS = {(0, 2): warm("8f7450"), (1, 1): window("8d7a5c"),
         (2, 3): warm("967a52"), (4, 0): window("82745f")}
REAR_ROOMS = {(1, 2): warm("8f7450"), (3, 0): window("8d7a5c")}


def sash(m, wall, s, z, w, h, paint):
    """Double-hung window with a dark frame, meeting rail and pale sill."""
    if m.detail:
        wall.panel(s, z-.07, w+.16, h+.14, FRAME, .03)
        wall.panel(s, z, w, h, paint, .055)
        wall.box(s, z+h*.5-.035, w, .05, .07, FRAME, .07)
        wall.box(s, z-.19, w+.24, .16, .12, TRIM, .05)
    else:
        wall.panel(s, z, w+.1, h+.05, paint, .05)


def front(m, wall):
    for f, z in enumerate(FLOORS):
        for b, s in enumerate(BAYS):
            sash(m, wall, s, z+.72, .94, 1.74, ROOMS.get((f, b), DARK))
            # A few through-window air conditioners, as in the reference view.
            if m.detail and (f, b) in ((0, 3), (2, 3), (4, 3)):
                wall.box(s, z+.74, .62, .3, .38, METAL, .15)
    # Ground floor: three shorter barred windows and the awning-covered door.
    for b, s in enumerate(BAYS[1:]):
        sash(m, wall, s, 1.02, 1.05, 1.42, DARK)
        if m.detail:
            for i in range(-2, 3):
                wall.box(s+i*.2, 1.02, .035, .04, 1.42, FRAME, .12)
    wall.panel(BAYS[0], .1, 1.2, 2.25, warm("8b7450"), .05)
    if m.detail:
        for d in (-.63, 0, .63):
            wall.box(BAYS[0]+d, .1, .08, .08, 2.3, FRAME, .07)
        wall.box(BAYS[0], -.05, 1.7, .7, .15, COPING, .3)
        wall.box(wall.length/2, -.05, wall.length, .1, .5, COPING, .03)
    canopy(m, wall, BAYS[0])

    # Two pierced-brick panels in the parapet, above each pair of bays.
    for c in ((BAYS[0]+BAYS[1])/2, (BAYS[2]+BAYS[3])/2):
        if m.detail:
            wall.panel(c, 17.86, 2.3, .44, TRIM, .02)
            for i in range(11):
                wall.panel(c+(i-5)*.2, 17.91, .1, .34, SHADOW, .04)
        else:
            wall.panel(c, 17.86, 2.3, .44, SHADOW, .04)


def canopy(m, wall, s):
    """Plain green entrance awning, with no lettering."""
    a, b = s-.95, s+.95
    p = wall.pt
    back, lip, drop, out = 3.1, 2.62, 2.32, 1.5
    m.quad(p(a, lip, out), p(b, lip, out), p(b, back, .04), p(a, back, .04), AWNING)
    m.quad(p(a, drop, out), p(b, drop, out), p(b, lip, out), p(a, lip, out), AWNING)
    # Side cheeks and the soffit close the shape from low angles.
    for t, flip in ((a, False), (b, True)):
        ring = [p(t, drop, .04), p(t, drop, out), p(t, lip, out), p(t, back, .04)]
        m.quad(*(ring[::-1] if flip else ring), AWNING)
    m.quad(p(a, drop, .04), p(b, drop, .04), p(b, drop, out), p(a, drop, out), "1a332b")


def rear(m, wall):
    for f, z in enumerate([.45]+FLOORS):
        for b, s in enumerate((1.45, 3.8, 6.15)):
            sash(m, wall, s, z+.72, 1.1, 1.62, REAR_ROOMS.get((f, b), DARK))


def roof(m):
    # The membrane falls half a metre toward the rear.
    m.quad((W, S, REAR_ROOF), (E, S, REAR_ROOF),
           (E, N, FRONT_ROOF), (W, N, FRONT_ROOF), ROOF)
    # Parapets: solid upstands, sharing no faces with the walls below.
    t = .3
    m.box(0, N-t/2, FRONT_ROOF-.03, E-W, t, PARAPET-.12-FRONT_ROOF+.03, BUFF,
          top=False, bottom=False)
    m.box(0, N-t/2, PARAPET-.12, E-W, t+.1, .12, COPING)
    m.box(0, S+t/2, REAR_ROOF, E-W, t, REAR_TOP-.1-REAR_ROOF, REAR,
          top=False, bottom=False)
    m.box(0, S+t/2, REAR_TOP-.1, E-W, t+.08, .1, COPING)
    for x in (W+.15, E-.15):
        m.box(x, 0, 17.05, .26, N-S-2*t, CURB-17.05, COPING, bottom=False)
    # The east return is as tall as the street parapet for its first metres.
    m.box(E-.14, 8.35, CURB, .28, 4.4, PARAPET-.12-CURB, BUFF, top=COPING, bottom=False)

    # Lift bulkhead against the east party wall: the highest point, 21.3 m.
    m.box(2.23, -.75, 17.2, 2.58, 3.2, 3.95, REAR, top=False, bottom=False)
    m.box(2.23, -.75, 21.15, 2.72, 3.34, .15, "bdb9ae")
    m.box(1.95, 1.33, 17.3, 1.5, .95, .85, METAL, bottom=False)
    # Stair bulkhead to the west, capped by a framed skylight.
    m.box(-1.75, -.85, 17.2, 2.3, 3.2, 2.65, REAR, top=False, bottom=False)
    m.box(-1.75, -.85, 19.85, 2.42, 3.32, .14, "c4c1b7")
    m.box(-1.75, -.85, 19.99, 1.45, 2, .11, glass("4a5558"), bottom=False)
    # Low roof hatch light near the front.
    m.box(1.45, 6.7, 17.5, 1.3, 1.6, .32, METAL, top=glass("6d7b75"), bottom=False)
    if m.detail:
        for sx, sy, w, d in ((-.79, 0, .14, 2.28), (.79, 0, .14, 2.28),
                             (0, -1.07, 1.44, .14), (0, 1.07, 1.44, .14)):
            m.box(-1.75+sx, -.85+sy, 19.99, w, d, .17, "c4c1b7", bottom=False)
        # Doors and a machine-room louvre face the open roof.
        m.box(-1.75, .77, 17.45, .9, .06, 2.05, FRAME, bottom=False)
        m.box(2.23, -2.37, 17.35, .9, .06, 2.05, FRAME, bottom=False)
        for i in range(6):
            m.box(2.23, .87, 19.5+i*.2, 1.3, .06, .1, METAL)
        for x, y, h in ((-.1, 1.7, .75), (.35, 3.4, .55), (-2.7, 3.3, .6),
                        (-.6, -5.2, .65), (2.6, -6.3, .55)):
            m.column(x, y, 17.2, .09, h+.3, METAL, 7)


def build(m):
    ring = rectangle(0, (N+S)/2, E-W, N-S)      # south, east, north, west
    walls = m.walls(ring)
    south, east, north, west = walls
    c = south.length/2
    # Rear ground lies about 0.75 m below the sidewalk.
    south.panel(c, -1, south.length, REAR_ROOF+1, REAR, 0)
    north.panel(c, -.4, north.length, FRONT_ROOF+.4, BUFF, 0)
    for wall, low in ((east, "ad9172"), (west, "ad9172")):
        wall.panel(wall.length/2, -1, wall.length, FRONT_ROOF+.97, brick(low), 0)
    front(m, north)
    rear(m, south)
    roof(m)
