"""600 Fifth, the former transit headquarters rebuilt as stacked glass bands.

Two storeys make one facade band. Terraces are carved out of alternating
corners, a limestone portal frames the 5th Street lobby and a lower glass
pavilion holds the corner at G Street. z = 0 is the middle of the block;
G Street lies below it, F Street above.
"""
from art import ashlar, clear_glass, glass, metal, warm, washed, window
from details import shrub

PLACE = dict(
    name="600 Fifth",
    at=[-77.01947494, 38.89785432],
    angle=0,
    group="building",
    order=70,
    detail=62,
    replace=[[.2, -1.1, 4, 4], [28.4, 12.45, 3, 8]],
    clear=[[27.4, 28.2, 10.2, 19.6], [29.1, -10.4, 12.8, 57.4]],
    view=[4, 0, 17, 18.35, 57, 226],
)

WHITE = "e9e4d9"            # painted aluminium
STONE = ashlar("dfd4bf")
SHADE = "c9c2b4"
PANE = glass("5d8496")
CLEAR = glass("6f9cac")     # smooth corners without pilasters
DEEP = glass("425c69")      # glass at the back of a terrace
MULLION = metal("a9b1b0")
ROOMS = [warm("6d8a92"), warm("7d9290"), window("8b9a90")]
DECK = "c4c3bb"
ROOF = "d9d9d3"

L3, L5, L7, L9, L11, L12 = 6.9, 13.6, 20.3, 27.7, 35.75, 40.05
W, E, S, N = -22.5, 22.5, -41, 38.65
SOUTH, TOP_E, BACK = -35, 18, 17.5          # setbacks and terrace depth
PORTAL = (-30, 9.5)
WING = 19


def occupied(face, floor, bay):
    """Small offices and pairs of rooms, the same at every distance."""
    n = (face*7919 + floor*104729 + (bay//2)*1299709) * 2654435761 % 2**32
    k = (face*31 + floor*17 + bay*13) * 2246822519 % 2**32
    return (n >> 16) % 100 < 27 and (k >> 16) % 100 < 72


def post(w, s, z, top, width, out, tint):
    """The three visible sides of a pilaster or fin."""
    m, a, b = w.model, s-width/2, s+width/2
    if m.detail:
        m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top), tint)
        m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, top), w.pt(b, top, out), tint)
    w.panel(s, z, width, top-z, tint, out)


def skin(m, a, b, z, top, style, face):
    """One two-storey band. 'pilaster', 'fin', 'plain' or 'deep'."""
    w = m.wall(a, b)
    pane = dict(plain=CLEAR, deep=DEEP).get(style, PANE)
    w.panel(w.length/2, z, w.length, top-z, pane, 0)
    n = max(1, round(w.length/3.28))
    step = w.length/n
    floors = 2 if top-z > 5 else 1
    rise = (top-z)/floors
    for f in range(floors):
        for i in range(n):
            if occupied(face, f+round(z), i):
                tint = ROOMS[(i*5+f*3+face) % 3]
                w.panel((i+.5)*step, z+f*rise+.62, step*.72, rise-1.25, tint, .03)
        if f:
            w.panel(w.length/2, z+f*rise-.3, w.length, .6,
                    MULLION if style in ("plain", "deep") else SHADE, .05)
    if style == "pilaster":
        for i in range(n+1):
            s = min(max(i*step, .33), w.length-.33)
            post(w, s, z, top, .66, .3, WHITE)
    elif style == "fin":
        for i in range(n+1):
            s = min(max(i*step, .4), w.length-.4)
            if m.detail:
                for d in (-.3, .3):
                    post(w, s+d, z, top, .17, .36, WHITE)
            else:
                w.panel(s, z, .5, top-z, WHITE, .1)
    if m.detail:
        for i in range(n):
            w.panel((i+.36)*step, z, .09, top-z, MULLION, .07)
        if style != "deep":
            for f in range(floors):
                w.panel(w.length/2, z+(f+1)*rise-1.08, w.length, .08, MULLION, .065)


