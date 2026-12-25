"""42 Walker Street, a cream cast-iron loft front with a set-back sixth floor."""
from art import brick, glass, masonry, metal, pavers, warm, window

PLACE = dict(name="42 Walker Street", at=[-74.0036722, 40.7193882], angle=-31,
             group="building", view=[0, -12, 11.5, 19.85, 43, 66],
             anchor=[0, -4, 28.5], detail=70, replace=[[0, 0, 4, 18]])

# Street front faces local -Y, party walls are at X +/-3.78.
IRON = masonry("ece5d4")
SHADE = masonry("d8cfbc")
TRIM = "f3eddf"
STAIR = metal("ddd6c7")
SASH = "4a4c4b"
BRICK = brick("8d5e4c")
STUCCO = "e6dfce"
MEMBRANE = "b9b8b3"
STEEL = metal("a9adad")
SHUTTER = metal("4d4a47")
PANES = ("3f5563", "4a606c", "384c59")

W = 3.76
FRONT, GLASS_Y = -14.6, -14.22
REAR, YARD = 10.35, 14.6
ROOF, CORNICE = 20.4, 21.25
FLOORS = (5.0, 8.95, 12.8, 16.45)      # tops of the intermediate cornices
HEADS = (8.35, 12.2, 15.9, 19.35)
BAYS = (-2.28, 0, 2.28)
OPEN = 1.84
LIT = {(0, 2): "warm", (1, 0): "window", (2, 1): "warm", (3, 2): "window"}


def rounded(m, x, top, y):
    """Curved upper corners of a flat-headed cast-iron opening."""
    r = .3
    arc = [(0, 0), (.27, .04), (.5, .13), (.71, .29), (.87, .5), (.96, .73), (1, 1)]
    for sign in (-1, 1):
        corner = (x+sign*OPEN/2, y, top)
        # Quarter curve from the head to the jamb.
        pts = [(x+sign*(OPEN/2-r+r*a), y, top-r*b) for a, b in arc]
        for p, q in zip(pts, pts[1:]):
            m.tri(*((corner, p, q) if sign > 0 else (corner, q, p)), IRON)


def upper_front(m, wall):
    for f, (base, head) in enumerate(zip(FLOORS, HEADS)):
        nxt = FLOORS[f+1] if f < 3 else 19.72
        # Entablature above the bays, then the shelf at the floor line.
        m.box(0, FRONT+.2, head, 2*W, .4, nxt-head, IRON)
        m.box(0, FRONT+.04, base-.22, 2*W+.02, .62, .22, TRIM)
        for x in (-W+.22, W-.22):
            m.box(x, FRONT+.17, base, .44, .46, head-base, IRON, top=False, bottom=False)
        for i, x in enumerate(BAYS):
            tone = PANES[(f*2+i*5) % 3]
            kind = LIT.get((f, i))
            paint = warm("a99b80") if kind == "warm" else window("8a9490") if kind else glass(tone)
            sill = base+.34
            wall.panel(x+W, base, OPEN+.06, head-base, SASH, .02)
            wall.panel(x+W, sill, OPEN-.16, head-sill-.1, paint, .05)
            m.box(x, FRONT+.22, base, OPEN+.02, .3, .32, SHADE, bottom=False)
            mid = sill+(head-sill)*.5
            if m.detail:
                wall.box(x+W, mid-.05, OPEN-.1, .08, .1, SASH, .09)
                wall.panel(x+W, sill, .055, head-sill-.1, SASH, .085)
                rounded(m, x, head, FRONT+.03)
        for x in (-1.14, 1.14):
            if m.detail:
                m.box(x, FRONT+.18, base, .42, .42, .34, IRON, bottom=False)
                m.column(x, FRONT+.18, base+.34, .165, head-base-.68, IRON, 10, .145, cap=False)
                m.column(x, FRONT+.18, head-.34, .15, .2, TRIM, 10, .23)
                m.box(x, FRONT+.18, head-.14, .46, .42, .14, TRIM, bottom=False, top=False)
            else:
                m.box(x, FRONT+.18, base, .33, .32, head-base, IRON, top=False, bottom=False)
        if m.detail:
            for x in (-W+.22, W-.22):
                m.box(x, FRONT-.05, head-.42, .47, .1, .12, TRIM)
                m.box(x, FRONT-.04, base, .47, .08, .3, TRIM)


