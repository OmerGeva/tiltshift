"""Stevenson Building, 601 Mission Street at Second Street, 1907. See source.json.

Local +X faces Second Street (northeast) and local +Y faces Mission Street
(northwest). Paired windows sit in tall brick recesses above dark shopfronts.
"""
from math import cos, pi, sin
from art import brick, glass, metal, window

PLACE = dict(name="Stevenson Building", at=[-122.39977230, 37.78768028], angle=44.7,
             group="building", view=[1, 1, 12, 19.5, 50, 166], detail=50,
             replace=[[[-11.0, 14.6], [-11.0, -13.8], [11.9, -14.2], [11.6, 14.9]]])

X, Y = 11.565, 15.325      # half width and half depth at the street brick
ROOF, TOP = 24.3, 25.55    # deck and street parapet
PANEL, DEEP = -.13, -.42   # recessed brick field and glass plane

CLAY = brick("a57e64")
FIELD = brick("9b745b")
PLAIN = "a47d63"
SILL = "8a6853"
JOINT = "836250"
PARTY = brick("ac8c76")
IRON = "343b42"
IRON_HI = "465059"
BLACK = "2b3035"
FRAME = "33393d"
WHITE = "dedbd2"
CURB = "c6c5bf"
UNIT = metal("a9afb0")
PANES = [glass("4d5f69"), glass("596c75"), glass("44545e")]
BLIND = glass("b3b1a6")
LAMP = window("8d7f66")
SHOP = window("93866d")

# Window sill and head above the street for floors three to six.
ROWS = [(9.9, 12.05), (13.5, 15.65), (17.1, 19.25), (20.8, 22.6)]
PAIR, POST = 3.2, .5       # window pair and its brick mullion


def bar(w, a, b, z0, z1, back, front, tint, under=False, ends=True, top=True):
    """Projecting strip on a wall. Its hidden back is left out."""
    q, p = w.model.quad, w.pt
    q(p(a, z0, front), p(b, z0, front), p(b, z1, front), p(a, z1, front), tint)
    if top:
        q(p(a, z1, front), p(b, z1, front), p(b, z1, back), p(a, z1, back), tint)
    if under:
        q(p(a, z0, back), p(b, z0, back), p(b, z0, front), p(a, z0, front), tint)
    if ends:
        q(p(a, z0, back), p(a, z0, front), p(a, z1, front), p(a, z1, back), tint)
        q(p(b, z0, front), p(b, z0, back), p(b, z1, back), p(b, z1, front), tint)


def course(m, out, z0, z1, tint, inner=-.3, under=True):
    """L-shaped moulding along both streets, closed at the party walls."""
    m.prism([(X+out, -Y), (X+out, Y+out), (-X, Y+out), (-X, Y+inner),
             (X+inner, Y+inner), (X+inner, -Y)], z0, z1, tint, bottom=under)


def pane(face, row, bay, half):
    k = (face*29+row*17+bay*23+half*11+row*bay*7) % 21
    if k in (3, 8, 17):
        return LAMP
    return BLIND if k in (1, 6, 12, 15, 19) else PANES[k % 3]


def sash(m, w, s, z0, z1, wide, tint):
    """Double-hung wood window. The same rooms are lit at both scales."""
    if m.detail:
        w.panel(s, z0, wide, z1-z0, FRAME, DEEP)
        mid = (z0+z1)/2
        w.panel(s, z0+.09, wide-.18, mid-z0-.13, tint, DEEP+.04)
        w.panel(s, mid+.04, wide-.18, z1-mid-.13, tint, DEEP+.07)
    else:
        w.panel(s, z0, wide, z1-z0, tint, DEEP)