def band(m, z, top, path):
    """path: (x, y, treatment of the wall leading to the next point)."""
    for i, (x, y, style) in enumerate(path):
        if style:
            skin(m, (x, y), path[(i+1) % len(path)][:2], z, top, style, i+1)


def slab(m, ring, z, thick, tint=WHITE, cap=DECK, soffit=False):
    m.prism(ring, z-thick, z, tint, cap)
    if soffit:
        m.cap(ring[::-1], z-thick, washed("c9beab"))


def guard(m, a, b, z):
    """Frameless balustrade along an open terrace edge."""
    if m.detail:
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, 1.05, clear_glass("a9ccd2"), 0)
        w.box(w.length/2, z+1.03, w.length, .09, .07, MULLION)


def rim(ring_w, ring_e, ring_s, ring_n):
    return [(ring_w, ring_s), (ring_e, ring_s), (ring_e, ring_n), (ring_w, ring_n)]


def street(m):
    """Glazed shops and lobbies behind round columns, service bays on G."""
    inner = rim(W+2, E-1.8, S+2, N-.5)
    m.prism(inner, -3.6, L3-.5, glass("587480"), cap=False)
    west, south = m.wall((W+2, N-.5), (W+2, S+2)), m.wall((W+2, S+2), (E-1.8, S+2))
    for w, face in ((west, 21), (south, 22)):
        n = round(w.length/4.1)
        for i in range(n):
            if (i*5+face) % 7 < 3:
                w.panel((i+.5)*w.length/n, .8, w.length/n*.82, 4.1, ROOMS[(i+face) % 3], .04)
            if m.detail:
                w.panel(i*w.length/n+.06, -2, .12, L3+1.5, MULLION, .07)
        if m.detail:
            w.panel(w.length/2, 5, w.length, .14, MULLION, .08)
    # Limestone walls either side of the 6th Street lobby.
    for s, d in ((29, 5.6), (50.5, 4.6)):
        west.box(s, -3.4, d, .9, L3+2.9, STONE, .3)
    west.panel(39.9, 0, 15.2, 4.6, warm("8c8f82"), .1)
    west.box(39.9, 3.5, 6.2, 2.4, .28, MULLION, 1.1)
    for i in range(9):
        y = S+1.1+(N-S-2.2)*i/8
        m.column(W+.9, y, -3.4, .48, L3+2.9, STONE, 10 if m.detail else 6, cap=False)
    for i in range(1, 6):
        x = W+.9+(E-W-1.8)*i/5
        m.column(x, S+1.1, -3, .48, L3+2.5, STONE, 10 if m.detail else 6, cap=False)
    # G Street: masonry frame, clerestory, two loading doors and the garage.
    north = m.wall((E, N), (W, N))
    north.panel(22.5, -3.6, 45, L3+3.1, STONE, 0)
    for i in range(5):
        s = 4.5+9*i
        north.panel(s, 3.35, 7.7, 2.5, DEEP, .05)
        if i in (0, 4):
            north.panel(s, -1.6, 7.7, 4.1, glass("587480"), .05)
        else:
            north.panel(s, -2.5, 7.7, 4.7, "b7b4aa", .05)
            if m.detail:
                for j in range(5):
                    north.panel(s, -1.75+j*.85, 7.7, .06, "8f8d86", .08)
        if m.detail:
            for d in (-1.28, 1.28):
                north.panel(s+d, 3.35, .1, 2.5, MULLION, .08)
        if i:
            north.box(9*i, -3.5, 1.05, .5, L3+3, STONE, .2)
    m.box(E-.5, N-.4, -3.5, 1, .8, L3+3, STONE)
    m.box(W+.5, N-.4, -3.5, 1, .8, L3+3, STONE)
    # The limestone brow shades the whole street storey.
    slab(m, rim(W-.75, E+.55, S-.75, N+.65), L3+.05, .55, STONE, DECK, True)


