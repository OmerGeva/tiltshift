"""231-233 Grant Avenue, a 1907 loft on the corner of Campton Place.

Local metres above the Grant Avenue sidewalk. +X faces Grant Avenue and -Y
faces the Campton Place alley. See source.json for measurements and estimates.
"""
from math import cos, sin, tau

from art import brick, glass, metal, window

PLACE = dict(
    name="231–233 Grant Avenue", at=[-122.4055955, 37.7891693], angle=9.18,
    group="building", order=72, view=[7, 0, 12.5, 20.1, 54, 276], detail=60,
    replace=[[[-12.3, -3.6], [11.9, -3.6], [11.9, 3.6], [-12.3, 3.6]]])

W, E, S, N = -12.44, 12.1, -3.87, 3.84
PLAN = [(W, S), (E, S), (E, N), (W, N)]
ROOF, PARAPET, CROWN = 23.0, 23.8, 24.1
FLOORS = (5.6, 9.8, 13.95, 18.15)       # fire escape landings, from laser returns
SILL, HEAD = .95, 3.6

FRONT = "9c9d9b"
GROOVE = "737473"
LEDGE = "b0b1ae"
TRIM = "dfdcd3"
SHADE = "b9b6ae"
BAND = "8c9cad"
GRANITE = "a1a3a6"
SIDE = brick("979290")
PARTY = "a09c98"
DARK = metal("2e3236")
STEEL = metal("a4a8aa")
PANE = glass("47545e")
ROOM = window("c7a678")
SHOP = window("b0956c")


def bar(w, s, z, width, h, depth, tint):
    """A projecting course or post, sunk slightly into its wall."""
    w.box(s, z, width, depth+.06, h, tint, out=depth/2-.03)


def strip(m, w, a, b, half, out, tint):
    """A flat diagonal brace, seen through the glass."""
    m.quad(w.pt(a[0], a[1]-half, out), w.pt(b[0], b[1]-half, out),
           w.pt(b[0], b[1]+half, out), w.pt(a[0], a[1]+half, out), tint)