def arch(m, w, c, half):
    """Flat segmental head over a second-floor pair, with jack-arch joints."""
    n = 8 if m.detail else 4
    p, q = w.pt, m.quad
    at = [(c+half*(2*i/n-1), 8.72-.5*(2*i/n-1)**2) for i in range(n+1)]
    for (s, z), (t, y) in zip(at, at[1:]):
        q(p(s, z, 0), p(t, y, 0), p(t, 9.35, 0), p(s, 9.35, 0), CLAY)
        q(p(s, z, DEEP), p(t, y, DEEP), p(t, y, 0), p(s, z, 0), SILL)
    if m.detail:
        for i in range(9):
            a = (i-4)*.105
            s, z = c+half*(i-4)/4.3, 8.78-.5*((i-4)/4.3)**2
            top = 9.33
            d = (top-z)*a*1.6
            q(p(s-.03, z, .012), p(s+.03, z, .012), p(s+d+.03, top, .012),
              p(s+d-.03, top, .012), JOINT)


def upper(m, w, centres, face):
    """Brick grid from the shopfront cornice to the main cornice."""
    half, wide = PAIR/2, (PAIR-POST)/2
    marks = [0]+[e for c in centres for e in (c-half, c+half)]+[w.length]
    piers = list(zip(marks[::2], marks[1::2]))
    for a, b in piers:
        bar(w, a, b, 5.2, 23.3, DEEP, 0, CLAY, top=False)
        if m.detail:
            for k in range(8):         # rusticated second floor
                w.panel((a+b)/2, 6.3+k*.37, b-a, .055, JOINT, .012)
            # Narrow raised edge framing the tall recess and the top floor.
            for s in (a+.14, b-.14):
                w.panel(s, 9.95, .07, 10.2, JOINT, .012)
                w.panel(s, 20.85, .07, 2.05, JOINT, .012)
    for i, c in enumerate(centres):
        a, b = c-half, c+half
        bar(w, a, b, 5.2, 6.05, DEEP, 0, CLAY, ends=False)
        bar(w, c-POST/2, c+POST/2, 6.05, 8.74, DEEP, -.02, CLAY, top=False)
        for h in (0, 1):
            s = c+(h-.5)*(wide+POST)
            # The arched head covers the square top corners of these sashes.
            sash(m, w, s, 6.05, 8.72, wide, pane(face, 0, i, h))
        arch(m, w, c, half)
        for lo, hi in ((9.35, 9.9), (12.05, 13.5), (15.65, 17.1), (19.25, 20.8), (22.6, 23.3)):
            bar(w, a, b, lo, hi, DEEP, PANEL, FIELD, under=m.detail, ends=False)
            if m.detail and hi < 23:
                bar(w, a, b, hi-.13, hi+.02, PANEL, PANEL+.08, SILL, ends=False)
        bar(w, c-POST/2, c+POST/2, 9.9, 22.6, DEEP, PANEL-.02, FIELD, top=False)
        for r, (lo, hi) in enumerate(ROWS):
            for h in (0, 1):
                s = c+(h-.5)*(wide+POST)
                sash(m, w, s, lo, hi, wide, pane(face, r+1, i, h))


def shopfront(m, w, a, b, units, posts, face, doors=()):
    """Dark timber and iron shopfront with a multi-pane transom."""
    pitch = (b-a)/units
    bar(w, a, b, -.8, .5, -.6, -.2, BLACK, ends=False)
    w.panel((a+b)/2, .5, b-a, 4.25, glass("3c4a52"), -.34)
    for k in range(units+1):
        s, r = a+k*pitch, .3 if k in posts else .1
        if r < .2 and not m.detail:
            continue
        lo, hi = max(a, s-r), min(b, s+r)
        bar(w, lo, hi, -.8, 4.75, -.4, -.04, IRON, top=False)
        if m.detail and r > .2:
            bar(w, lo+.12, hi-.12, .6, 4.4, -.04, 0, IRON_HI)
    bar(w, a, b, 2.78, 2.98, -.36, -.12, IRON, under=True, ends=False)
    for k in range(units):
        c = a+(k+.5)*pitch
        if (k*5+face*3) % 7 in (1, 4):
            w.panel(c, .62, pitch-.62, 2.1, SHOP, -.3)
        if k in doors:
            w.panel(c, 0, 1.9, 2.72, FRAME, -.16)
            for d in (-.46, .46):
                w.panel(c+d, .2, .72, 2.35, PANES[0], -.12)
        if m.detail:
            for j in range(1, 5):
                s = a+k*pitch+j*pitch/5
                w.panel(s, 2.98, .05, 1.75, IRON, -.28)