def portal(m):
    """Limestone frame, tall vertical fins and the 5th Street lobby."""
    lo, hi = PORTAL
    front, top = E+2.9, L7+.55
    for y in (lo+.5, hi-.5):
        m.box((E+front)/2, y, -3, front-E, 1, top+3, STONE)
    m.box((E+front)/2, (lo+hi)/2, top-1, front-E, hi-lo-2, 1, STONE)
    m.box((E+front)/2+.5, (lo+hi)/2, L3-.45, front-E+1, hi-lo-2, .5, STONE)
    a, b = (front-.75, lo+1), (front-.75, hi-1)
    w = m.wall(a, b)
    w.panel(w.length/2, L3, w.length, top-1-L3, glass("55707c"), 0)
    n, step = 22, w.length/22
    rise = (top-1-L3)/4
    for f in range(4):
        for i in range(n//2):
            if occupied(40, f, i):
                w.panel((2*i+1)*step, L3+f*rise+.5, step*1.72, rise-1, ROOMS[(i+f) % 3], .03)
        if f:
            w.panel(w.length/2, L3+f*rise-.25, w.length, .5, MULLION, .05)
    for i in range(1, n):
        if m.detail or i % 2 == 0:
            post(w, i*step, L3+.05, top-1, .17 if m.detail else .26, .62, WHITE)
    # The lobby is an intentional glow, broken into tall panes.
    lobby = m.wall((front-1.8, lo+1), (front-1.8, hi-1))
    lobby.panel(lobby.length/2, -3, lobby.length, L3+2.6, glass("6b7f82"), 0)
    for i in range(12):
        if 3 <= i <= 8 or i == 10:
            lobby.panel((i+.5)*lobby.length/12, -.4, lobby.length/12-.35, 6.3,
                        warm("b0a489"), .04)
    lobby.box(lobby.length/2, 2.7, 7.4, 2.2, .25, MULLION, 1)
    if m.detail:
        for i in range(1, 12):
            lobby.panel(i*lobby.length/12, -2, .12, L3+1.6, MULLION, .09)
        for d in (-1.8, 0, 1.8):
            lobby.panel(lobby.length/2+d, -.4, 1.5, 2.8, glass("394a50"), .07)
    m.light(front+1, (lo+hi)/2, 2.4, 8, "ffc98a")


def pavilion(m):
    """Four glazed storeys with bright fins, lower than the main block."""
    x, y, z = 32, 37.6, L5+.45
    corners = [(E, WING), (x, WING), (x, y), (E, y)]
    base = 2.4
    for j, (a, b) in enumerate(zip(corners[:3], corners[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, -3.4, w.length, z+3.4, glass("73a0ad"), 0)
        n = round(w.length/1.86)
        step = w.length/n
        for f, (low, high) in enumerate(((-.7, base), (base+.5, 6.1), (6.6, 9.8), (10.3, z-.7))):
            for i in range(n):
                on = (i+j) % 3 != 1 if f == 0 else occupied(50+j, f, i)
                if on:
                    w.panel((i+.5)*step, low, step*.78, high-low, ROOMS[(i+f) % 2], .03)
        for f in (6.35, 10.05):
            w.panel(w.length/2, f-.2, w.length, .4, "a9c0c0", .05)
        w.box(w.length/2, base, w.length+.3, .4, .32, WHITE, .1)
        for i in range(n+1):
            s = min(max(i*step, .13), w.length-.13)
            post(w, s, base+.3, z-.3, .24, .5, WHITE)
    slab(m, [(E, WING-.35), (x+.55, WING-.35), (x+.55, y+.5), (E, y+.5)], z, .5)
    guard(m, (E+.2, WING), (x, WING), z)
    guard(m, (x, WING), (x, y), z)
    guard(m, (x, y), (E, y), z)
    for q in (22, 27.4, 32.8):
        planter(m, 30.5, q, z, 1.1, 3.8)


def planter(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .6, "e7e3d9", top="6f7f4d", bottom=False)
    if m.detail:
        n = max(1, round(max(w, d)/1.35))
        for i in range(n):
            t = (i+.5)/n-.5
            shrub(m, x+(t*w if w > d else 0), y+(t*d if d >= w else 0), z+.55,
                  .5+.1*(i % 2), ("6c8f4d", "92824b", "577f4c")[i % 3], 6)


def plaza(m):
    """Raised beds and young trees between the portal and 5th Street."""
    with m.drape():
        for y, d in ((-32, 9), (-20.5, 9), (0, 9), (12.5, 8)):
            m.box(31.6, y, 0, 2.6, d, .55, STONE, top="6f7f4d", bottom=False)
            for t in (-.27, .27):
                m.tree(31.6, y+t*d, .5, 6.2+.7*(t > 0), "Ginkgo biloba")
            if m.detail:
                for i in range(5):
                    shrub(m, 31.6, y+(i-2)*d*.19, .5, .52,
                          ("577f4c", "92824b", "6c8f4d")[i % 3], 6)


def tower(m):
    p, f = "pilaster", "fin"
    lo, hi = PORTAL
    band(m, L3, L5, [(-15,S,p), (E,S,p), (E,lo,None), (E,hi,p), (E,WING,None), (E,N-1,None),
                     (E,N,f), (W,N,f), (W,8,"plain"), (W,-12,"plain"), (-18,-12,"deep"),
                     (-18,SOUTH,"deep"), (-15,SOUTH,p)])
    band(m, L5, L7, [(-15,S,p), (E,S,p), (E,lo,None), (E,hi,p), (E,WING,"plain"),
                     (BACK,WING,"deep"), (BACK,N,"plain"), (-11,N,f), (W,N,f),
                     (W,SOUTH,p), (-15,SOUTH,p)])
    band(m, L7, L9, [(-15,S,p), (E,S,p), (E,lo,p), (BACK,lo,"deep"), (BACK,hi,p),
                     (E,hi,p), (E,N-3.6,p), (TOP_E,N-3.6,p), (TOP_E,N,f), (W,N,f),
                     (W,SOUTH,p), (-15,SOUTH,p)])
    band(m, L9, L11, [(1,S,p), (E,S,p), (E,N-3.6,p), (TOP_E,N-3.6,p), (TOP_E,N,f), (W,N,f),
                      (W,-23,"plain"), (W,SOUTH,"plain"), (-15,SOUTH,"deep"), (1,SOUTH,p)])
    band(m, L11, L12, [(W,SOUTH,p), (TOP_E,SOUTH,p), (TOP_E,N,f), (W,N,f)])
    # Floor plates close every step and cast the long horizontal lines.
    o, t = .38, .38
    notch = [(-15-o,S-o), (E+o,S-o), (E+o,N+o), (W-o,N+o), (W-o,SOUTH-o), (-15-o,SOUTH-o)]
    corner = notch[:2] + [(E+o,N-3.6+o), (TOP_E+o,N-3.6+o), (TOP_E+o,N+o)] + notch[3:]
    slab(m, notch, L5+t, .8, soffit=True)
    slab(m, corner, L7+t, .8, soffit=True)
    slab(m, corner, L9+t, .8, soffit=True)
    slab(m, corner, L11+t, .8, soffit=True)
    slab(m, rim(W-.6, TOP_E+.6, SOUTH-.6, N+.6), L12+.2, .65, cap=ROOF)
    sides = 12 if m.detail else 6
    def column(x, y, z, top):
        m.column(x, y, z+.3, .5, top-z-.65, "d8d1c3", sides, cap=False)
    for y in (-20.5, -33.5):
        column(W+1.2, y, L3, L5)
    for y in (-24, -15, -6, 3):
        column(E-1.3, y, L7, L9)
    for y in (23.5, 32.5):
        column(E-1.3, y, L5, L7)
    for x in (-12.5, -4.5):
        column(x, S+1.3, L9, L11)
    guard(m, (W+.1,-12), (W+.1,S), L3)
    guard(m, (W,S+.1), (-15,S+.1), L3)
    guard(m, (E+2.6,lo+1), (E+2.6,hi-1), L7+.55)
    guard(m, (-15,S), (1,S), L9+t)
    guard(m, (E,S), (E,N-3.6), L11+t)
    guard(m, (-15,S), (E,S), L11+t)
    for y in (-25, -16, -7, 2):
        planter(m, E+.4, y+3.5, L7+.4, 1, 3.6)
    for y in (-28, -14, 0, 14, 28):
        planter(m, 21, y, L11+t, 1.1, 5)
    for x in (-8, 3, 14):
        planter(m, x, S+1.6, L11+t, 5, 1.1)


def crown(m):
    """Glazed amenity storey below a shallow brim, then screened plant."""
    z, top = L12+.2, 44.6
    path = [(-18,-28.5), (12.5,-28.5), (12.5,33.8), (-18,33.8)]
    for i, (a, b) in enumerate(zip(path, path[1:]+path[:1])):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, glass("63818c"), 0)
        n = round(w.length/3.05)
        for j in range(n):
            if i < 2 and (j*3+i) % 8 < 2:
                w.panel((j+.5)*w.length/n, z+.35, w.length/n*.8, 3.1, ROOMS[j % 3], .03)
            if m.detail or i > 1:
                w.panel(j*w.length/n+.1, z, .2, top-z, WHITE, .06)
    slab(m, rim(-18.5, 15.6, -30.6, 34.4), top+.35, .45, cap=ROOF, soffit=True)
    z = top+.35
    x0, x1, y0, y1, h = -16.8, 4.8, -23, 32.6, 1.65
    screen = metal("c7cac5")
    for x in (x0, x1):
        m.box(x, (y0+y1)/2, z, .3, y1-y0, h, screen, bottom=False)
    for y in (y0, y1):
        m.box((x0+x1)/2, y, z, x1-x0-.3, .3, h, screen, bottom=False)
    # Five paired cooling units along the northwest side.
    for i in range(5):
        y = 28.8-i*5.5
        m.box(-13.2, y, z, 5.7, 4.5, 1.25, "a5adac", bottom=False)
        for x in (-14.6, -11.8):
            m.column(x, y, z+1.25, 1.18, .2, "5a6264", 14 if m.detail else 6)
            if m.detail:
                m.column(x, y, z+1.46, .32, .05, "aab1b0", 6)
                for a in ((1, .12), (.12, 1)):
                    m.box(x, y, z+1.46, 2*a[0], 2*a[1], .03, "8b9393", bottom=False)
    for x, y, w, d, h in ((-3, 26, 8, 6.5, 1.3), (-2.5, 15.5, 9.4, 7, 1.5),
                          (-.5, 5.5, 5, 6, 1.1), (-12.5, -1.5, 5, 3.6, 1)):
        m.box(x, y, z, w, d, h, "b8bdba", bottom=False)
        if m.detail:
            for k in range(4):
                m.box(x-w*.36+k*w*.24, y, z+h, w*.12, d*.72, .09, "7d8787", bottom=False)
    # Solar arrays on the open roof. Their arrangement is an estimate.
    solar = glass("2d4459")
    for i in range(6 if m.detail else 3):
        d, gap = (1.7, 2.45) if m.detail else (3.4, 4.9)
        y = -20.6+i*gap+(0 if m.detail else .85)
        m.quad((-15.5,y-d/2,z+.25), (3.4,y-d/2,z+.25), (3.4,y+d/2,z+.62), (-15.5,y+d/2,z+.62), solar)
        if m.detail:
            m.quad((3.4,y+d/2,z), (-15.5,y+d/2,z), (-15.5,y+d/2,z+.62), (3.4,y+d/2,z+.62), "8a9293")
    for i in range(13 if m.detail else 1):
        y, d = (-19.5+i*3.9, 3.4) if m.detail else (3.9, 50.2)
        m.box(10, y, z, 6, d, .22, solar, bottom=False)


def build(m):
    street(m)
    portal(m)
    plaza(m)
    pavilion(m)
    tower(m)
    crown(m)
