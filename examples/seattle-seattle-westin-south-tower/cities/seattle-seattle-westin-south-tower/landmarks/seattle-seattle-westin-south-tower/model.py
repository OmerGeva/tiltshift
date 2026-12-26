"""South tower of The Westin Seattle, the former Washington Plaza Hotel."""
from math import cos, pi, radians, sin, tau

from art import circle, clear_glass, glass, metal, warm, washed, window

# Laser survey: thirteen bays, one of them centred on local south once turned.
TURN = -20.77
BAYS = 13
STEP = tau/BAYS
FIRST = 15.69       # lowest room ledge above mean street grade
FLOOR = 2.817
ROOMS = 33          # the thirty-fourth ledge belongs to the open crown
CROWN = FIRST+ROOMS*FLOOR
DECK = 114.15
GLASS_R, PIER_R, LEDGE_R = 14.38, 14.86, 15.63
LEDGE = radians(10.6)
OPENING = radians(8.7)

PLACE = dict(name="Westin Seattle South Tower", at=[-122.337896149, 47.613381074],
             group="attraction", angle=TURN, view=[0, 0, 61, 17.65, 60, -32], detail=72,
             replace=[circle(0, 0, 15.1, 26)],
             lot=dict(ground=circle(0, 0, 16.2, 26), surface="plaza"))

CONCRETE = "a0978a"
JAMB = "b3aa9b"
SHIELD = "93897b"
RIB = "9d9485"
EDGE = "b5b0a4"
SOFFIT = "615a51"
RAIL = metal("393a3a")
BRONZE = metal("4b4640")
DARK = glass("3d3f3f")
CURTAIN = glass("a9aaa4")
CORNICE = "8d9489"
RIM = "b9bfb5"
ROOF = "8b877d"
DRUM = "bdb7a9"
STEEL = metal("a9adab")


def at(r, a, z):
    return r*cos(a), r*sin(a), z


def band(m, r, a, b, z, top, tint, n=1, upper=None):
    """Curved outward face. A different upper radius makes a sloping face."""
    u = r if upper is None else upper
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        m.quad(at(r, p, z), at(r, q, z), at(u, q, top), at(u, p, top), tint)


def shelf(m, r1, r2, a, b, z, tint, n=1, down=False):
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        ring = [at(r1, p, z), at(r2, p, z), at(r2, q, z), at(r1, q, z)]
        m.quad(*(ring[::-1] if down else ring), tint)


def bay_angle(bay):
    return -pi/2+bay*STEP


def occupied(bay, floor):
    return (bay*17+floor*29+bay*floor*5+floor*floor*3) % 47 < 7


def room(m, bay, floor):
    c, z = bay_angle(bay), FIRST+floor*FLOOR
    lamp = occupied(bay, floor)
    if m.detail:
        # Curtains behind the five sashes. An occupied room has one or two lit sashes.
        pane = 2*OPENING/5
        first = (bay+floor*2) % 4
        for i in range(5):
            a = c-OPENING+i*pane
            if lamp and first <= i <= first+(floor+bay) % 2:
                tint = warm("b0a48c") if (bay+floor) % 3 else window("a5a79f")
            elif (bay*3+floor*7+i*(floor % 3+1)) % 5 < 2:
                tint = CURTAIN
            else:
                continue
            band(m, GLASS_R+.05, a+.006, a+pane-.006, z+.08, z+2.2, tint)
        band(m, GLASS_R+.1, c-OPENING, c+OPENING, z+2.24, z+FLOOR-.2, JAMB)
    elif lamp:
        first = (bay+floor*2) % 4
        pane = 2*OPENING/5
        a = c-OPENING+first*pane
        band(m, GLASS_R+.12, a, a+pane*(1+(floor+bay) % 2), z+.1, z+2.2,
             warm("b0a48c") if (bay+floor) % 3 else window("a5a79f"))


def ledge(m, bay, floor):
    c, z = bay_angle(bay), FIRST+floor*FLOOR
    a, b = c-LEDGE, c+LEDGE
    if not m.detail:
        band(m, LEDGE_R, a, b, z-.24, z+.02, EDGE)
        shelf(m, GLASS_R, LEDGE_R, a, b, z+.02, EDGE)
        return
    band(m, LEDGE_R, a, b, z-.2, z, EDGE, 2)
    shelf(m, GLASS_R, LEDGE_R, a, b, z, EDGE, 2)
    shelf(m, GLASS_R, LEDGE_R, a, b, z-.2, SOFFIT, 2, True)
    # Slim railing. The curtain wall still reads through it.
    band(m, LEDGE_R-.1, a, b, z+.88, z+.96, RAIL, 2)
    for t in (-.98, 0, .98):
        p = c+t*LEDGE
        band(m, LEDGE_R-.12, p-.0017, p+.0017, z, z+.88, RAIL)