def disc(m, w, s, z, r, out, tint, n=14):
    at = [w.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(at[0], at[i], at[i+1], tint)


def street_level(m, w):
    L = w.length
    # Granite base, with the shop at the south and the office door at the north.
    w.panel(L/2, -1, L, 5.95, GRANITE, .05)
    for s, width in ((.4, .8), (4.72, .62), (L-.4, .8)):
        bar(w, s, -1, width, 5.9, .16, GRANITE)
    w.panel(2.6, 0, 3.6, 4.85, DARK, .08)
    w.panel(1.95, .62, 2.2, 2.2, PANE, .12)
    w.panel(1.5, .75, 1.0, 1.75, SHOP, .15)
    w.panel(3.75, .1, .95, 2.72, PANE, .12)
    bar(w, 2.6, 2.95, 3.62, .85, .2, SHADE)          # blank sign panel
    if m.detail:
        for i in range(4):
            w.panel(1.27+i*.89, 3.9, .8, .85, PANE, .12)
        bar(w, 3.17, .1, .1, 2.8, .2, DARK)
        bar(w, 1.98, .1, 2.3, .42, .2, "56565e")
    else:
        w.panel(2.6, 3.9, 3.47, .85, PANE, .12)
    # Recessed entry below a bracketed hood and a round window.
    w.panel(5.95, 0, 1.75, 3.55, DARK, .08)
    w.panel(5.6, .1, .8, 2.3, PANE, .12)
    w.panel(5.95, 2.85, 1.6, .65, GRANITE, .12)
    bar(w, 5.95, 3.62, 3.0, .2, .32, TRIM)
    bar(w, 5.95, 3.82, 3.2, .17, .5, TRIM)
    if m.detail:
        for s in (4.8, 7.1):
            bar(w, s, 3.12, .2, .5, .3, TRIM)
        disc(m, w, 5.95, 4.45, .36, .11, TRIM)
        disc(m, w, 5.95, 4.45, .23, .14, PANE)
    # Two-step belt over the whole base, returned on the alley corner.
    for z, h, d, tint in ((4.87, .3, .2, TRIM), (5.17, .17, .38, TRIM),
                          (5.34, .72, .14, BAND), (6.06, .4, .32, TRIM)):
        bar(w, L/2, z, L, h, d, tint)


def bays(m, w):
    L, mid = w.length, w.length/2
    lights = {(0, 2), (2, 0)}
    for f, floor in enumerate(FLOORS):
        z, h = floor+SILL, HEAD-SILL
        top = f == 3
        group = 4.3 if top else 4.75
        if top:
            h = 2.3
        w.panel(mid, z, group, h, TRIM, .05)
        pitch = group/3
        for i in range(3):
            s = mid+(i-1)*pitch
            width = pitch-(.52 if top else .2)
            tint = ROOM if (f, i) in lights else PANE
            w.panel(s, z+.1, width, h-.2, tint, .09)
            if m.detail:
                bar(w, s, z+h*(.5 if top else .66), width, .08, .13, TRIM)
        if m.detail:
            bar(w, mid, z-.13, group+.35, .14, .26, LEDGE)
            if not top:
                # Seismic frame behind the outer lights of each group.
                a, b = mid-pitch*1.42, mid+pitch*1.42
                strip(m, w, (a, z+.18), (mid-pitch*.58, z+h*.62), .085, .11, SHADE)
                strip(m, w, (mid+pitch*.58, z+h*.62), (b, z+.18), .085, .11, SHADE)
                bar(w, mid, z+h, group+.12, .14, .2, TRIM)
        if top:
            for s in (mid-pitch/2, mid+pitch/2):
                m.column(*w.xy(s, .2), z, .19, h, TRIM, 10 if m.detail else 5)
    # Horizontal boarding. Courses stop at the window openings.
    if m.detail:
        z = 6.75
        while z < 21.3:
            clear = any(f+SILL-.2 < z < f+HEAD+.1 for f in FLOORS)
            for s, width in (((.7, 1.4), (L-.7, 1.4)) if clear else ((mid, L),)):
                w.panel(s, z, width, .07, GROOVE, .035)
                w.panel(s, z+.07, width, .05, LEDGE, .035)
            z += .415
        # Plain plaques on the top-floor piers, abstracted from the ornament.
        for s in (.72, L-.72):
            bar(w, s, 19.85, .62, 1.05, .16, TRIM)
            bar(w, s, 20.9, .5, .34, .22, GROOVE)
            for k in range(3):
                w.panel(s, 20.05+k*.28, .42, .05, SHADE, .18)


def crown(m, w, alley):
    L, mid = w.length, w.length/2
    # Moulded frieze, scroll brackets and a low parapet above the cornice.
    for z, h, d, tint in ((21.45, .22, .24, TRIM), (21.67, 1.05, .1, SHADE),
                          (22.72, .22, .42, TRIM), (22.94, .3, .62, TRIM),
                          (23.24, .5, .3, BAND), (23.74, .36, .4, TRIM)):
        # One mitred-looking box wraps the front and the alley corner.
        x0, y0 = E-.55, S-d
        m.box((x0+E+d)/2, (y0+N)/2, z, E+d-x0, N-y0, h, tint)
    spots = (.3, 1.25, 2.95, 4.75, 6.45, L-.3)
    for s in spots:
        bar(w, s, 21.8, .26, .94, .42, TRIM)
        if m.detail:
            bar(w, s, 21.62, .2, .2, .26, TRIM)
    if m.detail:
        for a, b in zip(spots[1:4], spots[2:5]):
            s, width = (a+b)/2, b-a-.55
            w.panel(s, 21.98, width, .48, GROOVE, .13)
            w.panel(s, 22.05, width-.14, .34, TRIM, .15)
        for i in range(18):
            bar(w, .25+i*(L-.5)/17, 22.58, .15, .14, .3, SHADE)
    bar(alley, alley.length-.3, 21.8, .26, .94, .42, TRIM)


def alley_side(m, w):
    L = w.length
    # The granite and the belt turn the corner for one short bay.
    bar(w, L-.5, -1, 1.0, 5.85, .12, GRANITE)
    bar(w, L-.5, 4.87, 1.0, .3, .2, TRIM)
    bar(w, L-.5, 5.34, 1.0, .72, .14, BAND)
    bar(w, L-.5, 6.06, 1.0, .4, .32, TRIM)
    lights = {(0, 1), (1, 4), (2, 2), (3, 5), (3, 0)}
    for f, floor in enumerate(FLOORS):
        z = floor+SILL
        for i in range(6):
            s = 2.5+i*3.8
            half = .92
            for side in (-1, 1):
                lit = (f, i) in lights and side == (1 if f % 2 else -1)
                if lit or m.detail:
                    w.panel(s+side*half/2, z, half-.12, 2.3,
                            ROOM if lit else PANE, .07)
            if m.detail:
                w.panel(s, z-.08, 2*half+.1, 2.46, TRIM, .04)
                bar(w, s, z+1.15, 2*half, .07, .11, TRIM)
                bar(w, s, z-.2, 2.1, .13, .16, SHADE)
            else:
                w.panel(s, z, 1.8, 2.3, PANE, .04)
    # Service openings at the alley. Their positions are estimates.
    for s, width, h in ((3.0, 1.3, 2.4), (6.3, 1.6, 2.4), (14.2, 2.2, 2.0), (18.6, 2.2, 2.0)):
        w.panel(s, .35 if width < 2 else 1.3, width, h, DARK, .05)
        if width > 2:
            w.panel(s, 1.4, width-.2, h-.2, PANE, .08)
    # Iron fire escape near Grant Avenue.
    s, width, deep = 21.5, 3.7, 1.02
    for f, z in enumerate(FLOORS):
        w.box(s, z, width, deep, .1, DARK, out=deep/2)
        path = [w.pt(s-width/2, z+1, .03), w.pt(s-width/2, z+1, deep-.03),
                w.pt(s+width/2, z+1, deep-.03), w.pt(s+width/2, z+1, .03)]
        if m.detail:
            m.rail(path, .03, DARK, 3)
            for i in range(10):
                q = s-width/2+width*i/9
                m.beam(w.pt(q, z, deep-.03), w.pt(q, z+1, deep-.03), .018, DARK, 3)
            if f < 3:
                rise = FLOORS[f+1]-z
                for out in (.38, .82):
                    m.beam(w.pt(s-1.3, z+.1, out), w.pt(s+1.3, z+rise, out), .035, DARK, 3)
                for i in range(1, 10):
                    q, y = s-1.3+2.6*i/10, z+.1+(rise-.1)*i/10
                    m.beam(w.pt(q, y, .38), w.pt(q, y, .82), .025, DARK, 3)
        else:
            m.beam(path[1], path[2], .045, DARK, 3)
    m.beam(w.pt(8.2, 0, .12), w.pt(8.2, 23.2, .12), .08, STEEL, 5 if m.detail else 3)


def poles(m, w):
    """Two raked poles with plain cloth beside the belt."""
    for s, side in ((.25, -1), (w.length-.6, 1)):
        a, b = w.pt(s, 6.0, .2), w.pt(s+side*.1, 7.0, 1.35)
        m.beam(a, b, .045, DARK, 5 if m.detail else 3)
        x, y = w.xy(s+side*.1, 1.0)
        m.box(x, y, 3.95, .55, .05, 2.55, "e9e8e3")


def rim(m, x0, x1, y0, y1, z, top, t, tint):
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    m.cap(outer, top, SHADE, [inner[::-1]])
    return inner


def roof(m):
    m.cap(PLAN, ROOF, "9d9d9b")
    # Alley parapet, front return and the short exposed north-west run.
    m.box((W+E)/2, S+.15, ROOF, E-W, .3, PARAPET-ROOF, SIDE, top=SHADE, bottom=False)
    m.box(E-.4, .15, ROOF, .8, N-S-.35, CROWN-ROOF-.02, FRONT, top=SHADE, bottom=False)
    m.box(-9.4, N-.14, ROOF, 6.0, .28, PARAPET-ROOF, SIDE, top=SHADE, bottom=False)
    # Rear stair and lift head with a rimmed roof and plant on top.
    x0, x1, y0, y1 = W+.02, -8.25, S+.01, 1.65
    inner = rim(m, x0, x1, y0, y1, ROOF-.1, 26.25, .25, PARTY)
    m.cap(inner, 26.0, "b1ada6")
    m.box(-11.25, -.6, 26.0, 1.3, 3.3, 1.35, STEEL, bottom=False)
    # Front plant enclosure beside the taller neighbour.
    m.box(7.45, 1.62, ROOF, 4.95, 3.45, 3.55, "a5a39f", top="b8b6b1", bottom=False)
    if m.detail:
        m.box(6.0, 2.0, 26.55, .8, .8, .3, STEEL, bottom=False)
        m.box(9.0, 1.2, 26.55, .8, 1.0, .5, STEEL, bottom=False)
        m.box(7.4, -.13, ROOF+.1, 1.0, .06, 2.1, DARK)
        m.box(-8.22, -1.6, ROOF+.1, .06, .95, 2.1, DARK)
    # Raised curb and the mechanical units along the middle of the roof.
    m.box(-2.0, 0, ROOF, 11.4, 2.2, .75, "8b8b89", bottom=False)
    for x, width, h in ((-4.6, 4.5, .68), (-1.0, 1.5, 1.05), (1.6, 3.2, .7)):
        m.box(x, .2, ROOF+.75, width, 1.45, h, STEEL, bottom=False)
        if m.detail:
            for i in range(int(width/1.1)):
                m.column(x-width/2+.65+i*1.1, .2, ROOF+.75+h, .36, .1, DARK, 9)
    m.box(4.0, -1.95, ROOF, 1.7, 1.7, 1.2, STEEL, bottom=False)
    if m.detail:
        for x, y in ((-5.2, -2.7), (-2.6, -2.5), (2.0, 2.2), (8.5, -2.75)):
            m.column(x, y, ROOF, .22, 1.15, STEEL, 7)


def build(m):
    walls = m.walls(PLAN)
    for w, tint, top in zip(walls, (SIDE, FRONT, PARTY, PARTY),
                            (PARAPET, CROWN-.4, ROOF, ROOF)):
        m.quad((*w.a, -2), (*w.b, -2), (*w.b, top), (*w.a, top), tint)
    street_level(m, walls[1])
    bays(m, walls[1])
    crown(m, walls[1], walls[0])
    alley_side(m, walls[0])
    poles(m, walls[1])
    roof(m)
