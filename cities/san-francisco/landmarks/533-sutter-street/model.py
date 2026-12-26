"""527-533 Sutter Street, 1921. Local metres, +Y faces Sutter Street. See source.json."""
from art import glass, metal, warm, window

# DataSF outline in the turned frame. The rear wall follows the laser survey.
FOOTPRINT = [(6.68, 18.0), (-6.38, 18.0), (-6.62, -14.11), (-6.66, -19.1),
             (6.45, -19.1), (6.45, -11.29), (6.53, -4.51)]
PLACE = dict(name='533 Sutter Street', at=[-122.4090965, 37.7889097], angle=9.246,
             group='building', view=[-0.5, 14, 5, 20.95, 52, 160], detail=48,
             replace=[[list(p) for p in FOOTPRINT]])

DECK, LEDGE = 10.12, 9.96
FOOT = -4                                  # The rear yard is 3.6 m below the street
WALL, TRIM = 'd8d5cb', 'ebe8de'
SHADE, REAR = 'bfbcb2', 'c9c3b6'
ROOFING, CURB, FLASH = '99917f', '8b8475', '4f4d48'
DUCT, STEEL = 'a9aaa5', metal('8c9293')
IRON, NAVY = metal('33373b'), '252c3a'
PANE, AWNING = glass('3b4852'), '1f6b4e'
RAIL = 'd8d3c3'
# Upper windows, as distance along the front from the east corner: centre, width.
BAYS = ((1.75, 1.45), (3.95, 1.45), (5.95, 1.3), (7.8, 1.15), (10.6, 1.35))
LIT = {(1, 0), (4, 1)}                     # (bay, sash), shared by both detail levels


def shell(m):
    ring = FOOTPRINT
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        m.quad((*a, FOOT), (*b, FOOT), (*b, DECK), (*a, DECK), WALL if i == 0 else REAR)
    m.cap(ring, DECK, ROOFING)
    # Street parapet stands behind the cornice, a little higher in the middle.
    for x0, x1, top in ((-6.36, -3.7, 11.07), (-3.7, 3.9, 11.24), (3.9, 6.66, 11.09)):
        m.box((x0+x1)/2, 17.62, DECK, x1-x0, .34, top-DECK, TRIM, bottom=False)
    m.box(.15, 17.895, DECK, 13.0, .21, .03, TRIM, bottom=False)   # Top of the cornice
    # Low curbs where the side and rear walls stand clear of the neighbours.
    for a, b, top in ((ring[2], ring[3], 10.62), (ring[4], ring[5], 10.55), (ring[5], ring[6], 10.6)):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .24, top-DECK, REAR, -.12, top=CURB)
    m.box(-6.48, -11.4, DECK, .24, 5.4, .72, REAR, top=CURB, bottom=False)
    m.box(-.1, -18.98, DECK, 12.6, .24, .28, REAR, top=CURB, bottom=False)


def lump(m, x0, x1, y0, y1, top, tint=CURB, cap=None):
    """A roof box between two corners, up to a surveyed height."""
    m.box((x0+x1)/2, (y0+y1)/2, DECK, x1-x0, y1-y0, top-DECK, tint, top=cap, bottom=False)


