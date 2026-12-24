"""525 Lexington, the former Shelton Hotel. East and north follow the street
grid in this frame, so the avenue front faces -X and 49th Street faces +Y."""
from math import cos, sin, pi
from art import brick, ashlar, glass, window, metal, standing_seam

PLACE = dict(name="525 Lexington Avenue", at=[-73.97265, 40.75546], angle=-29,
             group="tower", replace=[[-1.14, .69, 6, 6]], detail=45,
             view=[-2, 2, 68, 18.2, 64, 197], anchor=[-6, 3, 121])

clay = brick("ac9a84")
buff = brick("bba993")
stone = ashlar("d2c6b0")
trim = "cdbfa5"
shade = "6f5d4e"
grille = "4a4540"
pane = glass("43525f")
rail = "b9b2a4"
room = window("8a7458")
gravel = "a89781"
teal = "7f938d"
copper = standing_seam("9db5a8")
verdigris = "a9bfb0"
bronze = metal("4b4642")

BASE, PAV, MID, TOP = 13.7, 50.4, 71.1, 109.3    # surveyed roof planes
DEEP = .5
LOW = [BASE+.25+i*2.97 for i in range(12)]         # stories 3-14
HIGH = [PAV+4.05+i*3.05 for i in range(5)]         # stories 16-20
TALL = [MID+.55+i*3.0 for i in range(10)]          # stories 21-30