def entrance(m, w, a, b):
    """Brick office entrance with an arched door under a bracketed balcony."""
    c, r, spring = (a+b)/2, .92, 2.55
    p, q = w.pt, m.quad
    n = 10 if m.detail else 6
    bar(w, a, c-r, -.8, 5.2, DEEP, 0, CLAY, top=False)
    bar(w, c+r, b, -.8, 5.2, DEEP, 0, CLAY, top=False)
    at = [(c-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (s, z), (t, y) in zip(at, at[1:]):
        q(p(s, z, 0), p(t, y, 0), p(t, 5.2, 0), p(s, 5.2, 0), CLAY)
        q(p(s, z, DEEP), p(t, y, DEEP), p(t, y, 0), p(s, z, 0), SILL)
        if m.detail:
            k = 1.18
            q(p(s, z, .05), p(t, y, .05), p(c+(t-c)*k, spring+(y-spring)*k, .05),
              p(c+(s-c)*k, spring+(z-spring)*k, .05), SILL)
    w.panel(c, -.1, 2*r, spring+r+.1, FRAME, -.4)
    w.panel(c, .15, 1.1, 2.2, LAMP, -.34)
    w.panel(c, 2.6, 1.2, .55, LAMP, -.34)
    # Sheet-metal hood drawn as a shallow balcony on scrolled brackets.
    bar(w, a+.12, b-.05, 4.95, 5.2, 0, .85, IRON, under=True)
    bar(w, a+.3, b-.2, 5.2, 6.15, 0, .68, IRON, ends=True)
    bar(w, a+.2, b-.1, 6.15, 6.3, 0, .78, IRON_HI, under=True)
    for s in (a+.62, c, b-.55):
        bar(w, s-.17, s+.17, 4.15, 4.95, 0, .55, IRON, under=True)
        if m.detail:
            bar(w, s-.12, s+.12, 3.75, 4.15, 0, .28, IRON, under=True)
    if m.detail:
        k = 13
        for i in range(k):
            s = a+.5+(b-a-.9)*i/(k-1)
            bar(w, s-.055, s+.055, 5.28, 6.08, .68, .73, IRON_HI, top=False)
        m.light(*p(c, 3.6, .8), 4.5, "ffc98a")


def fire_escape(m, w):
    """Iron balconies and stairs. The levels and extent come from lidar."""
    a, b, out = 8.4, 15.3, 1.15
    levels = [5.75, 9.35, 13.2, 16.85, 20.4]
    rust = "3a3532"
    for i, z in enumerate(levels):
        bar(w, a, b, z-.07, z+.03, .02, out, rust, under=True)
        if m.detail:
            for h in (.5, .95):
                m.rail([w.pt(a, z+h, 0), w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h, 0)],
                       .025, rust, 3)
            for k in range(15):
                s = a+(b-a)*k/14
                m.beam(w.pt(s, z, out), w.pt(s, z+.95, out), .014, rust, 3)
        else:
            bar(w, a, b, z+.88, z+.97, out-.04, out, rust, ends=False, top=False)
        if i:
            lo = levels[i-1]
            for d in (.35, .85) if m.detail else (.6,):
                m.beam(w.pt(12.9, z, d), w.pt(11.1, lo+.03, d), .045, rust, 4 if m.detail else 3)
            if m.detail:
                for k in range(1, 10):
                    t = k/10
                    s, y = 11.1+1.8*t, lo+(z-lo)*t
                    m.quad(w.pt(s-.1, y, .85), w.pt(s+.1, y, .85), w.pt(s+.1, y, .35), w.pt(s-.1, y, .35), rust)
    # Folded drop ladder and the standpipe beside it.
    for d in (.95, 1.3):
        m.beam(w.pt(8.75, 4.2, d), w.pt(8.75, 7.3, d), .035, rust, 4 if m.detail else 3)
    m.beam(w.pt(14.75, 5.8, .12), w.pt(14.75, 26.2, .12), .06, "9a7455", 6 if m.detail else 3)


def cornice(m, walls):
    course(m, .1, 23.25, 23.5, IRON_HI)
    course(m, .05, 23.5, 23.85, IRON, under=False)
    course(m, .3, 23.85, 24.02, IRON)
    course(m, .62, 24.22, 24.4, IRON)
    course(m, .85, 24.4, 24.6, IRON_HI)
    course(m, .1, 24.02, 24.22, IRON, under=False)
    for w in walls if m.detail else ():
        n = round(w.length/.42)
        for i in range(n):
            s = (i+.5)*w.length/n
            bar(w, s-.1, s+.1, 24.02, 24.22, .1, .52, IRON_HI, under=True, top=False)
    # Sheet-metal parapet, then the canted roof edge behind it.
    m.prism([(X+.2, -Y), (X+.2, Y+.2), (-X, Y+.2), (-X, Y-.35), (X-.35, Y-.35), (X-.35, -Y)],
            24.6, TOP, IRON, cap=WHITE)
    m.quad((X-.35, Y-.35, TOP-.12), (-X, Y-.35, TOP-.12), (-X, Y-1.75, ROOF), (X-1.75, Y-1.75, ROOF), WHITE)
    m.quad((X-.35, -Y, TOP-.12), (X-.35, Y-.35, TOP-.12), (X-1.75, Y-1.75, ROOF), (X-1.75, -Y, ROOF), WHITE)


def hipped(m, x0, x1, y0, y1, base, eave, peak, wall, roof, small=.12):
    """Curb or penthouse with a pyramid top."""
    a = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    cx, cy = (x0+x1)/2, (y0+y1)/2
    m.sides(a, base, a, eave, wall)
    m.prism(a, eave, peak, roof, roof=[(cx+(x-cx)*small, cy+(y-cy)*small) for x, y in a])


def rooftop(m):
    # Party-wall parapets. The west one has a small light well near the rear.
    m.box(-X+.2, 2.0, ROOF-.3, .4, 26.3, 1.0, PARTY, top=CURB, bottom=False)
    m.box(0, -Y+.2, ROOF-.3, 2*X, .4, 1.15, PARTY, top=CURB, bottom=False)
    m.box(-9.95, -10.6, ROOF-.1, 1.0, 6.9, .85, WHITE, bottom=False)
    m.box(-X+.55, -12.4, ROOF, 1.1, 2.8, .45, CURB, top="30383c", bottom=False)
    # Two penthouses with low pyramid roofs, the tallest parts of the building.
    hipped(m, -X+.05, -9.1, 9.7, 12.35, ROOF-.2, 27.15, 27.95, WHITE, CURB)
    hipped(m, 6.1, 10.1, -15.0, -11.35, ROOF-.2, 27.3, 28.2, WHITE, CURB)
    for x, y in ((6.6, -11.7), (6.25, -14.4)):
        m.column(x, y, 27.2, .17, 1.4, metal("8f9596"), 8 if m.detail else 5)
    if m.detail:
        m.box(8.1, -11.32, ROOF, .95, .08, 2.1, "8c9294", bottom=False)
        m.box(-9.07, 11.0, ROOF, .08, .9, 2.1, "8c9294", bottom=False)
    # Five pyramid skylights in the open deck.
    for x, y in ((-3.0, .3), (2.65, .3), (-8.85, -4.1), (-3.0, -8.2), (2.65, -8.2)):
        hipped(m, x-1.7, x+1.7, y-1.3, y+1.3, ROOF, 24.7, 25.4, WHITE, glass("8a999d"))
        if m.detail:
            for sx in (-1, 1):
                for sy in (-1, 1):
                    m.beam((x+sx*1.7, y+sy*1.3, 24.72), (x+sx*.2, y+sy*.16, 25.42), .04, WHITE, 4)
    # Condenser rows and the ducts between them.
    units = [(-5.4, -2.4, 1.4, 1.1), (-3.75, -2.4, 1.2, 1.1), (-2.25, -2.4, 1.2, 1.1), (-.8, -2.4, 1.1, 1.1),
             (-4.2, -5.65, 1.1, 1.5), (-2.15, -5.65, 1.1, 1.5),
             (2.2, -11.6, 1.2, 1.4), (3.7, -11.6, 1.3, 1.3), (5.2, -11.7, .8, 1.3),
             (-7.8, -8.4, 1.5, 2.8), (-3.15, -12.6, 1.2, 1.2)]
    for x, y, a, b in units:
        m.box(x, y, ROOF, a, b, 1.03, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, 25.33, min(a, b)*.38, .06, "4c5457", 10)
            m.quad((x-a/2+.1, y+b/2+.015, 24.5), (x-a/2+.1, y+b/2+.015, 25.15),
                   (x+a/2-.1, y+b/2+.015, 25.15), (x+a/2-.1, y+b/2+.015, 24.5), "70787a")
    m.box(-5.85, -10.5, ROOF, 1.4, 7.6, .78, UNIT, bottom=False)
    m.box(-8.2, 1.95, ROOF, 5.7, .8, .88, UNIT, bottom=False)
    m.box(-5.6, 2.5, ROOF, 1.2, 1.5, 1.0, UNIT, bottom=False)
    m.box(-2.55, 2.72, ROOF, 5.0, 1.0, .45, WHITE, bottom=False)
    m.box(-10.0, 7.7, ROOF, 1.3, 2.5, .7, WHITE, top=CURB, bottom=False)
    for x, y in ((4.25, 8.1), (1.75, 4.1), (4.25, 4.1)):
        m.box(x, y, ROOF, 1.3, 1.3, .55, WHITE, bottom=False)
    m.column(8.75, 13.1, ROOF, .09, 1.8, metal("8f9596"), 6 if m.detail else 3)


def build(m):
    # Interior core behind the glass, with the two exposed party walls.
    k = DEEP-.25
    core = [(-X, -Y), (X+k, -Y), (X+k, Y+k), (-X, Y+k)]
    m.prism(core, -.8, ROOF, PARTY, cap=WHITE)
    second = m.wall((X, -Y), (X, Y))
    mission = m.wall((X, Y), (-X, Y))
    # Close the slot between the core and each facade at the party walls.
    m.quad((X+k, -Y, -.8), (X, -Y, -.8), (X, -Y, TOP), (X+k, -Y, TOP), PLAIN)
    m.quad((-X, Y, -.8), (-X, Y+k, -.8), (-X, Y+k, TOP), (-X, Y, TOP), PLAIN)

    upper(m, second, [3.7+5.81*i for i in range(5)], 1)
    upper(m, mission, [3.7+5.243*i for i in range(4)], 0)

    # Street level. Brick returns hold the corner, and the office door is west.
    bar(second, 0, .9, -.8, 5.2, -.6, 0, IRON, top=False)
    bar(second, second.length-1.3, second.length, -.8, 5.2, -.6, 0, CLAY, top=False)
    bar(mission, 0, 1.3, -.8, 5.2, -.6, 0, CLAY, top=False)
    shopfront(m, second, .9, second.length-1.3, 10, (0, 2, 4, 6, 8, 10), 1, (5,))
    shopfront(m, mission, 1.3, 18.9, 7, (0, 2, 5, 7), 0, (1, 5))
    entrance(m, mission, 18.9, mission.length)
    for w, a, b in ((second, 0, second.length), (mission, 0, 18.9)):
        # Blank fascia and shopfront cornice, no lettering.
        bar(w, a, b, 4.72, 5.0, -.4, .1, IRON, under=True)
        bar(w, a, b, 5.0, 5.2, -.1, .34, IRON_HI, under=True)
    # Brick courses under the second- and third-floor windows.
    course(m, .1, 5.75, 6.0, SILL)
    course(m, .1, 9.42, 9.6, SILL)
    course(m, .2, 9.6, 9.8, SILL)
    course(m, .08, 20.5, 20.68, SILL)
    fire_escape(m, mission)
    cornice(m, (second, mission))
    rooftop(m)
