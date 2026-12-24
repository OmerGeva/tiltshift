"""52-54 Walker Street, an eight-bay Italianate store and loft."""
from math import cos, pi, sin

from art import brick, glass, metal, warm, window

PLACE = dict(name="52 Walker Street", at=[-74.0032366, 40.7191941], angle=-31,
             group="building", view=[0, -8, 12, 19.6, 38, 82],
             anchor=[0, 0, 26], detail=40, replace=[[0, 0, 10, 20]])

# Survey: 17.0 m on Walker Street, 30.0 m deep, 23.7 m to the roof.
W, D, ROOF = 16.94, 30.0, 23.7
X, FRONT, REAR = W/2, -D/2, D/2
RECESS = .3

PAINT = "e2dccd"
TRIM = "eee9dc"
SHADE = "cbc4b4"
IRON = metal("77818a")
IRON_LIGHT = metal("8b959c")
IRON_DARK = metal("555f68")
SASH = metal("3a3d3f")
CORNICE = metal("765f4e")
CORNICE_LIGHT = metal("8d7461")
REAR_BRICK = brick("a88570")
SILVER = "bcb9b0"
SILVER_LINE = "a5a299"
COPING = "aba497"
RUST = metal("66534a")

# Floor line, sill, arch crown. Upper storeys grow shorter with height.
FLOORS = [(5.25, 5.75, 9.35), (10.05, 10.5, 13.35),
          (14.15, 14.6, 17.3), (18.1, 18.5, 21.05)]
TOP = 22.05
BAYS = 8
PITCH = W/BAYS
OPEN = 1.24

LIT = {(0, 2): "w", (0, 6): "n", (1, 4): "w", (1, 5): "w",
       (2, 1): "n", (3, 3): "w", (3, 7): "n"}
REAR_LIT = {(1, 1), (2, 4), (3, 2)}


def pane(key):
    if key in LIT:
        return warm("7d8f94") if LIT[key] == "w" else window("71858f")
    return glass(("41525d", "4b5d67", "394954")[(key[0]*5 + key[1]*7) % 3])


def curve(s, crown, r, n):
    spring = crown - OPEN/2
    return [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]


def opening(m, wall, s, low, high, sill, crown, n=10):
    """One bay of masonry with a real arched recess."""
    r = OPEN/2
    left, right = s-PITCH/2, s+PITCH/2
    spring = crown-r
    wall.panel(s, low, PITCH, sill-low, PAINT, 0)
    for edge, sign in ((left, 1), (right, -1)):
        width = (PITCH-OPEN)/2
        wall.panel(edge+sign*width/2, sill, width, spring-sill, PAINT, 0)
    points = curve(s, crown, r, n)
    rim = [(right, spring)]
    for i in range(1, n):
        a = pi*i/n
        t = min(PITCH/2/max(abs(cos(a)), 1e-6), (high-spring)/sin(a))
        rim.append((s+t*cos(a), spring+t*sin(a)))
    rim.append((left, spring))
    for i in range(n):
        a, b, c, d = points[i], rim[i], rim[i+1], points[i+1]
        m.quad(wall.pt(*a), wall.pt(*b), wall.pt(*c), wall.pt(*d), PAINT)
        # Fill the two square corners left by the radial cut.
        if abs(b[0]-c[0]) > 1e-6 and abs(b[1]-c[1]) > 1e-6:
            corner = right if b[0] > s else left
            m.tri(wall.pt(*b), wall.pt(corner, high), wall.pt(*c), PAINT)
        m.quad(wall.pt(*a), wall.pt(*d), wall.pt(*d, -RECESS),
               wall.pt(*a, -RECESS), SHADE)
    for x, z1, z2 in ((s-r, spring, sill), (s+r, sill, spring)):
        m.quad(wall.pt(x, z1), wall.pt(x, z2), wall.pt(x, z2, -RECESS),
               wall.pt(x, z1, -RECESS), SHADE)
    m.quad(wall.pt(s-r, sill), wall.pt(s+r, sill), wall.pt(s+r, sill, -RECESS),
           wall.pt(s-r, sill, -RECESS), TRIM)


def archivolt(m, wall, s, crown, n=10):
    inner = curve(s, crown, OPEN/2+.035, n)
    outer = curve(s, crown, OPEN/2+.235, n)
    for i in range(n):
        a, b, c, d = inner[i], outer[i], outer[i+1], inner[i+1]
        m.quad(wall.pt(*a, .13), wall.pt(*b, .13), wall.pt(*c, .13), wall.pt(*d, .13), TRIM)
        m.quad(wall.pt(*b, .13), wall.pt(*b), wall.pt(*c), wall.pt(*c, .13), SHADE)