def inset(ring, t):
    """Move every edge of a counterclockwise, right-angled ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for a, b in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            if abs(a[0]-b[0]) > abs(a[1]-b[1]):
                y += t if b[0] > a[0] else -t
            else:
                x -= t if b[1] > a[1] else -t
        out.append((x, y))
    return out


def along(w, c):
    """Distance on a wall for an absolute coordinate on its own axis."""
    return abs(c-w.a[0]) if abs(w.cs) > .5 else abs(c-w.a[1])


def notched(m, ring, lanes):
    """Cut the recessed window bays into the outline itself."""
    out = []
    for i, w in enumerate(m.walls(ring)):
        out.append(w.a)
        cuts = sorted((along(w, c), r) for c, r in lanes.get(i, ()))
        for s, r in cuts:
            out += [w.xy(s-r), w.xy(s-r, -DEEP), w.xy(s+r, -DEEP), w.xy(s+r)]
    return out


def rim(m, ring, z, rise, roof, tint=trim, thick=.4):
    inner = inset(ring, thick)
    m.cap(ring, z+rise, tint, holes=[inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], z+rise, buff)
    m.cap(inner, z, roof)


def tier(m, ring, lo, hi, roof, lanes=None, head=1.9, rise=.9):
    """Brick shaft whose recessed bays stop below a continuous parapet."""
    lanes = lanes or {}
    if lanes:
        m.sides(n := notched(m, ring, lanes), lo, n, hi-head, clay)
        m.sides(ring, hi-head, ring, hi+rise, clay)
        for i, w in enumerate(m.walls(ring)):
            for c, r in lanes.get(i, ()):
                s = along(w, c)
                m.quad(w.pt(s-r, hi-head, -DEEP), w.pt(s+r, hi-head, -DEEP),
                       w.pt(s+r, hi-head), w.pt(s-r, hi-head), shade)
    else:
        m.sides(ring, lo, ring, hi+rise, clay)
    rim(m, ring, hi, rise, roof)


def column(m, w, c, floors, seed, out=.05, width=1.2, height=1.75, sill=.85, unit=False):
    """One stack of sash windows. The same rooms glow at both distances."""
    s = along(w, c)
    k = round(c*7)
    lights = [(k*13 + j*29 + seed*17 + j*j*5 + k*j*3) % 31 < 5 for j in range(len(floors))]
    skip = False
    for j, z in enumerate(floors):
        on = lights[j]
        if skip:
            skip = False
            continue
        if not m.detail and not on and z < 45 and j+1 < len(floors) and not lights[j+1]:
            # Two dark sashes become one narrower pane of about equal area.
            step = floors[j+1]-z
            if step < 4:
                tall = step+height
                w.panel(s, z+sill, width*2*height/tall, tall, pane, out)
                skip = True
                continue
        w.panel(s, z+sill, width, height, room if on else pane, out)
        if m.detail:
            w.panel(s, z+sill+height*.47, width, .11, rail, out+.04)
            if unit:                               # through-wall cooling grille
                w.panel(s, z+sill-.52, width+.2, .4, grille, out)
            else:
                w.panel(s, z+sill-.16, width+.2, .16, trim, out)


def corbels(m, w, s0, s1, z, tint=trim, pitch=.98, h=1.15, out=.0):
    """Arched corbel table: a pale ledge over small pointed shadows."""
    c, span = (s0+s1)/2, s1-s0
    if not m.detail:
        w.panel(c, z+h*.35, span, h*.65, tint, out+.06)
        return
    w.panel(c, z, span, h, buff, out+.12)
    w.box(c, z+h, span, .3, .24, tint, out+.12)
    n = max(2, round(span/pitch))
    for i in range(n):
        s, r = s0+span*(i+.5)/n, span/n*.33
        w.panel(s, z, r*2, h*.52, shade, out+.17)
        m.tri(w.pt(s-r, z+h*.52, out+.17), w.pt(s+r, z+h*.52, out+.17),
              w.pt(s, z+h*.86, out+.17), shade)


def chevrons(m, w, s0, s1, z, h, tint, back=None, out=.05, pitch=1.25):
    if not m.detail:
        return
    if back:
        w.panel((s0+s1)/2, z, s1-s0, h, back, out)
    n = max(2, round((s1-s0)/pitch))
    p = (s1-s0)/n
    for i in range(n):
        s = s0+p*i
        m.tri(w.pt(s, z, out+.05), w.pt(s+p, z, out+.05), w.pt(s+p/2, z+h, out+.05), tint)


def arched(m, w, s, z, width, h, out, lit=False):
    """Twin arched lights in a stone surround."""
    n = 8 if m.detail else 3
    if m.detail:
        w.arch(s, z, width+.55, h+.4, trim, out, n)
    w.arch(s, z, width, h, room if lit else pane, out+.05, n)
    if m.detail:
        w.panel(s, z, .17, h*.8, trim, out+.1)


def arcade(m, w, s0, s1, n, spring, top, depth, pier, solid):
    """Round-headed arches cut through a free-standing front wall."""
    pitch = (s1-s0)/n
    r = (pitch-pier)/2
    k = 10 if m.detail else 4
    for i in range(n):
        c = s0+pitch*(i+.5)
        arc = [(c-r*cos(pi*j/k), spring+r*sin(pi*j/k)) for j in range(k+1)]
        for (a, z), (b, y) in zip(arc, arc[1:]):
            m.quad(w.pt(a, z), w.pt(b, y), w.pt(b, top), w.pt(a, top), stone)
            if m.detail:                           # soffit and raised archivolt
                m.quad(w.pt(a, z, -depth), w.pt(b, y, -depth), w.pt(b, y), w.pt(a, z), trim)
                q = 1+.2/r
                m.quad(w.pt(a, z, .1), w.pt(b, y, .1),
                       w.pt(c+(b-c)*q, spring+(y-spring)*q, .1),
                       w.pt(c+(a-c)*q, spring+(z-spring)*q, .1), "e0d5c0")
        for s in (c-r-pier/4, c+r+pier/4):
            w.panel(s, spring, pier/2, top-spring, stone, 0)
    for i in range(n+1):
        s = s0+pitch*i
        wide = pier if 0 < i < n else pier/2
        s += pier/4 if i == 0 else -pier/4 if i == n else 0
        w.box(s, spring-.75, wide, depth, .75, "ddd1bb", -depth/2)
        if solid:
            w.box(s, 0, wide*.86, depth, spring-.75, stone, -depth/2)
        else:
            m.box(*w.xy(s, -depth/2), 0, .95, .95, 1.9, stone, w.angle)
            m.column(*w.xy(s, -depth/2), 1.9, .36, spring-2.65, "d9cdb8",
                     10 if m.detail else 5, cap=False)
    # Lid between the arcade wall and the hotel wall behind it.
    m.quad(w.pt(s0, spring+r, -depth), w.pt(s0, spring+r), w.pt(s1, spring+r),
           w.pt(s1, spring+r, -depth), shade)


def balcony(m, w, s, z, width):
    w.box(s, z, width, .95, .25, trim, .45)
    w.box(s, z-.6, width*.6, .5, .6, trim, .25)
    if m.detail:
        w.box(s, z+1.0, width, .14, .14, trim, .84)
        for i in range(7):
            w.box(s+(i-3)*width/6.6, z+.25, .13, .12, .75, trim, .84)


def pavilion_base(m, w, centres, doors=()):
    """Three-bay limestone end block with a balcony over the middle bay."""
    for i, c in enumerate(centres):
        s = along(w, c)
        w.panel(s, .15 if i in doors else 1.45, 1.55, 3.6 if i in doors else 2.5, pane, .05)
        if i == 1:
            arched(m, w, s, 6.6, 1.65, 3.9, .05, True)
            if m.detail:
                balcony(m, w, s, 6.1, 2.9)
        else:
            w.panel(s, 6.9, 1.35, 2.7, pane, .05)
            if m.detail:
                w.panel(s, 6.7, 1.65, .2, trim, .1)
                w.panel(s, 11, .85, .85, "bfb096", .06)


def cornice(m, w, s0, s1):
    c, span = (s0+s1)/2, s1-s0
    w.box(c, 13.05, span, .5, .65, trim, .2)
    if m.detail:
        n = round(span/1.3)
        for i in range(n):
            w.box(s0+span*(i+.5)/n, 12.6, .28, .4, .45, trim, .2)


def street_level(m):
    # Recess the avenue porch and the shallower 49th Street arcade.
    porch, bay = 2.0, .8
    ring = [(-23.2,-17.82), (-11.9,-17.82), (-11.9,-13), (-2.05,-13), (-2.05,-36),
            (9.6,-36), (9.6,-14.5), (20.65,-14.5), (20.65,24.15),
            (8.8,24.15), (8.8,24.15-bay), (-12.05,24.15-bay), (-12.05,24.15),
            (-23.2,24.15), (-23.2,12.15), (-23.2+porch,12.15),
            (-23.2+porch,-6.15), (-23.2,-6.15)]
    m.sides(ring, 0, ring, BASE, stone)
    full = ring[:9]+[(-23.2,24.15)]
    m.cap(full, BASE, gravel)
    west = m.wall((-23.2,24.15), (-23.2,-17.82))
    north = m.wall((20.65,24.15), (-23.2,24.15))
    south = m.wall((-2.05,-36), (9.6,-36))

    # Avenue loggia of five arches, its inner doors and the curved marquee.
    arcade(m, west, 12, 30.3, 5, 9.35, BASE, .8, .75, False)
    for i in range(5):
        s = 12+18.3*(i+.5)/5
        arched(m, west, s, 6.6, 1.7, 2.9, -porch+.05, i in (1, 3))
        door = 1 <= i <= 3
        west.panel(s, .25, 2.35 if door else 1.6, 4.2 if door else 3.3, "ded2bb", -porch+.05)
        west.panel(s, .25, 1.6 if door else 1.05, 3.6 if door else 2.9,
                   room if door else pane, -porch+.1)
    west.box(21.15, 0, 18.2, 2.0, .25, "b6ab98", -1)
    n = 14 if m.detail else 6
    rim_ = [(21.15-9*cos(pi*i/n), 3.3*sin(pi*i/n)**.7 if 0 < i < n else 0) for i in range(n+1)]
    for (a, d), (b, e) in zip(rim_, rim_[1:]):
        m.quad(west.pt(a,5.55,.0), west.pt(a,5.55,d), west.pt(b,5.55,e), west.pt(b,5.55,.0), "dcdccb")
        m.quad(west.pt(a,5.7,d), west.pt(a,5.7,.0), west.pt(b,5.7,.0), west.pt(b,5.7,e), "c9d2cb")
        m.quad(west.pt(a,5.4,d), west.pt(b,5.4,e), west.pt(b,5.85,e), west.pt(a,5.85,d), metal("d9dcda"))
        if m.detail:
            m.beam(west.pt(b,5.76,.05), west.pt(b,5.76,e), .05, bronze, 4)
    if m.detail:
        for s in (15.6, 19.3, 23, 26.7):
            m.wire(west.pt(s, 8.2, .05), west.pt(s, 5.8, 2.4), .03, "5e5d58")

    # Six arches and awnings on 49th Street.
    arcade(m, north, 11.85, 32.7, 6, 9.15, BASE, bay, .85, True)
    for i in range(6):
        s = 11.85+20.85*(i+.5)/6
        arched(m, north, s, 6.55, 1.65, 3.0, -bay+.05, i in (1, 4))
        north.panel(s, .5, 1.7, 3.0, room if i in (0, 2, 3) else pane, -bay+.06)
        chevrons(m, north, s-1.3, s+1.3, 5.5, .5, "bd9f70", "ddd4c4", -bay+.05, .52)
        a, b = s-1.25, s+1.25
        if m.detail:
            top, foot = [north.pt(t, 4.9, -bay+.1) for t in (a, b)], [north.pt(t, 3.65, .85) for t in (a, b)]
            hem = [north.pt(t, 3.3, .85) for t in (a, b)]
            m.quad(foot[0], foot[1], top[1], top[0], "3f444b")
            m.quad(hem[0], hem[1], foot[1], foot[0], "3f444b")
            m.tri(hem[0], foot[0], top[0], "363b41")
            m.tri(foot[1], hem[1], top[1], "363b41")

    pavilion_base(m, west, (21.6, 18.15, 14.7), (0,))
    pavilion_base(m, west, (-8.7, -12.0, -15.3), (1, 2))
    pavilion_base(m, north, (-14.6, -17.6, -20.6))
    for c in (11.4, 14.7, 18.0):                  # plainer service pavilion
        s = along(north, c)
        for z, h in ((1.3, 2.6), (5.1, 1.5), (8.4, 2.6)):
            north.panel(s, z, 1.45, h, pane, .05)
    cornice(m, west, 0, west.length)
    cornice(m, north, 0, north.length)
    for w, s0, s1 in ((west, 12, 30.3), (north, 11.85, 32.7)):
        w.box((s0+s1)/2, BASE, s1-s0, .45, 1.15, stone, -.23, trim)
        if m.detail:
            k = 5 if w is west else 6
            for i in range(k+1):
                s = s0+(s1-s0)*i/k
                w.box(min(max(s, s0+.4), s1-.4), BASE, .75, .62, 1.3, trim, -.2)
                if 0 < i < k:
                    w.box(s, 11.75, .3, 1.0, .35, trim, .5)

    # South front of the 48th Street wing.
    s = 5.5
    south.arch(s, 1.1, 4.6, 6.7, trim, .04, 10 if m.detail else 5)
    south.arch(s, 1.1, 3.9, 6.2, "c5b79f", .08, 10 if m.detail else 5)
    south.panel(s, 1.1, 3.9, 3.7, pane, .12)
    for q in (1.65, 9.35):
        south.panel(q, .15 if q < 5 else 1.1, 1.7, 3.6, pane, .05)
        south.panel(q, 8.4, 1.6, 2.1, pane, .05)
    south.panel(s, 8.4, 3.4, 2.1, pane, .05)
    if m.detail:
        for q in (-1, 0, 1):
            south.panel(s+q*.98, 1.1, .2, 3.7, trim, .17)
        for q, h in ((1.65, 8.4), (9.35, 8.4), (s-.85, 8.4), (s, 8.4), (s+.85, 8.4)):
            south.panel(q, h, .16, 2.1, trim, .1)
    chevrons(m, south, .3, 11.35, 11.5, .8, "bd9f70", "ddd4c4", .05, .62)
    cornice(m, south, 0, south.length)

    if m.detail:                                   # dark avenue awning
        s = 2.55
        top = [west.pt(q, 5.5, .06) for q in (s-1.5, s+1.5)]
        foot = [west.pt(q, 3.7, 1.8) for q in (s-1.5, s+1.5)]
        hem = [west.pt(q, 3.3, 1.8) for q in (s-1.5, s+1.5)]
        m.quad(foot[0], foot[1], top[1], top[0], "34383d")
        m.quad(hem[0], hem[1], foot[1], foot[0], "34383d")
        m.tri(hem[0], foot[0], top[0], "2c3034")
        m.tri(foot[1], hem[1], top[1], "2c3034")


def pavilions(m):
    boxes = [
        ((-23.2,-17.82,-11.9,-6.15), {3: (-8.6,-12,-15.4), 2: (-20.8,)}),
        ((-23.2,12.15,-12.05,24.15), {3: (21.6,18.15,14.7), 2: (-14.6,-17.6,-20.6), 0: (-20.8,)}),
        ((8.8,12.85,20.65,24.15), {2: (11.4,14.7,18), 3: (20.4,22.6), 1: (15.2,18.5,21.8), 0: (17.8,)}),
        ((9.6,-14.5,20.65,-2.6), {0: (12,15.1,18.2), 1: (-12,-8.5,-5), 2: (17.9,)}),
        ((-2.05,-36,6.85,-12), {0: (-.4,2.4,5.2), 1: (-33.8,-31.2,-28,-25.2,-21.6,-18.6,-15.4)})]
    for k, ((x0, y0, x1, y1), faces) in enumerate(boxes):
        ring = [(x0,y0), (x1,y0), (x1,y1), (x0,y1)]
        tier(m, ring, BASE, PAV, "b7a68d" if k == 4 else teal)
        for i, w in enumerate(m.walls(ring)):
            if i not in faces:
                continue
            for j, c in enumerate(faces[i]):
                # The neighbor on 49th Street hides the lower east windows.
                floors = LOW[6:] if i == 1 and k in (2, 3) else LOW
                slim = k == 4 and i == 1 and j in (1, 4)
                column(m, w, c, floors, k*5+i, unit=j % 2 == 0 and not slim,
                       width=.75 if slim else 1.2)
            s = [along(w, c) for c in faces[i]]
            if len(s) > 1:
                a, b = min(s)-1.25, max(s)+1.25
                corbels(m, w, max(a, .3), min(b, w.length-.3), 48.95)
    # Hipped garden pavilion and trellis on the wing roof.
    m.box(1.95, -33.25, PAV, 6.0, 3.5, 3, clay, top=False, bottom=False)
    hip(m, (-1.26,-35.17,5.15,-31.33), (.4,3.5), 53.4, 54.8, False)
    m.box(-.6, -22.4, PAV, 1.7, 15.5, 2.5, "746555", top="5f5a52", bottom=False)
    if m.detail:
        for i in range(6):
            m.box(5.2, -29+i*2.7, PAV, 1.2, 1.5, .8, "64804f", bottom=False)
        for i in range(10):
            m.box(-.6, -29.4+i*1.55, PAV+2.5, 2.1, .16, .16, "8d7a63", bottom=False)
        for x, y in ((-20.7,-9), (-20.7,-14.5), (-20.7,15), (-15,21.6), (12,21.6), (18,16)):
            m.box(x, y, PAV, 1.5, 1.5, .75, "64804f", bottom=False)


def hip(m, eave, ridge, z, top, ns):
    """Four copper planes. The ridge runs north-south when ns is true."""
    x0, y0, x1, y1 = eave
    a, b, c, d = (x0,y0,z), (x1,y0,z), (x1,y1,z), (x0,y1,z)
    if ns:
        x = (x0+x1)/2
        p, q = (x,ridge[0],top), (x,ridge[1],top)
        m.tri(a, b, p, copper); m.quad(b, c, q, p, copper)
        m.tri(c, d, q, copper); m.quad(d, a, p, q, copper)
    else:
        y = (y0+y1)/2
        p, q = (ridge[0],y,top), (ridge[1],y,top)
        m.quad(a, b, q, p, copper); m.tri(b, c, q, copper)
        m.quad(c, d, p, q, copper); m.tri(d, a, p, copper)
    if m.detail:
        m.beam(p, q, .13, verdigris, 4)
        for u, v in ((a,p), (d, q if ns else p), (b, p if ns else q), (c,q)):
            m.beam(u, v, .11, verdigris, 4)


WEST = [3.0+2.6*k for k in range(-3, 4)]
NORTH = [-1.6+2.97*k for k in range(-3, 4)]


def middle(m):
    ring = [(-18.4,-13), (15.5,-13), (15.5,-2.45), (-1.12,-2.45),
            (-1.12,6.75), (15,6.75), (15,19.05), (-18.4,19.05)]
    cut = {7: [(WEST[k], 1.0) for k in (0, 2, 4, 6)],
           6: [(NORTH[k], 1.1) for k in (0, 2, 4, 6)],
           0: [(NORTH[k], 1.1) for k in (0, 2, 4)]}
    tier(m, ring, BASE, MID, gravel, cut)
    walls = m.walls(ring)
    for i, centres, outer in ((7, WEST, (-11, -8, 14, 17)),
                              (6, NORTH, (-16.4, -13.3, 10.6, 13.3)),
                              (0, NORTH, (-16.4, -13.3, 10.6, 13.6))):
        w = walls[i]
        full = i != 0
        for k, c in enumerate(centres):
            deep = k % 2 == 0 and not (i == 0 and k == 6)
            out = -DEEP+.05 if deep else .05
            floors = (LOW if full or k == 6 else [])
            column(m, w, c, floors+HIGH, i*3+1, out, unit=k in (0, 2, 4, 5))
            s = along(w, c)
            if deep:                               # tall arched social floor
                arched(m, w, s, PAV+.55, 1.2, 2.75, out, k == 2)
                if full:
                    r = 1.0 if i == 7 else 1.1
                    if m.detail:
                        w.box(s, 48.75, 2*r, DEEP, 1.5, buff, -DEEP/2+.02, trim)
                        for q in (-.62, 0, .62):
                            w.arch(s+q, 48.75, .42, 1.05, shade, .07, 4)
                    else:
                        w.panel(s, 49.3, 2*r, .9, trim, .02)
                if m.detail:
                    for q in (-.62, 0, .62):
                        w.arch(s+q, 69.2, .44, 1.15, shade, .05, 4)
            else:
                w.panel(s, PAV+.75, 1.25, 1.9, pane, .05)
                if full and m.detail:              # small half-round balconies
                    p = w.xy(s, .05)
                    m.column(*p, 48.75, .3, .7, trim, 8, .92, cap=False)
                    m.column(*p, 49.45, .92, 1.1, buff, 10, cap=trim)
        for c in outer:
            column(m, w, c, HIGH, i*3+2)
            w.panel(along(w, c), PAV+.95, 1.2, 1.75, pane, .05)
        # Zigzag course under the coping.
        chevrons(m, w, .4, w.length-.4, 70.65, .75, trim, None, .04, 1.3)
        w.panel(w.length/2, 71.45, w.length, .5, trim, .05)
    for i, centres in ((1, (-10.6, -7.7, -4.8)), (5, (9, 12.4, 16.6)),
                       (2, (13.4, 10.2, 7.0, 3.8)), (4, (13, 9.8, 6.6, 3.4))):
        for c in centres:
            side = i in (1, 5)
            if not (side or m.detail):
                continue                           # rear light court
            column(m, walls[i], c, ([PAV+.5] if side else LOW[2:]+[PAV+.5])+HIGH, i+40, unit=side)
        walls[i].panel(walls[i].length/2, 71.45, walls[i].length, .5, trim, .05)
    if m.detail:
        for x, y in ((-18.4,-13), (-18.4,19.05), (15,19.05), (15.5,-13)):
            m.column(x, y, PAV+.9, .32, MID-PAV+.6, buff, 6, cap=trim)
        for x, y in ((-18.4,-13), (-18.4,19.05)):
            m.column(x, y, MID+1.5, .5, 1.2, trim, 6, .1)
    # Roof plant on the two rear arms, and links across the light court.
    for x, y, w, d, h in ((10.6,11.5,2.6,5.5,2.4), (11.2,16.3,3,2,1.8), (10.8,-7.6,2.8,6,2.6)):
        m.box(x, y, MID+.5, w, d, h, "c9c8c2", top="d8d7d0")
        if m.detail:
            for q in (-1, 0, 1):
                m.column(x, y+q*d*.3, MID+.5+h, min(w,d)*.13+.2, .16, "5d6263", 10)
    m.box(14.0, 2.15, PAV-1.2, 1.5, 9.4, 3.6, clay, top=gravel)
    m.box(5.2, 2.15, MID+.2, .35, 9.4, .5, bronze)


def tower(m):
    ring = [(-16.19,-10.55), (5.82,-10.55), (5.82,-2.52), (-1.2,-2.52),
            (-1.2,6.82), (5.82,6.82), (5.82,16.85), (-16.19,16.85)]
    short = [-5.18+2.8*k for k in range(-2, 3)]
    cut = {7: [(WEST[k], 1.0) for k in (0, 2, 4, 6)],
           0: [(short[k], .95) for k in (0, 2, 4)],
           6: [(short[k], .95) for k in (0, 2, 4)]}
    body = notched(m, ring, cut)
    m.sides(body, MID, body, TOP+1.1, clay)
    inner = inset(ring, .95)
    m.cap(body, TOP+1.1, trim, holes=[inner[::-1]])
    m.sides(inner[::-1], TOP, inner[::-1], TOP+1.1, buff)
    m.cap(inner, TOP, gravel)
    walls = m.walls(ring)
    for i, centres, outer in ((7, WEST, (-8.3, 14.3)), (0, short, (-14.2, 3.8)),
                              (6, short, (-14.2, 3.8))):
        w = walls[i]
        marks = [0]
        for k, c in enumerate(centres):
            s = along(w, c)
            if k % 2 == 0:
                r = cut[i][0][1]
                marks += [s-r, s+r]
                column(m, w, c, TALL[:9], i*3+7, -DEEP+.05, .8, 1.2, 1.1)
                # Double-height top story: limestone field, arch and corbels.
                w.panel(s, 101, 2*r, TOP+1.1-101, trim, -DEEP+.03)
                arched(m, w, s, 101.8, 1.3, 5.2, -DEEP+.06, k == 2)
                w.box(s, 100.2, 2*r, DEEP, .95, trim, -DEEP/2+.1)
                if m.detail:
                    for q in (-.6, 0, .6):
                        w.panel(s+q, 100.2, .34, .55, shade, .14)
                    for q in (-.45, .45):          # pierced parapet panel
                        w.panel(s+q, TOP-.55, .62, 1.1, "8f826f", -DEEP+.08)
                    m.column(*w.xy(s, -.5), TOP+1.1, .33, 1.25, trim, 6, .42)
            else:
                column(m, w, c, TALL, i*3+8)
                if m.detail:
                    w.box(s, 106.4, .4, 1.3, .45, trim, .55)
        for c in outer:
            column(m, w, c, TALL, i*3+9)
            w.panel(along(w, c), 104.6, .7, 1.1, pane, .05)
        # Brick between the arches rises above the pierced panels.
        marks = sorted(marks+[w.length])
        for a, b in zip(marks[::2], marks[1::2]):
            w.box((a+b)/2, TOP+1.1, b-a, .9, .75, buff, -.45, trim)
    for i, centres in ((1, (-8.4, -5)), (5, (9.4, 13.8)), (2, (3.6,)), (4, (3.6,)), (3, (-1.2, 5.6))):
        for c in centres:
            if m.detail or i in (1, 5):
                column(m, walls[i], c, TALL, i+50)
    if m.detail:
        for x, y in ((-16.19,-10.55), (5.82,-10.55), (5.82,16.85), (-16.19,16.85)):
            m.column(x, y, MID+.9, .3, 32, buff, 6, cap=False)
    for x, y in ((-16.19,-10.55), (5.82,-10.55), (5.82,16.85), (-16.19,16.85)):
        # Abstract diagonal corner blocks where the winged brackets project.
        u, v = (1 if x > 0 else -1), (1 if y > 0 else -1)
        m.beam((x-u*.4, y-v*.4, 103.3), (x+u*.75, y+v*.75, 104.2), .55, "cfc6b5", 4, .42)


def crown(m):
    x0, y0, x1, y1 = -12.29, -5.45, -1.09, 11.7
    ring = [(x0,y0), (x1,y0), (x1,y1), (x0,y1)]
    m.prism(ring, TOP, 115.5, clay, cap=verdigris)
    for i, w in enumerate(m.walls(ring)):
        n = 3 if i % 2 == 0 else 5
        for j in range(n):
            s = w.length*(j+.5)/n
            w.arch(s, TOP+1.5, 1.5, 3.5, shade, .05, 6 if m.detail else 4)
            if m.detail:
                w.arch(s, TOP+1.7, 1.0, 2.9, pane, .1, 6)
        w.box(w.length/2, 115.05, w.length+.3, .3, .5, verdigris, .1)
    hip(m, (-11.09,-4.64,-2.34,10.52), (.13,6.15), 115.5, 121.1, True)
    for x, y in ring:
        u, v = (.6 if x < -5 else -.6), (.6 if y < 3 else -.6)
        m.column(x+u, y+v, 115.5, .55, .9, verdigris, 8 if m.detail else 5, .5)
    # Stack in the rear court with its two flues.
    m.box(.65, 2.1, BASE, 3.4, 3.4, 103.1, clay, top=trim, bottom=False)
    m.box(.65, 2.1, 115.9, 3.8, 3.8, .5, trim, top=False)
    for y in (1.3, 2.9):
        m.box(.65, y, 116.8, 1.9, 1.15, .06, "332f2c", bottom=False)
    if m.detail:
        for x, y, h in ((-15,-9.4,3.2), (-15,15.6,3), (4.6,-9.4,2.6), (-8.5,-9.6,2.4)):
            m.column(x, y, TOP, .07, h, "bcbfbd", 5)
            m.box(x, y, TOP+h-1.5, .32, .22, 1.5, "e0e1dd")
        m.box(-13.9, 4, TOP, 1.3, 7, 1.5, "8b8d8a")
        m.box(2.6, 12.4, TOP, 2.4, 2.8, 1.6, "b9b7b0")


def build(m):
    street_level(m)
    pavilions(m)
    middle(m)
    tower(m)
    crown(m)
