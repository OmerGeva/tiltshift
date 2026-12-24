"""Rapp Building, 121 Second Street. Reid Brothers, 1907. See source.json.

Local +X runs southeast along Second Street. Local +Y runs back along Minna
Street. The two street walls share a grid of piers in front of recessed glass.
"""
from art import glass, metal, window

PLACE = dict(name="Rapp Building", at=[-122.39919238, 37.78782956], angle=-45.51,
             group="building", view=[0, -1, 14, 19.55, 56, 6], detail=50,
             replace=[[[10.08, 12.22], [10.39, -11.52], [-9.3, -11.53],
                       [-10.96, 10.73], [8.16, 12.09]]])

X, Y = 9.2, 11.325        # half width and half depth to the pier faces
DEEP = .5                 # glass recess behind the piers
ROOF, TOP = 27.3, 28.08   # deck and cornice

STUCCO = "e9dfce"
PANEL = "d8c8b4"
TRIM = "f3ecdf"
SHADE = "c9baa6"
STONE = "d9d0c2"
IRON = "56605c"
DARK = glass("42525b")
PANE = glass("566c78")
BLIND = glass("a9aca6")
LAMP = window("6f7a7a")
AWNING = "4b4258"

# Window sill and head for floors two to seven, estimated from lidar ledges.
ROWS = [(6.05, 8.62), (9.36, 11.78), (12.98, 15.42), (16.62, 19.06), (20.16, 22.75), (24.3, 26.25)]


def bar(w, s0, s1, z0, z1, back, front, tint, under=False, ends=True, top=True):
    """A projecting strip on a wall. Its hidden back is left out."""
    m = w.model
    p = w.pt
    m.quad(p(s0, z0, front), p(s1, z0, front), p(s1, z1, front), p(s0, z1, front), tint)
    if top:
        m.quad(p(s0, z1, front), p(s1, z1, front), p(s1, z1, back), p(s0, z1, back), tint)
    if under:
        m.quad(p(s0, z0, back), p(s1, z0, back), p(s1, z0, front), p(s0, z0, front), tint)
    if ends:
        m.quad(p(s0, z0, back), p(s0, z0, front), p(s0, z1, front), p(s0, z1, back), tint)
        m.quad(p(s1, z0, front), p(s1, z0, back), p(s1, z1, back), p(s1, z1, front), tint)


def course(m, out, z0, z1, tint, inner=-.4, turn=0):
    """An L-shaped moulding around the street corner, with an optional west return."""
    west = [(-X-inner, -Y-inner)]
    if turn:
        west += [(-X-inner, -Y+turn), (-X-min(out, 1.0), -Y+turn)]
        start = (-X-min(out, 1.0), -Y-out)
    else:
        west = [(-X, -Y-inner)]
        start = (-X, -Y-out)
    ring = [start, (X+out, -Y-out), (X+out, Y), (X+inner, Y), (X+inner, -Y-inner)] + west
    m.prism(ring, z0, z1, tint, bottom=True)


def pane_tint(face, row, bay, half):
    k = (face*31 + row*17 + bay*23 + half*7 + row*bay*5) % 19
    if k in (2, 7, 11):
        return LAMP
    return BLIND if k in (4, 9, 15) else PANE


def sash(m, w, s, z0, z1, width, tint):
    """Double-hung window, one lit or dark pane at both scales."""
    if m.detail:
        w.panel(s, z0, width+.18, z1-z0, TRIM, -DEEP+.05)
        w.panel(s, z0+.1, width, z1-z0-.2, tint, -DEEP+.1)
        bar(w, s-width/2, s+width/2, (z0+z1)/2-.05, (z0+z1)/2+.05, -DEEP+.1, -DEEP+.16,
            TRIM, ends=False)
    else:
        w.panel(s, z0+.1, width, z1-z0-.2, tint, -DEEP+.08)


