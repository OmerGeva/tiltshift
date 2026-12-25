"""The Shard, London. Eight separate leaning glass planes around one taper."""
from art import clear_glass, curtain, glass, metal, pavers, warm, window

# South and west edges stand on the streets. Axes follow the surveyed block.
OUTLINE = [(-29, -33), (39, -33), (39, 4), (30, 4), (30, 25), (26, 31),
           (4, 34), (-20, 34), (-22, 26), (-29, 24)]
PLACE = dict(name="The Shard", at=[-0.0864549, 51.5044957], angle=-27.2,
             group="attraction", view=[0, 0, 145, 16.12, 62, -32], detail=70,
             replace=[OUTLINE],
             lot=dict(ground=[-30.5, -34.5, 40.5, 35.5], surface="plaza"))

APEX = 335      # where the leaning planes would meet, far above the real tip
DECK = 244      # public gallery level, below the open crown
SKIN = curtain("a9c6d3")
CORE = glass("50697a")
EDGE = metal("d9e4e8")
LINE = metal("b9cdd5")
STEEL = metal("8b9ba3")
AIR = clear_glass("c3dfe9")
SLAB = metal("a3afb4")
ROOM = window("a9c9d8")

# Office floors below the restaurants, then closer hotel and apartment floors.
FLOORS = [9+3.8*i for i in range(28)] + [115.4+3.3*i for i in range(39)]

# side, start, end, distance from the axis, crown height at each end
SHARDS = [("s", -28.6, -1.2, 33, 291, 302), ("s", 1.2, 27.2, 31.6, 299, 288),
          ("e", -27, -1, 30, 296, 309.6), ("e", 1.4, 25.6, 28.6, 303, 285),
          ("n", -26.4, -4.8, 31.4, 258, 274), ("n", -3, 20.6, 34, 306, 293),
          ("w", -24.6, -1.4, 27.4, 266, 283), ("w", 1, 32.4, 29, 307, 290)]


def spot(side, s, out, z):
    """A point on a leaning plane. s runs left to right seen from outside."""
    k = 1-z/APEX
    s, out = s*k, out*k
    return {"s": (s, -out), "e": (out, s), "n": (-s, out), "w": (-out, -s)}[side] + (z,)