def roof(m):
    # Stair house against the taller western neighbour
    lump(m, -6.42, -3.1, 1.75, 5.55, 13.45, REAR, ROOFING)
    lump(m, -6.42, -5.9, 3.8, 5.55, 14.0, REAR, CURB)
    # Lean-to with one sloping roof along the eastern neighbour
    x0, x1, y0, y1, lo, hi = 4.55, 6.5, -6.2, 4.85, 10.95, 12.1
    m.quad((x0, y0, lo), (x1, y0, hi), (x1, y1, hi), (x0, y1, lo), '857a69')
    m.quad((x0, y1, DECK), (x0, y0, DECK), (x0, y0, lo), (x0, y1, lo), FLASH)
    m.quad((x0, y0, DECK), (x1, y0, DECK), (x1, y0, hi), (x0, y0, lo), FLASH)
    m.quad((x1, y1, DECK), (x0, y1, DECK), (x0, y1, lo), (x1, y1, hi), FLASH)
    m.quad((x1, y0, DECK), (x1, y1, DECK), (x1, y1, hi), (x1, y0, hi), FLASH)
    # Three condensers in a row
    for y in (6.75, 5.2, 3.45):
        m.box(3.75, y, DECK, .95, .95, 1.28, STEEL, top='6d7374', bottom=False)
        if m.detail:
            m.column(3.75, y, 11.4, .36, .05, IRON, 10)
            m.box(3.75, y, 10.35, .99, .78, .8, '565d60', top=False, bottom=False)
    # Low monitors, ducts and curbed openings
    lump(m, -4.5, -1.0, 6.95, 9.3, 11.2, FLASH, CURB)
    lump(m, -4.0, -1.0, -10.5, -8.7, 11.15, DUCT)
    lump(m, 3.05, 4.95, -12.1, -10.8, 11.27, 'c9c9c2', 'e4e3dc')
    lump(m, -2.05, -.6, -15.6, -14.4, 11.1, 'c9c9c2', 'e4e3dc')
    lump(m, -3.5, -2.1, -5.1, -2.9, 11.0, DUCT)
    lump(m, -5.6, -2.5, 9.55, 10.95, 10.72, FLASH, CURB)
    lump(m, -1.0, 1.4, 9.55, 10.95, 10.6, FLASH, CURB)
    lump(m, 3.55, 5.9, 9.55, 10.95, 10.56, FLASH, CURB)
    if m.detail:
        lump(m, -4.5, -3.9, 5.95, 6.95, 11.2, FLASH, CURB)
        lump(m, -1.55, -1.0, 5.95, 6.95, 11.2, FLASH, CURB)
        lump(m, -4.0, -3.1, -8.7, -7.7, 11.08, DUCT)
        lump(m, -1.2, -.5, -8.7, -7.7, 11.08, DUCT)
        lump(m, -3.05, -2.1, .8, 3.4, 11.08, DUCT)
        lump(m, 3.3, 4.5, -6.1, -5.2, 10.7, DUCT)
        lump(m, -5.5, -2.9, -12.4, -11.0, 10.42, CURB)
        for x, y, h in ((4.3, 16.1, .62), (.3, 13.1, .5), (-4.6, -1.0, .45), (1.9, -3.6, .5),
                        (-3.7, -14.6, .5), (3.2, -16.2, .45)):
            m.column(x, y, DECK, .11, h, STEEL, 8)
            m.column(x, y, DECK+h, .2, .16, STEEL, 8, .06)
        # Dark flashing at the foot of both neighbouring walls
        for a, b in (((6.62, 5.0), (6.62, 17.4)), ((-6.4, 17.4), (-6.46, 5.6))):
            w = m.wall(b, a)
            w.panel(w.length/2, DECK, w.length, .55, FLASH, .03)


def upper(m, w):
    L = w.length
    # Cornice, frieze line and the belt above the shops
    w.box(L/2, 9.4, L, .24, .2, SHADE, .12)
    w.box(L/2, 9.6, L+.02, .5, LEDGE-9.6, TRIM, .25)
    w.box(L/2, 8.95, L, .1, .1, TRIM, .05)
    w.box(L/2, 5.22, L, .14, .14, TRIM, .07)
    for i, (s, wide) in enumerate(BAYS):
        door = i in (2, 3)
        z, h = (5.75, 2.65) if door else (6.05, 2.35)
        w.panel(s, z-.08, wide+.28, h+.16, TRIM, .02)
        for k in (0, 1):
            tint = window('6d7a80') if (i, k) in LIT else PANE
            w.panel(s+(k-.5)*wide/2, z, wide/2-.05, h, tint, .05)
        if m.detail:
            w.box(s, z-.12, wide+.36, .16, .1, TRIM, .08)
            w.box(s, z+h+.05, wide+.32, .1, .09, TRIM, .05)
            w.box(s, z, .07, .08, h, TRIM, .05)
            if not door:
                w.box(s, z+h*.56, wide, .06, .05, SHADE, .05)
    if m.detail:
        for s in (.3, L-.3):
            w.box(s, 5.36, .06, .06, 3.59, SHADE, .03)


def escape(m, w):
    """Iron balcony across the two middle openings and its ladder to the roof."""
    a, b, out, z, top = 5.02, 8.6, .98, 5.66, 6.7
    w.box((a+b)/2, z-.1, b-a, out-.02, .1, RAIL, out/2)
    path = [w.pt(a, top, .03), w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top, .03)]
    m.rail(path, .03, RAIL, 4)
    if m.detail:
        n = 22
        for i in range(n+1):
            s = a+(b-a)*i/n
            m.beam(w.pt(s, z, out), w.pt(s, top, out), .014, RAIL, 3)
        for s in (a, b):
            for d in (.25, .5, .75):
                m.beam(w.pt(s, z, d), w.pt(s, top, d), .014, RAIL, 3)
        for s in (a+.3, b-.3):
            m.beam(w.pt(s, 5.05, .04), w.pt(s, z-.1, .8), .03, RAIL, 4)
    else:
        for i in range(7):
            s = a+(b-a)*i/6
            m.beam(w.pt(s, z, out), w.pt(s, top, out), .022, RAIL, 3)
    # The ladder rises clear of the cornice and hooks over the parapet.
    d = .6
    for s in (7.42, 7.92):
        m.rail([w.pt(s, z, d), w.pt(s, 12.1, d), w.pt(s, 12.1, -.45), w.pt(s, 11.24, -.45)], .03, RAIL, 4)
    for i in range(18 if m.detail else 6):
        t = 5.95+i*(.33 if m.detail else 1.05)
        m.beam(w.pt(7.42, t, d), w.pt(7.92, t, d), .017, RAIL, 3)