def shield(m, bay, floor):
    """Bent metal apron covering each pier at the floor line."""
    c, z = bay_angle(bay)+STEP/2, FIRST+floor*FLOOR
    half = STEP/2-LEDGE+.004
    a, b = c-half, c+half
    if not m.detail:
        band(m, 15.4, a, b, z-.45, z+.76, SHIELD)
        return
    band(m, 15.42, a, b, z-.12, z+.76, SHIELD)
    band(m, PIER_R, a, b, z-.66, z-.12, RIB, upper=15.42)
    shelf(m, PIER_R, 15.42, a, b, z+.76, EDGE)
    for p, q in ((a, 1), (b, -1)):
        side = [at(PIER_R, p, z-.12), at(15.42, p, z-.12), at(15.42, p, z+.76), at(PIER_R, p, z+.76)]
        m.quad(*(side if q > 0 else side[::-1]), SHIELD)


def pier(m, bay):
    """Continuous pier with a shallow ribbed channel between plain jambs."""
    c = bay_angle(bay)+STEP/2
    half = STEP/2-OPENING
    a, b = c-half, c+half
    channel = half*.58
    top = 113.35
    for p, q in ((a, c-channel), (c+channel, b)):
        band(m, PIER_R, p, q, 0, top, JAMB)
    band(m, PIER_R-(.2 if m.detail else 0), c-channel, c+channel, 0, top, RIB)
    for p, sign in ((a, 1), (b, -1)):
        side = [at(12.95, p, 0), at(PIER_R, p, 0), at(PIER_R, p, top), at(12.95, p, top)]
        m.quad(*(side if sign > 0 else side[::-1]), CONCRETE)


def lobby(m, bay):
    """Tall public floors under the first ledge, divided by bronze fins."""
    c = bay_angle(bay)
    a, b = c-OPENING, c+OPENING
    third = (b-a)/3
    band(m, GLASS_R+.05, a, b, 0, .55, CONCRETE, 2)
    band(m, GLASS_R+.05, a, b, 9.0, FIRST-.2, JAMB, 2)
    for i in range(3):
        p = a+i*third
        if (bay*5+i*3) % 7 < 2:
            band(m, GLASS_R+.07, p+.012, p+third-.012, .7, 4.35, warm("a18f72"))
        if m.detail:
            band(m, GLASS_R+.12, p, p+third, 4.45, 4.75, BRONZE)
            band(m, GLASS_R+.12, p, p+third, 8.85, 9.08, BRONZE)
    if m.detail:
        for i in range(4):
            p = a+i*third
            x, y, _ = at(GLASS_R+.18, p, 0)
            m.box(x, y, .5, .36, .16, FIRST-.72, BRONZE, p, top=False, bottom=False)


def crown(m):
    n = 52 if m.detail else 26
    # Set-back plant level, open between the piers.
    m.column(0, 0, CROWN, 13.0, 113.35-CROWN, "4c4f4b", n=26, cap=False)
    shelf(m, 12.9, GLASS_R+.05, 0, tau, CROWN+.03, ROOF, 26)
    if m.detail:
        for bay in range(BAYS):
            c = bay_angle(bay)
            for z in (109.7, 110.75, 111.8):
                band(m, 13.08, c-OPENING, c+OPENING, z, z+.62, metal("6c706a"))
    # Two empty sign frames, without lettering.
    for bay in (1, 10):
        c = bay_angle(bay)
        band(m, 14.95, c-.105, c+.105, 111.2, 112.55, metal("5d5650"), 2)
        if m.detail:
            band(m, 14.98, c-.11, c+.11, 111.07, 111.2, BRONZE, 2)
            band(m, 14.98, c-.11, c+.11, 112.55, 112.68, BRONZE, 2)
    # The curved cornice: soffit, bright lip, sloping upper surface and roof kerb.
    m.cap(circle(0, 0, 13.0, n)[::-1], 113.35, SOFFIT)
    shelf(m, 12.95, 14.95, 0, tau, 113.35, SOFFIT, n, True)
    profile = [(14.95, 113.35), (15.05, 114.35), (15.42, 115.35), (16.12, 116.2), (17.16, 116.86)]
    m.lathe(0, 0, profile, CORNICE, n)
    m.lathe(0, 0, [(17.16, 116.86), (17.18, 117.1)], RIM, n)
    m.lathe(0, 0, [(17.18, 117.1), (16.3, 116.35), (15.5, 115.6), (14.75, 114.75), (14.5, DECK)], RIM, n)
    m.cap(circle(0, 0, 14.5, n), DECK, ROOF)
    if m.detail:
        for i in range(52):
            a = tau*i/52
            for (r, z), (s, w) in (((14.8, 114.86), (15.5, 115.66)), ((15.5, 115.66), (17.1, 117.09))):
                d = .045
                m.quad(at(r, a-d/r, z), at(s, a-d/s, w), at(s, a+d/s, w), at(r, a+d/r, z), "d1d4ca")