def upper_front(m, wall):
    for floor, (low, sill, crown) in enumerate(FLOORS):
        high = FLOORS[floor+1][0] if floor < 3 else TOP
        spring = crown-OPEN/2
        for bay in range(BAYS):
            s = (bay+.5)*PITCH
            paint = pane((floor, bay))
            if m.detail:
                opening(m, wall, s, low, high, sill, crown)
                wall.arch(s, sill, OPEN, crown-sill, paint, -RECESS+.03)
                archivolt(m, wall, s, crown)
                for sign in (-1, 1):
                    wall.panel(s+sign*(OPEN/2-.045), sill, .09, spring-sill, SASH, -RECESS+.07)
                wall.panel(s, sill+(crown-sill)*.48, OPEN-.18, .09, SASH, -RECESS+.07)
                wall.panel(s, sill, OPEN-.18, .1, SASH, -RECESS+.07)
                if floor == 0:
                    wall.panel(s, spring-.04, OPEN-.18, .08, SASH, -RECESS+.07)
                    wall.box(s, crown-.08, .3, .3, .5, TRIM, .12)
            else:
                wall.arch(s, sill, OPEN, crown-sill, paint, .05, 6)
        for i in range(BAYS+1):
            s = min(max(i*PITCH, .2), W-.2)
            wall.box(s, sill, .4, .18, spring-sill-.14, TRIM, .04)
            if m.detail:
                wall.box(s, spring-.14, .56, .32, .18, TRIM, .06)
                wall.box(s, sill, .5, .26, .2, TRIM, .05)
        # Continuous sill course.
        wall.box(W/2, sill-.24, W, .4, .24, TRIM, .1)
    if m.detail:
        # Dentils sit below the third-storey course.
        for i in range(56):
            wall.panel((i+.5)*W/56, FLOORS[1][1]-.36, .15, .12, TRIM, .09)
        for floor, bay in ((2, 1), (3, 5)):
            wall.box((bay+.5)*PITCH, FLOORS[floor][1]+.02, .64, .5, .42, metal("b9b8b2"), -.02)


def storefront(m, wall):
    glow = {3: warm("93a09c"), 5: window("8398a0")}
    for bay in range(BAYS):
        s = (bay+.5)*PITCH
        width = PITCH-.42
        dark = glow.get(bay, glass("3e4c55"))
        if bay == 0:    # Freight lift, with old shaft glazing above.
            wall.panel(s, 0, width, 2.75, IRON_DARK, -.2)
            wall.panel(s, 2.85, width-.15, 1.35, glass("3d4a52"), -.2)
            if m.detail:
                wall.panel(s, .15, 1.15, 2.15, metal("8d9294"), -.16)
                wall.panel(s, .15, .04, 2.15, IRON_DARK, -.13)
        elif bay in (1, 7):
            wall.panel(s, .55, width, 2.45, IRON, -.2)
            wall.panel(s, 3.1, width-.1, 1.1, dark, -.2)
            for sign in (-1, 1):
                wall.panel(s+sign*.38, 1.45, .46, 1.35, dark, -.15)
            if m.detail:
                wall.panel(s, .55, .05, 2.45, IRON_DARK, -.13)
                for sign in (-1, 1):
                    wall.panel(s+sign*.38, .72, .46, .52, IRON_LIGHT, -.15)
            for i in range(4 if m.detail else 1):
                rise = .55/4
                if m.detail:
                    wall.box(s, i*rise, width, 1.3-i*.29, rise, "858783", .4-i*.145)
                else:
                    wall.box(s, 0, width, .85, .45, "858783", .2)
        else:
            wall.panel(s, 0, width, .85, IRON, -.12)
            wall.panel(s, .9, width-.06, 2.45, dark, -.2)
            wall.panel(s, 3.45, width-.06, .78, glass("46545c"), -.2)
            if m.detail:
                wall.box(s, .85, width, .2, .09, IRON_LIGHT, -.1)
                wall.panel(s, 3.35, width, .1, IRON_LIGHT, -.14)
                wall.panel(s, .3, width*.68, .3, IRON_DARK, -.08)
    for i in range(BAYS+1):
        s = min(max(i*PITCH, .22), W-.22)
        wall.box(s, 0, .4, .46, 4.3, IRON, -.05)
        if m.detail:
            wall.panel(s, .75, .23, 1.55, IRON_LIGHT, .205)
            wall.panel(s, 2.85, .23, 1.05, IRON_LIGHT, .205)
            wall.box(s, 0, .5, .56, .5, IRON, 0)
            wall.box(s, 4.1, .5, .56, .2, IRON, 0)
            ring = [wall.pt(s+.15*cos(pi*j/4), 2.57+.15*sin(pi*j/4), .21) for j in range(8)]
            for j in range(1, 7):
                m.tri(ring[0], ring[j], ring[j+1], IRON_LIGHT)
    wall.box(W/2, 4.3, W, .5, .68, IRON, -.03)
    wall.box(W/2, 4.98, W, .8, .27, IRON_LIGHT, .1)