def cornice(m):
    m.box(0, FRONT+.18, 19.72, 2*W, .44, .78, IRON, bottom=False, top=False)
    m.box(0, FRONT-.09, 20.5, 2*W+.02, .94, .2, IRON)
    m.box(0, FRONT-.17, 20.7, 2*W+.02, 1.12, .28, TRIM)
    m.box(0, FRONT-.1, 20.98, 2*W, .96, .2, TRIM, bottom=False)
    for x in (-W+.21, W-.21):       # end brackets rise just above the gutter
        m.box(x, FRONT-.26, 19.65, .4, .52, 1.4, IRON)
        m.box(x, FRONT-.36, 20.86, .44, .76, CORNICE-20.86, TRIM)
    n = 15 if m.detail else 7
    for i in range(n):
        x = -3.12+6.24*i/(n-1)
        m.box(x, FRONT-.2, 19.92, .17 if m.detail else .26, .4, .58, SHADE, top=False)
    if m.detail:
        m.box(0, FRONT-.03, 19.72, 2*W-.8, .08, .1, TRIM)


def storefront(m, wall):
    m.box(0, FRONT+.18, 4.05, 2*W, .44, .73, IRON, top=False)
    for x in (-W+.24, W-.24):
        m.box(x, FRONT+.17, 0, .48, .5, 4.05, IRON, top=False, bottom=False)
        m.box(x, FRONT+.14, 0, .52, .62, .95, IRON, bottom=False)
    for x in (-1.14, 1.14):
        m.box(x, FRONT+.14, 0, .5, .56, .95, IRON, bottom=False)
        if m.detail:
            m.column(x, FRONT+.14, .95, .21, .12, TRIM, 12, .19)
            m.column(x, FRONT+.14, 1.07, .185, 2.6, IRON, 12, .16, cap=False)
            m.column(x, FRONT+.14, 3.67, .17, .22, TRIM, 12, .26)
            m.box(x, FRONT+.14, 3.89, .54, .5, .16, TRIM, bottom=False, top=False)
        else:
            m.box(x, FRONT+.14, .95, .35, .34, 3.1, IRON, top=False, bottom=False)
    # West show window, central double doors and the panelled east entry.
    wall.panel(W-2.28, .15, OPEN, 3.9, SHADE, .02)
    wall.panel(W-2.28, 1.12, OPEN-.2, 2.72, warm("b79c78"), .06)
    wall.panel(W, .32, OPEN, 3.73, IRON, .03)
    wall.panel(W, 3.12, OPEN-.24, .72, glass(PANES[0]), .07)
    wall.panel(W+2.28, .15, OPEN, 3.9, IRON, .03)
    wall.panel(W+2.28, 3.12, OPEN-.24, .72, glass(PANES[2]), .07)
    m.box(0, FRONT-.12, 0, 1.76, .8, .17, STEEL, bottom=False)
    m.box(0, FRONT+.12, .17, 1.76, .5, .17, STEEL, bottom=False)
    if m.detail:
        wall.panel(W-2.28, 1.12, .06, 2.72, SHADE, .1)
        for j in range(8):          # diamond grille at the bulkhead
            x = -2.28-.76+j*.217
            for a, b in ((.32, .95), (.95, .32)):
                m.beam((x-.1, GLASS_Y-.08, a), (x+.1, GLASS_Y-.08, b), .018, SASH, 3)
        for x in (-.42, .42):
            for z, h in ((.5, .75), (1.45, 1.42)):
                wall.panel(W+x, z, .62, h, SHADE, .07)
        wall.panel(W, .34, .04, 2.7, SASH, .075)
        for x in (1.9, 2.72):
            wall.panel(W+x, .4, .62, 2.45, SHADE, .07)
        # Iron and glass vault lights set into the walk.
        m.box(0, FRONT-1.05, 0, 6.9, 1.02, .05, metal("77787a"), bottom=False)
        for i in range(6):
            m.box(-2.9+i*1.16, FRONT-1.05, .05, 1.0, .8, .015, "9b9d9b", bottom=False)