def survey(x, y):
    """East and north survey offsets into the turned model frame."""
    a = -radians(TURN)
    return x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)


def unit(m, x, y, w, d, h, tint, turn=0, z=DECK, top=None):
    m.box(*survey(x, y), z, w, d, h, tint, radians(turn-TURN), top=top, bottom=False)


def rooftop(m):
    n = 32 if m.detail else 16
    m.column(0, 0, DECK, 6.08, 119.85-DECK, DRUM, n=n, cap="a39e92")
    # Raised northeast sector of the round machine room.
    a, b = radians(-21-TURN), radians(79-TURN)
    arc = [at(6.08, a+(b-a)*i/7, 0)[:2] for i in range(8)]
    m.prism([survey(-.15, .35)]+arc, 119.85, 121.05, DRUM, cap="989387")
    if m.detail:
        for i in range(6):
            p = a+(b-a)*(i+.5)/6
            band(m, 6.13, p-.1, p+.1, 120.05, 120.8, BRONZE)
    # Air handlers and ducts at their surveyed positions and heights.
    unit(m, -8.6, 6.5, 4.0, 3.5, 2.8, "c9c8bf", -37)
    unit(m, -6.0, 4.5, 3.2, 1.8, 2.0, STEEL, -37)
    unit(m, -8.0, -7.2, 2.5, 2.6, 2.6, "c9c8bf", 38)
    unit(m, -5.8, -5.3, 3.0, 1.7, 2.3, STEEL, 38)
    unit(m, -2.8, -10.5, 2.1, 4.1, 1.15, "c9c8bf", -4)
    unit(m, 6.7, -9.7, 2.0, 1.7, .95, "c9c8bf", 32)
    unit(m, 3.4, -4.4, 1.3, 1.0, .45, "c9c8bf", -35, 119.85)
    unit(m, 9.0, -5.2, 3.8, 5.0, 3.6, STEEL, -25)
    unit(m, 6.4, -4.4, 2.0, 2.2, 2.4, "8a8c88", -25)
    if m.detail:
        for x, y in ((9.55, -4.05), (8.5, -6.35)):
            px, py = survey(x, y)
            m.column(px, py, DECK+3.6, .95, .28, "d6d7d0", 10, cap="444845")
    # Flagpole. Its existence is confirmed in photos, its height is estimated.
    x, y = survey(4.4, 2.5)
    m.beam((x, y, 121.05), (x, y, 125.7), .07, "d8d8d2", 4)
    s, t = survey(1.75, .85)
    def cloth(u, z):
        return x+s*u, y+t*u, z
    def stripe(u, v, z, top, tint):
        m.quad(cloth(u, z), cloth(v, z), cloth(v, top), cloth(u, top), tint)
        m.quad(cloth(v, z), cloth(u, z), cloth(u, top), cloth(v, top), tint)
    rows = 5
    for i in range(rows):
        z = 124.15+i*.28
        stripe(0 if i < 2 else .42, 1, z, z+.28, "b34a48" if i % 2 == 0 else "e8e3d8")
    stripe(0, .42, 124.71, 125.55, "3b4b72")


def build(m):
    # Dark glazing behind every room. Ledges and piers sit in front of it.
    m.column(0, 0, 0, GLASS_R, CROWN, DARK, n=52 if m.detail else 26, cap=ROOF)
    for bay in range(BAYS):
        pier(m, bay)
        lobby(m, bay)
        for floor in range(ROOMS):
            room(m, bay, floor)
        for floor in range(ROOMS+1):
            ledge(m, bay, floor)
            shield(m, bay, floor)
    crown(m)
    rooftop(m)
    # Low, warm light at the public floors.
    for bay in (0, 3, 6, 9, 11):
        x, y, z = at(15.3, bay_angle(bay), 1.2)
        m.light(x, y, z, 3.4, "ffc98d")