def awning(m, w, a, b):
    """Plain sloping canvas, 1.2 m high and 0.6 m deep."""
    hi, mid, low, out = 4.45, 3.5, 3.25, .62
    p = w.pt
    m.quad(p(a, mid, out), p(b, mid, out), p(b, hi, .04), p(a, hi, .04), AWNING)
    m.quad(p(a, low, out), p(b, low, out), p(b, mid, out), p(a, mid, out), AWNING)
    for s, f in ((a, 1), (b, -1)):
        q = [p(s, low, .04), p(s, low, out), p(s, mid, out), p(s, hi, .04)]
        m.quad(*q[::f], AWNING)
    m.quad(p(b, low, out), p(a, low, out), p(a, low, .04), p(b, low, .04), '17513b')


def street(m, w):
    L = w.length
    # Two shop bays
    for a, b, on in ((.55, 3.75, (0,)), (4.45, 7.65, (2,))):
        w.panel((a+b)/2, -.35, b-a, 3.65, NAVY, .03)
        step = (b-a)/3
        for k in range(3):
            door = k == 1
            z = .02 if door else .55
            tint = warm('c4a578') if k in on else PANE
            w.panel(a+step*(k+.5), z, step-.14, 2.5-z, tint, .06)
            w.panel(a+step*(k+.5), 2.62, step-.14, .55, PANE, .06)
        if m.detail:
            for k in range(4):
                w.box(min(max(a+step*k, a+.04), b-.04), 0, .08, .1, 3.2, 'c9cac6', .08)
            w.box((a+b)/2, 2.5, b-a, .1, .1, 'c9cac6', .08)
    awning(m, w, .6, 3.95)
    awning(m, w, 4.35, 7.8)
    # Theatre entrance at the west end, below a blank signboard
    a, b = 8.75, 12.4
    w.panel((a+b)/2, -.05, b-a, 3.35, '2b2927', .03)
    for s, tint in ((9.35, PANE), (10.3, warm('c08f5c')), (11.2, PANE)):
        w.panel(s, .1, .78, 2.25, tint, .06)
    w.box((a+b)/2+.55, 3.35, 2.6, .55, .85, IRON, .275)
    w.panel((a+b)/2+.55, 3.47, 2.4, .6, 'd9d7ce', .57)
    if m.detail:
        for s in (8.9, 9.83, 10.76, 11.67):
            w.box(s, 0, .1, .12, 2.5, IRON, .07)
        w.box(10.28, 2.42, 2.9, .12, .1, IRON, .07)
        w.panel(12.02, .75, .5, 1.3, 'b7b3a6', .06)
        for s in (4.1, 8.2):
            w.box(s, -.3, .32, .08, 5.4, TRIM, .04)
    # Blank projecting signs, square to the wall
    blade(m, w, 9.4, 3.38, 1.2, .12, 1.38, .26, IRON, 'd9d7ce')
    blade(m, w, .32, 6.55, .95, .16, .96, .1, NAVY, NAVY)
    blade(m, w, .32, 5.45, .85, .16, .96, .1, '1d2023', '1d2023')
    blade(m, w, 4.12, 2.75, .62, .1, .78, .16, IRON, 'd9d7ce')
    # Two unused sign arms
    for s, z in ((5.0, 10.55), (5.0, 7.72)):
        m.beam(w.pt(s, z, 0 if z < 9 else -.2), w.pt(s, z, 1.25), .035, IRON, 4)


def blade(m, w, s, z, h, near, far, thick, edge, face):
    mid, deep = (near+far)/2, far-near
    w.box(s, z, thick, deep, h, edge, mid)
    m.beam(w.pt(s, z+h*.85, 0), w.pt(s, z+h*.85, near), .035, IRON, 4)
    if face != edge:
        x = thick/2+.02
        for f in (-1, 1):
            q = [w.pt(s+f*x, z+.1, near+.08), w.pt(s+f*x, z+.1, far-.08),
                 w.pt(s+f*x, z+h-.1, far-.08), w.pt(s+f*x, z+h-.1, near+.08)]
            m.quad(*q[::-f], face)


def back(m):
    """Estimated plain windows on the walls that face the rear yards."""
    w = m.wall((-6.66, -19.1), (6.45, -19.1))
    for i, s in enumerate((2.0, 5.0, 8.1, 11.1)):
        for j, z in enumerate((-1.9, 1.7, 6.3)):
            tint = window('6d7a80') if (i, j) == (2, 2) else PANE
            w.panel(s, z, 1.3, 1.7, tint, .04)
            if m.detail:
                w.box(s, z-.1, 1.5, .1, .1, TRIM, .05)


def build(m):
    shell(m)
    roof(m)
    w = m.wall((6.68, 18.0), (-6.38, 18.0))
    upper(m, w)
    escape(m, w)
    street(m, w)
    back(m)
    m.light(*w.pt(2.1, 2.3, 1.3), 4.5, 'ffd9a8')
    m.light(*w.pt(10.3, 2.4, 1.3), 4, 'ffc78a')
