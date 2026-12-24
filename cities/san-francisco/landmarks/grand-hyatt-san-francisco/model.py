"""Grand Hyatt San Francisco, 345 Stockton Street. Metres, see source.json.

Local +X runs north along Stockton Street and +Y runs west along Sutter.
Heights come from the 2023 USGS laser survey, above ground at the origin.
"""
from art import (glass, leaf, metal, pavers,
                 rectangle, standing_seam, warm, window)

X, Y = 20.6, 14.3          # outer faces
BX, BY = 15.2, 7.3         # half widths of the recessed window fields
RX, RY = 17.1, 10.4        # inner edge of the sloping crown
PITCH, FIRST, ROWS = 3.12, 12.1, 32
ROOMS = FIRST + (ROWS-1)*PITCH      # floor of the top room storey, 108.8
LOUVRE, LEDGE, EAVE, SLOPE, RIM = 113.1, 120.1, 122.7, 127.9, 129.6
FLOOR = 128.5
DEEP = 1.25                # balcony recess
YARD = [(-38.6, -24.6), (-20.65, -24.6), (-20.65, 15.4), (-38.6, 15.4)]

PLACE = dict(name="Grand Hyatt San Francisco", at=[-122.40722789, 37.78912756],
             angle=99.271, group="building", order=83,
             view=[-4, 0, 57, 17.5, 56, -58], detail=54,
             # The second mask is a 99 m sliver drawn on open ground. The cut
             # reopens the plaza below an outdated block to the south.
             replace=[[(-X, 14.15), (-X, -Y), (X, -Y), (X, Y)],
                      [-22.5, -.4, 2.6, 8]],
             buildingCut=[YARD])

concrete = "e2d9c9"
shade = "c6bcab"
joint = "c4b9a8"
pane = glass("4b5d64")
rail = glass("8ba6b1")
bronze = metal("4a4744")
dark = metal("30373a")
roof = "b9b4a9"
pale = "dfdbd1"

# Plan at the parapet. One loop joins four hollow corner piers to the crown.
CROWN = [(X, BY), (X, Y), (BX, Y), (12.4, RY), (-12.4, RY), (-BX, Y),
         (-X, Y), (-X, BY), (-RX, BY), (-RX, -BY), (-X, -BY), (-X, -Y),
         (-BX, -Y), (-12.4, -RY), (12.4, -RY), (BX, -Y), (X, -Y), (X, -BY),
         (RX, -BY), (RX, BY)]