def shard(m, side, a, b, out, za, zb):
    def p(s, z, d=0.):
        return spot(side, s, out+d/(1-z/APEX), z)

    m.quad(p(a, 0), p(b, 0), p(b, 9), p(a, 9), CORE)
    m.quad(p(a, 9), p(b, 9), p(b, DECK), p(a, DECK), SKIN)
    # The open crown is a sheet seen from both sides.
    m.quad(p(a, DECK), p(b, DECK), p(b, zb), p(a, za), AIR)
    m.quad(p(b, DECK, -.3), p(a, DECK, -.3), p(a, za, -.3), p(b, zb, -.3), AIR)
    # Bright glass returns stand free of the recessed corners.
    for s, z in ((a, za), (b, zb)):
        m.beam(p(s, 0, -.2), p(s, z, -.2), .42, EDGE, 4 if m.detail else 3)
        q = [p(s, 0), p(s, DECK), p(s, DECK, -2.2), p(s, 0, -2.2)]
        m.quad(*(q if s == a else q[::-1]), CORE)
    m.beam(p(a, za, -.15), p(b, zb, -.15), .3, EDGE, 3)

    # The same few occupied rooms stay lit at every distance.
    n = SHARDS.index((side, a, b, out, za, zb))
    for j in range(11):
        z = FLOORS[2+j*6-j//4+(n*7+j*5) % 4]+.6
        s = a+(b-a)*(((n*5+j*7) % 13) % 4+.5)/4
        if z < DECK-6 and not (side == "e" and z < 82):
            w = (b-a)*.115
            m.quad(p(s-w, z, .22), p(s+w, z, .22), p(s+w, z+2.4, .22), p(s-w, z+2.4, .22), ROOM)

    step = 4 if m.detail else 12
    for z in range(DECK+4, 304, step):
        # Trim each rail where the sloping top crosses it.
        lo, hi = 0., 1.
        if z > min(za, zb):
            t = (z-za)/(zb-za)
            lo, hi = (t, 1.) if zb > za else (0., t)
        if z < max(za, zb):
            m.wire(p(a+(b-a)*lo, z), p(a+(b-a)*hi, z), .16, EDGE)
    if not m.detail:
        return
    for f in (.25, .5, .75):
        s = a+(b-a)*f
        m.wire(p(s, 9, .12), p(s, za+(zb-za)*f, .12), .1, LINE)
    for z in FLOORS:
        m.wire(p(a, z, .1), p(b, z, .1), .13, LINE)


def ring(z, inset=0.):
    k = 1-z/APEX
    inset += 1.3
    x0, x1, y0, y1 = -27.4*k+inset, 28.6*k-inset, -31.6*k+inset, 31.4*k-inset
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def annex(m):
    """The 18 storey office wing on the east side, two leaning planes and a sloped top."""
    top = 72
    foot = [(27, -32), (39, -32), (39, 4), (27, 4)]
    head = [(20, -26.2), (31.6, -26.2), (31.6, 3.4), (20, 3.4)]
    m.prism(foot, 0, top, CORE, cap=SLAB, roof=head)
    # Clad planes hang clear of the dark body and overrun the roof.
    for y0, y1, u0, u1, h0, h1 in ((-31.7, -14.8, -26, -11.8, 74, 79),
                                   (-13.4, 3.7, -10.6, 3.2, 78, 73)):
        def p(t, z, d=.4):
            f = z/top
            return (39-7.4*f+d, (y0+(y1-y0)*t)*(1-f)+(u0+(u1-u0)*t)*f, z)
        m.quad(p(0, 7), p(1, 7), p(1, h1), p(0, h0), SKIN)
        m.quad(p(1, top, .1), p(0, top, .1), p(0, h0, .1), p(1, h1, .1), EDGE)
        for t, h in ((0, h0), (1, h1)):
            m.beam(p(t, 0, .2), p(t, h, .2), .34, EDGE, 4 if m.detail else 3)
        for j, z in enumerate((21, 40, 59)):
            t = (1/6, 5/6, .5)[(j+(y0 > -20)) % 3]
            m.quad(p(t-.13, z, .6), p(t+.13, z, .6), p(t+.13, z+2.5, .6), p(t-.13, z+2.5, .6), ROOM)
        if m.detail:
            for j in range(17):
                z = 9+3.8*j
                m.wire(p(0, z, .5), p(1, z, .5), .13, LINE)
            for t in (1/3, 2/3):
                m.wire(p(t, 7, .5), p(t, h0+(h1-h0)*t, .5), .1, LINE)
    for y, u, turn in ((-32, -26.2, -1), (4, 3.4, 1)):
        q = [(29.5, y+turn*.3, 7), (38.7, y+turn*.3, 7),
             (31.3, u+turn*.3, top+1.5), (22, u+turn*.3, top+1.5)]
        m.quad(*(q if turn < 0 else q[::-1]), SKIN)
    m.box(26, -11.5, top, 5, 13, 2.6, STEEL, bottom=False)


def entrance(m, side, s, out, width):
    """Blank glass canopy over a lit lobby bay. No sign lettering."""
    def slab(a, b, c, d, z, h, paint):
        pts = [spot(side, *q, 0)[:2] for q in ((a, d), (b, d), (b, c), (a, c))]
        m.prism(pts, z, z+h, paint, bottom=True)
    slab(s-width/2, s+width/2, out-1, out+1.6, 5.2, .35, EDGE)
    slab(s-width*.4, s+width*.4, out-.8, out+.12, .3, 4.2, warm("e8bd83"))


def build(m):
    m.box(5, .5, 0, 71, 70, .08, pavers("bdb9b1"), bottom=False)
    # Continuous recessed body. Its dark strips are the fractures.
    m.prism(ring(0), 0, DECK, CORE, cap=SLAB, roof=ring(DECK))
    for item in SHARDS:
        shard(m, *item)
    annex(m)
    # Winter garden floors cross the corner fractures, a few of them occupied.
    if m.detail:
        for j in range(3, 60, 3):
            z = 9+j*3.9
            m.edge(ring(z, -.12), z, .14, STEEL, 3)
    # Steel mast and the open radiator floors inside the crown.
    top = 292
    m.box(0, 0, DECK, 3.6, 4.6, top-DECK, STEEL, bottom=False)
    for z in range(DECK+10, top, 10):
        m.prism(ring(z, 1.1), z, z+.45, SLAB, bottom=True)
    if m.detail:
        for z in range(DECK, top-10, 10):
            for i in range(4):
                m.wire((*ring(z, 1.2)[i], z), (*ring(z+10, 1.2)[(i+1) % 4], z+10), .16, STEEL)
    entrance(m, "w", 17, 29, 13)
    entrance(m, "s", -14, 33, 11)
    entrance(m, "n", 8, 34, 11)
    m.light(0, 0, 293, 3, "ff6850", True)