def arch(m, w, a, b, crown, rise, top):
    """Segmental opening for floor six, with its reveal and a raised moulding."""
    n = 10 if m.detail else 4
    at = [(a+(b-a)*i/n, crown-rise*(2*i/n-1)**2) for i in range(n+1)]
    for (s, z), (t, q) in zip(at, at[1:]):
        m.quad(w.pt(s, z, -.18), w.pt(t, q, -.18), w.pt(t, top, -.18), w.pt(s, top, -.18), STUCCO)
        m.quad(w.pt(s, z, -DEEP), w.pt(t, q, -DEEP), w.pt(t, q, -.18), w.pt(s, z, -.18), SHADE)
        if m.detail:
            m.quad(w.pt(s, z+.04, -.02), w.pt(t, q+.04, -.02), w.pt(t, q+.3, -.02), w.pt(s, z+.3, -.02), TRIM)
            m.quad(w.pt(s, z+.3, -.02), w.pt(t, q+.3, -.02), w.pt(t, q+.3, -.18), w.pt(s, z+.3, -.18), TRIM)
            m.quad(w.pt(s, z+.04, -.18), w.pt(t, q+.04, -.18), w.pt(t, q+.04, -.02), w.pt(s, z+.04, -.02), SHADE)


def facade(m, w, bays, face):
    corner, pier = 1.2, 1.02
    pitch = (w.length-corner)/bays
    centres = [corner/2+pitch*(i+.5) for i in range(bays)]
    clear = pitch-pier
    for i in range(bays+1):
        s = corner/2+pitch*i
        # The first Minna pier only closes the corner, so the two do not overlap.
        lo, hi = (0, corner) if i == 0 else (w.length-corner, w.length) if i == bays else (s-pier/2, s+pier/2)
        bar(w, lo, hi, -.8, 4.72, -DEEP-.1, 0, STONE, top=False)
        bar(w, lo, hi, 5.55, TOP-.8, -DEEP, 0, STUCCO, top=False)
        if m.detail:
            bar(w, lo-.06, hi+.06, 4.3, 4.72, 0, .09, TRIM, under=True)
            bar(w, lo-.06, hi+.06, -.8, .45, 0, .08, SHADE)
            # Pilaster drops at the sixth floor and flat panels above them.
            bar(w, lo+.02, hi-.02, 22.05, 22.42, 0, .13, TRIM, under=True)
            c = (lo+hi)/2
            bar(w, c-.17, c+.17, 21.72, 22.05, 0, .1, TRIM, under=True)
            bar(w, lo+.25, hi-.25, 22.6, 23.35, 0, .06, TRIM, under=True)
            bar(w, lo+.25, hi-.25, 24.35, 26.35, 0, .06, TRIM, under=True)
    for b, c in enumerate(centres):
        a, z = c-clear/2, c+clear/2
        shop(m, w, a, z, face, b)
        # Spandrels run between the piers, proud of the glass.
        for lo, hi in ((5.55, 6.02), (8.66, 9.3), (11.82, 12.94), (15.46, 16.58), (19.1, 20.12),
                       (23.4, 24.26), (26.3, TOP-.8)):
            bar(w, a, z, lo, hi, -DEEP, -.18, PANEL if 11 < lo < 20 else STUCCO, under=True, ends=False)
            if 11 < lo < 20:
                bar(w, a, z, hi-.16, hi+.02, -.18, -.02, TRIM, under=True, ends=False)
                if m.detail:
                    bar(w, a+.12, z-.12, lo+.2, hi-.32, -.18, -.13, STUCCO, under=True)
        for r, (lo, hi) in enumerate(ROWS):
            if r == 5:
                side = clear*.23
                for h, (s, wide) in enumerate(((a+side*.55, side*.8), (c, clear*.44), (z-side*.55, side*.8))):
                    sash(m, w, s, lo, hi, wide, pane_tint(face, r, b, h))
                continue
            bar(w, c-.2, c+.2, lo, hi, -DEEP, -.24, PANEL, top=False)
            for h in (0, 1):
                s = c+(h-.5)*(clear/2+.18)
                sash(m, w, s, lo, hi, clear/2-.46, pane_tint(face, r, b, h))
        arch(m, w, a, z, 22.72, .42, 23.42)
        # Scrolled keystone, reduced to stepped blocks.
        bar(w, c-.3, c+.3, 23.05, 23.95, -.18, .5, TRIM, under=True)
        bar(w, c-.24, c+.24, 22.5, 23.05, -.18, .26, TRIM, under=True)