def cornice(m, wall):
    wall.box(W/2, TOP, W, .5, .95, CORNICE, -.05)
    wall.box(W/2, TOP+.95, W, 1.2, .32, CORNICE_LIGHT, .3)
    wall.box(W/2, TOP+1.27, W, 1.5, .55, CORNICE, .45, COPING)
    if m.detail:
        wall.box(W/2, TOP, W, .1, .14, CORNICE_LIGHT, .24)
        for i in range(BAYS*4+1):
            s = .16+i*(W-.32)/(BAYS*4)
            if i % 4:
                wall.box(s, TOP+.68, .2, .5, .27, CORNICE_LIGHT, .44)
    for i in range(BAYS+1):
        s = .16+i*(W-.32)/BAYS
        wall.box(s, TOP+.12, .28, .55, .83, CORNICE_LIGHT, .46)


def rear(m, wall):
    n = 6
    for floor, (low, sill, crown) in enumerate([(0, 1.3, 4.2)]+FLOORS):
        for bay in range(n):
            s = (bay+.5)*W/n
            h = min(crown-sill, 2.75)
            lit = (floor, bay) in REAR_LIT
            wall.panel(s, sill, 1.25, h, warm("7d8f94") if lit else glass("44545e"), .04)
            if m.detail:
                wall.panel(s, sill+h*.48, 1.25, .09, SASH, .08)
                wall.box(s, sill-.16, 1.5, .24, .16, SHADE, .06)
                wall.box(s, sill+h, 1.5, .16, .24, SHADE, .04)


def roof(m):
    edge = .32
    for x in (-X+edge/2, X-edge/2):
        m.box(x, 0, ROOF-.02, edge, D-.02, .24, COPING, bottom=False)
    m.box(0, REAR-edge/2-.01, ROOF-.02, W-2*edge, edge, .24, COPING, bottom=False)
    # Long joint between the two coated roof fields.
    m.box(-.35, .4, ROOF-.02, .22, D-2.6, .09, SILVER_LINE, bottom=False)
    # Dark hatches and small repairs, placed by eye within the survey roof.
    for x, y, w, d, h in ((-3.5, 7.6, 1.9, 1.5, .32), (-6.6, 4.4, 1.2, 1.35, .32),
                          (-5.3, -5.4, 1.3, .8, .2)):
        m.box(x, y, ROOF-.02, w, d, h, RUST, bottom=False)
    if m.detail:
        m.box(-4.1, -8.6, ROOF-.02, 5.2, 3.8, .045, "a39b91", bottom=False)
        m.box(4.2, .6, ROOF-.02, 1.2, 2.2, .045, "a4968a", bottom=False)
        for i in range(13):
            m.box(4.05, -12.5+i*2.08, ROOF-.02, 7.9, .13, .055, SILVER_LINE, bottom=False)
        for x, y in ((-2.2, -4.2), (-1.4, 3.4), (-7.2, -10.8)):
            m.column(x, y, ROOF-.02, .13, .4, metal("77736c"), 8)


def build(m):
    inset = RECESS if m.detail else 0
    body = [(-X, FRONT+inset), (X, FRONT+inset), (X, REAR), (-X, REAR)]
    walls = m.walls(body)
    for i, wall in enumerate(walls):
        wall.panel(wall.length/2, -.3, wall.length, ROOF+.3,
                   PAINT if i == 0 else REAR_BRICK, 0)
    m.cap(body, ROOF, SILVER)
    face = m.wall((-X, FRONT), (X, FRONT))
    if m.detail:
        for x, sign in ((-X, -1), (X, 1)):
            a, b = (x, FRONT+RECESS), (x, FRONT)
            if sign > 0:
                a, b = b, a
            m.quad((*a, 0), (*b, 0), (*b, TOP), (*a, TOP), PAINT)
    # The ground floor always has a shallow recess behind its iron piers.
    storefront(m, m.wall((-X, FRONT-.0), (X, FRONT-.0)) if m.detail
               else m.wall((-X, FRONT-.25), (X, FRONT-.25)))
    upper_front(m, face)
    cornice(m, face)
    rear(m, walls[2])
    roof(m)