def fire_escape(m):
    """West two bays, with the flights descending east between balconies."""
    west, east, out = -3.45, .98, FRONT-1.12
    y = (FRONT-.27+out)/2
    for f, base in enumerate(FLOORS):
        z = base+.05
        if m.detail:
            for yy in (FRONT-.3, y, out):
                m.box((west+east)/2, yy, z, east-west, .05, .08, STAIR)
            for i in range(15):
                m.box(west+(east-west)*i/14, y, z+.02, .05, .85, .05, STAIR, bottom=False)
            for h in (.5, .95):
                m.rail([(west, FRONT-.28, z+h), (west, out, z+h), (east, out, z+h),
                        (east, FRONT-.28, z+h)], .022, STAIR, 3)
            for i in range(6):
                x = west+(east-west)*i/5
                m.beam((x, out, z), (x, out, z+.95), .022, STAIR, 3)
                if i < 5:
                    x2 = west+(east-west)*(i+1)/5
                    m.beam((x, out, z+.08), (x2, out, z+.92), .014, STAIR, 3)
                    m.beam((x2, out, z+.08), (x, out, z+.92), .014, STAIR, 3)
            for x in (west+.1, east-.1):
                m.beam((x, out+.05, z), (x, FRONT-.02, z-.75), .035, STAIR, 4)
        else:
            m.box((west+east)/2, y, z, east-west, .82, .08, STAIR)
            m.box((west+east)/2, out, z+.88, east-west, .05, .07, STAIR)
        if f == 3:
            continue
        top = FLOORS[f+1]+.08
        a, b = (-2.35, top), (-.35, z+.08)
        for yy in ((out+.12, out+.62) if m.detail else (out+.35,)):
            m.beam((a[0], yy, a[1]), (b[0], yy, b[1]), .045 if m.detail else .09, STAIR, 4)
        if m.detail:
            for j in range(1, 13):
                t = j/13
                m.box(a[0]+2*t, out+.37, a[1]+(b[1]-a[1])*t, .2, .48, .025, STAIR)
            m.beam((a[0], out+.1, a[1]+.85), (b[0], out+.1, b[1]+.85), .018, STAIR, 3)
    # Counterbalanced lower flight, stowed almost level above the shop.
    for yy in (out-.02, out+.5):
        m.beam((-2.7, yy, 4.75), (2.55, yy, 4.1), .05, STAIR, 4)
        if m.detail:
            m.beam((-2.2, yy, 5.4), (2.5, yy, 4.8), .02, STAIR, 3)
    if m.detail:
        for i in range(15):
            m.box(-2.5+i*.35, out+.24, 4.73-i*.0433, .2, .5, .025, STAIR)
        for yy in (out-.02, out+.5):
            m.beam((1.14, yy, 4.28), (1.14, FRONT-.05, 8.9), .016, STAIR, 3)


def rear(m):
    wall = m.wall((W, REAR), (-W, REAR))
    for f, base in enumerate((6.55, 10.0, 13.6, 17.0)):
        for i in range(3):
            s = 1.25+i*2.51
            lit = (f, i) in ((0, 1), (2, 2))
            wall.panel(s, base, 1.18, 2.05, SASH, .03)
            wall.panel(s, base+.08, 1.02, 1.89, warm("a2947c") if lit else glass(PANES[(f+i) % 3]), .06)
            if m.detail:
                wall.box(s, base+2.05, 1.36, .12, .2, "8b7a69", .03)
                wall.box(s, base-.14, 1.36, .18, .14, "8b7a69", .05)
                wall.panel(s, base+.98, 1.02, .08, SASH, .09)
                wall.panel(s, base+.08, .05, 1.89, SASH, .085)
                for d in (-.9, .9):
                    wall.panel(s+d, base-.05, .52, 2.15, SHUTTER, .08)
    # Low extension reaches the back of the surveyed plan.
    m.prism([(-W, REAR), (W, REAR), (W, YARD), (-W, YARD)], 0, 5.75, BRICK, cap=MEMBRANE)
    low = m.wall((W, YARD), (-W, YARD))
    low.box(W, 5.75, 2*W, .2, .28, "9a8d7d", -.11)
    for i in range(3):
        low.panel(1.25+i*2.51, 1.0, 1.4, 3.5, SASH, .03)
        low.panel(1.25+i*2.51, 1.1, 1.24, 3.3, glass(PANES[i]), .06)