def shop(m, w, a, b, face, bay):
    c, wide = (a+b)/2, b-a
    entry = face == 0 and bay == 0
    if entry:
        bar(w, a, b, -.8, 4.72, -.6, -.22, STONE, top=False, ends=False)
        w.panel(c+.15, 0, 1.75, 2.55, DARK, -.17)
        w.panel(c+.15, 2.85, 1.75, 1.2, window("756a58"), -.17)
        # Bracketed hood over the office entrance, with two acroteria.
        bar(w, a-.75, b+.75, 5.0, 5.75, 0, 1.0, TRIM, under=True)
        for s in (a-.42, b+.42):
            bar(w, s-.24, s+.24, 3.65, 5.0, 0, .62, TRIM, under=True)
            w.model.prism([w.xy(s-.38, .85), w.xy(s+.38, .85), w.xy(s+.38, .55), w.xy(s-.38, .55)],
                          5.75, 6.5, TRIM)
        if m.detail:
            for k in range(6):
                bar(w, a, a+.6, .15+k*.72, .75+k*.72, -.22, -.15, TRIM)
                bar(w, b-.38, b, .15+k*.72, .75+k*.72, -.22, -.15, TRIM)
            m.light(*w.pt(c, 3.0, .7), 5, "ffc98a")
        return
    shops = {(0, 2): 1, (1, 1): 0, (1, 4): 2}
    w.panel(c, -.8, wide, 1.35, IRON, -.42)
    w.panel(c, .55, wide, 4.17, DARK, -.45)
    for k in range(3):
        if shops.get((face, bay)) == k:
            w.panel(a+wide*(k+.5)/3, .7, wide/3-.18, 2.05, window("8a7a63"), -.38)
    if m.detail:
        for k in range(1, 3):
            s = a+wide*k/3
            bar(w, s-.05, s+.05, .55, 3.0, -.45, -.36, IRON, top=False)
        bar(w, a, b, 2.92, 3.05, -.45, -.34, IRON, under=True, ends=False)
    # Sloped fabric awning between each pair of cast stone piers.
    p = w.pt
    m.quad(p(a+.08, 3.2, .62), p(b-.08, 3.2, .62), p(b-.08, 4.35, -.3), p(a+.08, 4.35, -.3), AWNING)
    m.quad(p(a+.08, 2.92, .62), p(b-.08, 2.92, .62), p(b-.08, 3.2, .62), p(a+.08, 3.2, .62), AWNING)
    for s, flip in ((a+.08, 0), (b-.08, 1)):
        t = [p(s, 3.2, -.3), p(s, 3.2, .62), p(s, 4.35, -.3)]
        m.tri(*(t[::-1] if flip else t), AWNING)