def inset(ring, d):
    """Mitred offset toward the inside of a counterclockwise ring."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % n]
        ux, uy, vx, vy = x-ax, y-ay, bx-x, by-y
        p, q = (ux*ux+uy*uy)**.5, (vx*vx+vy*vy)**.5
        ux, uy, vx, vy = ux/p, uy/p, vx/q, vy/q
        k = d/(1+ux*vx+uy*vy)
        out.append((x-(uy+vy)*k, y+(ux+vx)*k))
    return out


def lamp(row, bay, side):
    """The same few occupied rooms at either level of detail."""
    key = (row*67 + bay*41 + side*89 + row*bay*23 + row*row*7) % 101
    return warm("8a8374") if key < 11 else window("7f8d92") if key < 16 else None


def face(m, side, a, b, bays):
    w = m.wall(a, b)
    L, step, mid = w.length, w.length/bays, w.length/2

    def shelf(z0, z1, out=-.06, back=-DEEP, under=True):
        """Front, top and underside of a floor edge."""
        w.panel(mid, z0, L, z1-z0, concrete, out)
        m.quad(w.pt(0, z1, out), w.pt(L, z1, out), w.pt(L, z1, back), w.pt(0, z1, back), concrete)
        if under:
            m.quad(w.pt(0, z0, back), w.pt(L, z0, back), w.pt(L, z0, out), w.pt(0, z0, out), shade)

    def fin(s, width, z0, z1, out, back):
        p, q = s-width/2, s+width/2
        w.panel(s, z0, width, z1-z0, concrete, out)
        for t, r in ((p, (back, out)), (q, (out, back))):
            m.quad(w.pt(t, z0, r[0]), w.pt(t, z0, r[1]), w.pt(t, z1, r[1]), w.pt(t, z1, r[0]), concrete)

    # Rooms sit behind a deep precast grid with a glass guard in each bay.
    w.panel(mid, FIRST, L, LOUVRE-FIRST, pane, -DEEP)
    for i in range(1, bays):
        fin(i*step, .42, FIRST, LEDGE-1.4, 0, -DEEP)
    for r in range(1, ROWS):
        z = FIRST+r*PITCH
        shelf(z-.6, z, under=m.detail)
    for r in range(ROWS):
        z = FIRST+r*PITCH
        for i in range(bays):
            paint = lamp(r, i, side)
            if paint:
                w.panel((i+.5)*step, z+.05, step-.75, PITCH-.8, paint, -DEEP+.06)
            elif m.detail and (r*31+i*17+side*13+r*i*5) % 9 < 2:
                s = -1 if (r+i) % 2 else 1
                w.panel((i+.5+s*.22)*step, z+.05, step*.36, PITCH-.8, "a9b0ae", -DEEP+.05)
        if m.detail:
            w.panel(mid, z+.12, L, .82, rail, -.17)
            w.panel(mid, z+.94, L, .13, bronze, -.13)
    if m.detail:
        for i in range(bays):
            w.panel((i+.5)*step, FIRST, .12, LOUVRE-FIRST, bronze, -DEEP+.1)

    # Tall plant openings, a recessed clerestory and the sloping metal crown.
    shelf(LOUVRE-1.6, LOUVRE)
    w.panel(mid, LOUVRE, L, LEDGE-1.4-LOUVRE, dark, -DEEP)
    if m.detail:
        for j in range(1, 8):
            w.panel(mid, LOUVRE+j*.68, L, .16, metal("50585a"), -DEEP+.12)
    shelf(LEDGE-1.4, LEDGE, 0)
    long = bays == 8
    slant = (BX-12.4)/(Y-RY) if long else 0
    e, f = slant*1., slant*.55
    m.quad(w.pt(e, LEDGE, -1), w.pt(L-e, LEDGE, -1), w.pt(L-e, EAVE, -1), w.pt(e, EAVE, -1), dark)
    if m.detail:
        for i in range(1, bays*3):
            s = i*step/3
            if e < s < L-e:
                w.panel(s, LEDGE, .14, EAVE-LEDGE-.3, metal("8b8a83"), -.93)
    m.quad(w.pt(f, EAVE-.32, -.55), w.pt(L-f, EAVE-.32, -.55),
           w.pt(L-f, EAVE, -.55), w.pt(f, EAVE, -.55), bronze)
    m.quad(w.pt(e, EAVE-.32, -1), w.pt(L-e, EAVE-.32, -1),
           w.pt(L-f, EAVE-.32, -.55), w.pt(f, EAVE-.32, -.55), bronze)
    t = (Y-RY) if long else X-RX
    g = slant*t
    m.quad(w.pt(f, EAVE, -.55), w.pt(L-f, EAVE, -.55),
           w.pt(L-g, SLOPE, -t), w.pt(g, SLOPE, -t), standing_seam("858b89"))

    # Two-storey street base. Broad bays alternate with splayed columns.
    w.panel(mid, 9.9, L, FIRST-9.9, concrete, -.06)
    m.quad(w.pt(0, FIRST, -.06), w.pt(L, FIRST, -.06), w.pt(L, FIRST, -DEEP), w.pt(0, FIRST, -DEEP), concrete)
    m.quad(w.pt(0, 8.6, -2.3), w.pt(L, 8.6, -2.3), w.pt(L, 9.9, -.06), w.pt(0, 9.9, -.06), shade)
    w.panel(mid, -5, L, 13.6, glass("42535a"), -2.3)
    columns = [i for i in range(1, bays) if i % 2]
    for i in columns:
        fin(i*step, .95, -5, 9.9, 0, -2.3)
    if side in (0, 1):      # raised display windows toward Sutter and the alley
        w.panel(mid, -5, L, 8.9, concrete, -.5)
        m.quad(w.pt(0, 3.9, -.5), w.pt(L, 3.9, -.5), w.pt(L, 3.9, -2.3), w.pt(0, 3.9, -2.3), concrete)
    else:
        for i, j in zip(columns, columns[1:]):
            w.panel((i+j)*step/2, .3, step*1.7, 3.1, warm("8d8068"), -2.22)
    if m.detail:
        w.panel(mid, 4.0 if side < 2 else 3.6, L, .24, bronze, -2.18)
        for i in range(bays):
            w.panel((i+.5)*step, -1, .14, 9.6, bronze, -2.16)


def piers(m):
    for sx in (-1, 1):
        for sy in (-1, 1):
            ring = [(sx*(X-2.3), sy*BY), (sx*X, sy*BY), (sx*X, sy*Y),
                    (sx*BX, sy*Y), (sx*BX, sy*(Y-2.3))]
            if sx*sy < 0:
                ring.reverse()
            for a, b in zip(ring, ring[1:]):
                m.quad((*a, -5), (*b, -5), (*b, LEDGE), (*a, LEDGE), concrete)
            if m.detail:
                # Fine shadow joints follow the storeys across the solid piers.
                for a, b in zip(ring[1:], ring[2:-1]):
                    w = m.wall(a, b)
                    for r in range(0, ROWS+4):
                        z = FIRST+r*PITCH
                        if z < RIM-1:
                            w.panel(w.length/2, z-.05, w.length, .1, joint, .03)


def top(m):
    inner = inset(CROWN, .9)
    m.sides(CROWN, LEDGE, CROWN, RIM, concrete)
    m.cap(CROWN, RIM, "dcd3c3", [inner])
    m.sides(inner[::-1], FLOOR, inner[::-1], RIM, shade)
    m.cap(inner, FLOOR, roof)
    # Lift penthouse, with the lower cooling deck on its south side.
    m.prism(rectangle(-.7, -.35, 12.6, 13.3), FLOOR, 132.9, pale, cap="e8e5dd")
    m.prism([(-14.9, -6.9), (-7, -6.9), (-7, 6.9), (-14.9, 6.9)], FLOOR, 130, pale, cap="dcd8ce")
    if not m.detail:
        return
    m.edge(inset(rectangle(-.7, -.35, 12.6, 13.3), .15), 132.95, .13, "c9c5bb", 4)
    for y in (-2.5, 2.5):
        for x in (-12.6, -10.1):
            m.column(x, y, 130, 1.02, .42, metal("878e8f"), 12, cap=dark)
    m.box(-11.3, 0, 130, 4.8, .35, .5, metal("70797b"), bottom=False)
    # Plant north of the penthouse, positioned from the laser returns.
    m.box(7.4, -2.8, FLOOR, 2.6, 3, 4.6, metal("a7aba8"), bottom=False)
    m.box(7.5, 1.9, FLOOR, 2.8, 3.6, 2.6, metal("959c9b"), bottom=False)
    m.box(13.9, 8.4, FLOOR, 2.7, 1.5, 2.6, metal("a7aba8"), bottom=False)
    m.box(4.7, -7.9, FLOOR, 2, 1.1, 2.4, metal("959c9b"), bottom=False)


def plaza(m):
    """Raised hotel court between the tower and the shop to its south."""
    stone = pavers("d3cec4")
    m.prism([(-38.6, -12.9), (-20.6, -12.9), (-20.6, 15.4), (-38.6, 15.4)], -4, .2, shade, cap=stone)
    for i in range(5):
        y = -12.9-.5*i
        m.prism([(-34.5, y-.5), (-22.5, y-.5), (-22.5, y), (-34.5, y)],
                -4, .2-.36*(i+1), "c5c0b6")
    for x, d in ((-36.55, 4.1), (-21.55, 1.9)):
        m.box(x, -14.15, -4, d, 2.5, 4.7, concrete, top=leaf("71875a"), bottom=False)
    # Party walls close the cut through the generalized block to the south.
    for a, b in (((-38.6, -24), (-38.6, 15.4)), ((-38.6, 15.4), (-20.65, 15.4))):
        w = m.wall(a, b)
        w.panel(w.length/2, -5, w.length, 18.1, "dcd8d3")
        if m.detail:
            n = round(w.length/3.2)
            for r in range(3):
                w.row(n, 1.6+r*3.8, 2.1, 1.7, glass("69777d"), out=.1)
    for x, y, d, h in ((-22.4, 3.5, 1.7, 17), (-37.3, -1.5, 1.7, 15)):
        m.box(x, y, .2, d, h, .8, concrete, top=leaf("71875a"), bottom=False)
    if m.detail:
        for x in (-33.4, -29.8, -26.2):
            for y in (-6, -2.2, 1.6, 5.4):
                m.tree(x, y, .2, 4.3)


def build(m):
    piers(m)
    for side, a, b, bays in ((0, (X, -BY), (X, BY), 4), (1, (BX, Y), (-BX, Y), 8),
                             (2, (-X, BY), (-X, -BY), 4), (3, (-BX, -Y), (BX, -Y), 8)):
        face(m, side, a, b, bays)
    top(m)
    plaza(m)