def rooftop(m):
    # Low parapets around the terraces.
    for x in (-W+.12, W-.12):
        m.box(x, -12.85, ROOF, .24, 2.7, .85, IRON, bottom=False)
        m.box(x, 8.97, ROOF, .24, 2.75, .85, BRICK, bottom=False, top=SHADE)
    m.box(0, REAR-.12, ROOF, 2*W-.48, .24, .85, BRICK, bottom=False, top=SHADE)
    m.box(0, FRONT+.44, ROOF, 2*W-.48, .1, CORNICE-ROOF-.08, IRON, bottom=False)
    deck = pavers("aaa397")
    m.box(0, -12.85, ROOF, 2*W-.5, 2.55, .04, deck, bottom=False)
    m.box(0, 8.85, ROOF, 2*W-.5, 2.5, .04, deck, bottom=False)

    # Set-back sixth floor in pale stucco.
    f, b, t, w = -11.55, 7.6, 23.95, 3.68
    ring = [(-w, f), (w, f), (w, b), (-w, b)]
    m.prism(ring, ROOF, t, STUCCO, cap=MEMBRANE)
    for k, wall in enumerate((m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3]))):
        wall.panel(w, ROOF+.1, 5.7, 2.55, SASH, .03)
        for i in range(4):
            on = i == (1 if k == 0 else 2)
            wall.panel(w-2.1+i*1.4, ROOF+.18, 1.3, 2.39,
                       window("9b9a8d") if on else glass(PANES[(i+k) % 3]), .06)
        wall.box(w, t-.02, 2*w+.04, .16, .1, TRIM, .02)
    for x in (-w+.1, w-.1):
        m.box(x, -1.52, t, .2, 18.0, .9, STUCCO, bottom=False, top=TRIM)
    m.box(0, b-.1, t, 2*w-.4, .2, .9, STUCCO, bottom=False, top=TRIM)
    # Clear railing is behind the front edge, therefore a slim top rail reads best.
    m.box(0, f+.92, t+.9, 2*w-.4, .05, .05, STEEL)
    if m.detail:
        for i in range(6):
            m.box(-3.4+i*1.36, f+.92, t, .04, .04, .9, STEEL, bottom=False)

    # Vented skylight in the west half.
    m.box(-2.15, -5.35, t, 2.5, 2.3, .28, STEEL, bottom=False)
    for x in ((-2.71, -1.59) if m.detail else (-2.15,)):
        for y in ((-5.88, -4.82) if m.detail else (-5.35,)):
            m.box(x, y, t+.28, 1.02 if m.detail else 2.2, .95 if m.detail else 2.0,
                  .06, glass("6f8894"), bottom=False)

    # Lift and stair bulkheads by the east party wall.
    m.box(2.37, -5.6, t, 2.18, 2.8, 26.0-t, STUCCO, bottom=False, top=MEMBRANE)
    m.box(2.2, -1.85, t, 2.52, 4.7, 26.35-t, STUCCO, bottom=False, top=MEMBRANE)
    m.box(2.2, -.75, 26.35, 1.4, 1.1, .3, glass("728791"), bottom=False)
    for y in (-6.88, -4.32):
        m.box(2.37, y, 26.95, 2.1, .05, .05, STEEL)
    for x in (1.33, 3.41):
        m.box(x, -5.6, 26.95, .05, 2.6, .05, STEEL)
        if m.detail:
            for y in (-6.88, -5.6, -4.32):
                m.box(x, y, 26.0, .05, .05, .95, STEEL, bottom=False)
    for x, y, h in ((1.95, -6.3, 1.45), (2.9, -6.3, 1.2), (2.4, -5.0, 1.2)):
        m.box(x, y, 26.0, .8, .48, h, STEEL, bottom=False)
        if m.detail:
            m.box(x, y-.245, 26.2, .6, .02, h-.35, SASH)
    if m.detail:
        door = m.wall((.94, .5), (.94, -4.2))
        door.panel(.85, t+.05, .92, 2.05, SHUTTER, .03)
        for y in (3.0, 4.3):
            m.box(2.7, y, t, .95, .8, .95, STEEL, bottom=False)
            m.column(2.7, y, t+.95, .33, .05, SASH, 10)


def build(m):
    m.prism([(-W, GLASS_Y), (W, GLASS_Y), (W, REAR), (-W, REAR)], 0, ROOF, BRICK, cap=MEMBRANE)
    wall = m.wall((-W, GLASS_Y), (W, GLASS_Y))
    wall.panel(W, 0, 2*W, 19.8, SHADE, .008)   # iron returns behind the bays
    storefront(m, wall)
    upper_front(m, wall)
    cornice(m)
    fire_escape(m)
    rear(m)
    rooftop(m)