def rooftop(m):
    grey, pale = "b5b0a6", "c9c5bb"
    # Deck and party-wall parapets.
    m.cap([(-X+.3, -Y+.3), (X-.3, -Y+.3), (X-.3, Y-.3), (-X+.3, Y-.3)], ROOF, "c3c0b8")
    m.box(-X+.18, 1.45, ROOF-.2, .36, 19.75, 28.0-ROOF+.2, STUCCO, bottom=False)
    m.box(4.72, Y-.17, ROOF-.2, 8.1, .34, 27.95-ROOF+.2, STUCCO, bottom=False)
    m.box(-1.19, Y-.17, ROOF-.2, 3.72, .34, 27.95-ROOF+.2, STUCCO, bottom=False)
    # Stair and service block by the tower.
    m.box(-6.1, 10.1, ROOF, 6.1, 2.45, 30.0-ROOF, pale, top=grey, bottom=False)
    # Gabled machine room.
    x0, x1, xm, y0, y1 = 1.2, 4.15, 2.75, 7.45, Y
    m.sides([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], ROOF, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 29.65, pale)
    m.quad((x0, y0, 29.65), (xm, y0, 30.5), (xm, y1, 30.5), (x0, y1, 29.65), grey)
    m.quad((xm, y0, 30.5), (x1, y0, 29.65), (x1, y1, 29.65), (xm, y1, 30.5), grey)
    m.tri((x0, y0, 29.65), (x1, y0, 29.65), (xm, y0, 30.5), pale)
    m.tri((x1, y1, 29.65), (x0, y1, 29.65), (xm, y1, 30.5), pale)
    m.box(3.5, 6.75, ROOF, 1.4, 1.4, .72, grey, bottom=False)
    # Hipped skylight on a tall curb, against the party wall.
    sx, sy = -7.95, -3.45
    m.box(sx, sy, ROOF, 2.45, 3.4, 29.65-ROOF, pale, top=False, bottom=False)
    lo = [(sx-1.22, sy-1.7), (sx+1.22, sy-1.7), (sx+1.22, sy+1.7), (sx-1.22, sy+1.7)]
    hi = [(sx-.12, sy-.3), (sx+.12, sy-.3), (sx+.12, sy+.3), (sx-.12, sy+.3)]
    m.prism(lo, 29.65, 30.6, glass("7e949c"), roof=hi)
    # Light well curb with a dark opening, then its neighbor.
    m.box(-8.05, .35, ROOF, 2.0, 3.3, .7, pale, top=glass("36434a"), bottom=False)
    m.box(-6.3, .6, ROOF, 1.45, 1.35, 29.65-ROOF, pale, top=grey, bottom=False)
    if m.detail:
        m.column(-5.2, -8.0, ROOF, .13, 1.1, metal("8d9391"), 8)
        m.box(-4.8, 3.6, ROOF, 1.1, .7, .5, metal("9ba19f"), bottom=False)
        for y in (-2.55, -3.45, -4.35):
            m.beam((sx+1.24, y, 29.7), (sx+.14, sy+(y-sy)*.2, 30.62), .035, metal("cfd3cf"), 4)


def build(m):
    core = [(-X, -Y+DEEP), (X-DEEP, -Y+DEEP), (X-DEEP, Y), (-X, Y)]
    m.prism(core, -.8, ROOF-.05, STUCCO, cap=False)
    # Fill the survey's narrow wedge up to the neighboring tower.
    m.prism([(-2.4, Y), (X-.35, Y), (X-.35, 12.1)], -.8, 27.0, PANEL)
    front = m.wall((-X, -Y), (X, -Y))
    minna = m.wall((X, -Y), (X, Y))
    facade(m, front, 4, 0)
    facade(m, minna, 5, 1)

    # Shopfront entablature and the two broad string courses.
    course(m, .1, 4.72, 5.3, STONE, inner=-DEEP-.1)
    course(m, .34, 5.3, 5.62, IRON, inner=-DEEP)
    course(m, .3, 9.0, 9.2, STONE, inner=-.18)
    course(m, .16, 8.78, 9.0, STONE, inner=-.18)
    course(m, .28, 23.72, 24.08, TRIM, inner=-.18)
    # Frieze, bed moulding, corona and gutter. The outer edge is lidar-measured.
    course(m, .12, 26.38, 26.62, TRIM, inner=-.18)
    course(m, .45, 26.95, 27.2, SHADE, inner=-.3, turn=2.9)
    course(m, 1.22, 27.55, 27.78, TRIM, inner=-.3, turn=2.9)
    course(m, 1.4, 27.78, TOP, TRIM, inner=-.3, turn=2.9)
    course(m, .3, 27.2, 27.55, STUCCO, inner=-.3, turn=2.9)
    for w, n in ((front, 19), (minna, 23)):
        for i in range(n):
            s = (i+.5)*w.length/n
            bar(w, s-.21, s+.21, 27.2, 27.55, .3, 1.12, TRIM, under=True, top=False)
        if m.detail:
            k = n*3
            for i in range(k):
                s = (i+.5)*w.length/k
                bar(w, s-.09, s+.09, 26.68, 26.92, 0, .26, TRIM, under=True, top=False)
    rooftop(m)
