"""Kauffman Stadium. A sunken ballpark in a horseshoe bowl, open toward its fountains.

Plan points are metres east and north of the kansas-sports pack origin, read from
the USGS lidar survey. S() moves them to this object's own origin. H() converts a
survey elevation to height above the concourse, so the field lies about 10 m down.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import (along, circle, clay, convex_parts, curtain, display, edges, glass, lit,
                 metal, pavers, seats, spray, standing_seam, turf, water)

CX, CY, DATUM = 135, 265, 270.5


def S(*pts): return [(x-CX, y-CY) for x, y in pts]
def H(z): return z-DATUM


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))
    return ring if area > 0 else ring[::-1]


# Seating runs clockwise, from right field behind home plate to left field.
LOW_F = S((212,253.5),(209,247.5),(203.5,244.8),(180,240),(149.5,234),(109.8,229),(98.5,229.7),
          (89.5,235.8),(84.2,245),(83.2,257),(87.2,275),(92.4,296),(97.7,317),(102.2,333.5),
          (106.6,349.5),(110,354.5),(115.5,358))
LOW_B = S((234,247),(229.5,234),(220.5,226.5),(187,218),(146,208),(113,203.5),(93,206),(74,217),
          (62,235),(59,255),(60.5,279),(65,302),(72.5,324),(79,341),(87,365),(93,374),(108,381))
LOW_Z = [271,271,270.9,268.3,267,266.4,266.5,267.2,267.5,267.4,267.4,267.4,267.6,268.3,270.3,270.8,270.8]
UP_F = S((220.5,225.5),(203,222.5),(188,219),(176,216.3),(159,212),(138,206.7),(117,204.7),(100,205.5),
         (89,209),(79,215),(71.5,222),(66.3,229.5),(63,236.5),(61,244.5),(60.3,256),(61,271),
         (63,287.3),(66.5,301),(70,313.5),(74.5,327),(80,343),(84,356.5),(88.3,367.8))
UP_B = S((219.7,224.6),(200,207.3),(185,196),(172.5,188.5),(155,180.5),(132.5,173.5),(112.5,171),(95,173.5),
         (80,178.5),(65,186),(51.3,196),(40.5,208.5),(32.5,222.3),(27.5,237.3),(25.5,254.8),(27,272.3),
         (31.3,289.8),(39.3,304.8),(47.5,318.5),(56.3,332.3),(67.5,349.8),(77.5,359.8),(87.3,367.5))
UP_Z = [279.6,288.5,293,294.5]+[294.5]*15+[293,288.5,284.5,279.6]
ROOF_F = S((152.5,193.5),(132.5,189),(112.5,185.3),(98,186.2),(84,190),(71,196.2),(59.5,205),(51.5,214.5),
           (46.3,225),(43,238),(41.7,252),(42.5,269.8),(46.3,287.3),(52,301.8))
ROOF_B = UP_B[4:18]
BAR = S((181.3,211.8),(167.5,201))+ROOF_F+S((62.5,314.8),(73,328.5))
RAFTERS = [S(*p) for p in (
    ((179.5,211),(181.3,194.8)),((171.3,203.5),(174.5,191)),((163.8,199.8),(167.5,187.3)),((157.5,196),(160,182.3)),
    ((56.3,306.8),(42.5,310.3)),((60,313.5),(46.3,316.8)),((65,319.8),(51.3,323.5)),((70,327.3),(56.3,331)))]

# Outfield fence. The gaps are drawn in from the 2020 survey line to the 2026 distances.
FENCE = S((214,255.5),(212.4,279.5),(207.8,305.5),(204.2,319),(199,330.5),(185,342.2),(166.6,349.9),
          (150.4,355),(140.3,356.8),(116.5,357.5))
FIELD = LOW_F[::-1]+FENCE[:-1]
RF_PEN = S((212.4,279.5),(222.3,279.5),(223,270.5),(220.4,252.8),(212,253.5),(214,255.5))
LF_PEN = S((140.3,356.8),(142,366.5),(113.5,365.5),(115.5,358))
PIT_OUT = S((108,381),(109.5,381.5),(143,380),(150,378),(170,373.5),(187,365),(197,355.5),(219,336.5),(222,335.5),
                  (231.5,311),(235.6,288),(236.3,279.5),(236.5,265),(234,247))
PIT = ccw(LOW_B+PIT_OUT[1:-1])

OUTER = ccw(S((139,418),(160,413.5),(180,404.5),(200,392),(218,378),(236,360),(251,340),(262,320),(270,300),(275,267),
              (279,238),(279,229),(262,219),(240,203),(212,187),(185,172),(160,156),(146,136),(140,116),(131,113),
              (105,112.5),(84,111.5),(4.6,207),(-36,254),(-31,270),(-28,293),(-10,309),(12,327),(34,352),(56,376),
              (76,396),(94,425),(104,425),(120,420)))

PLACE = dict(name="Kauffman Stadium", at=[-94.4804405, 39.051387], angle=0, group="sport", order=2,
             view=[6, 2, 5, 16.72, 50, 38], detail=150, replace=[], cut=convex_parts(PIT),
             clear=[OUTER],
             anchor=[72, 78, 45], area=OUTER)

NAVY = "31466f"
CONC = "d3c9b4"
TAN = "c7b99f"
PALE = "e2dccd"
WHITE = "f0f1ec"
STEEL = metal("d7dddd")
SHADE = "4b5257"
GREEN = "2c5e49"
WARN = clay("ad6f55")
DIRT = clay("c18a62")
GRASS = turf("5f9f52")
STRIPE = turf("6cae5c")
POOL = water("5fa9b3")
FALL = spray("d9eff0")


def strip(m, a, b, za, zb, paint):
    """A sloping surface between matching polylines, seen from above."""
    for i in range(len(a)-1):
        m.quad((*a[i],za[i]), (*a[i+1],za[i+1]), (*b[i+1],zb[i+1]), (*b[i],zb[i]), paint)


def curtain_wall(m, line, low, high, paint):
    """Vertical faces to the right of a walk along the line."""
    for i in range(len(line)-1):
        m.quad((*line[i],low[i]), (*line[i+1],low[i+1]), (*line[i+1],high[i+1]), (*line[i],high[i]), paint)


def mix(a, b, t): return [along(p, q, t) for p, q in zip(a, b)]
def mixz(a, b, t): return [p+(q-p)*t for p, q in zip(a, b)]


def tier(m, front, back, zf, zb, rows, aisles=2):
    """Stepped seating with concrete aisles. Each corner has its own height."""
    if not m.detail:
        strip(m, front, back, zf, zb, seats(NAVY))
        return
    for j in range(rows):
        a, b = mix(front, back, j/rows), mix(front, back, (j+1)/rows)
        low, top = mixz(zf, zb, j/rows), mixz(zf, zb, (j+1)/rows)
        curtain_wall(m, a, low, top, seats(NAVY))
        strip(m, a, b, top, top, seats(NAVY))
    lift = max((q-p)/rows for p, q in zip(zf, zb))+.06
    for i in range(len(front)-1):
        a, b, p, q = front[i], front[i+1], back[i], back[i+1]
        for k in range(aisles):
            t = k/aisles
            w, v = 1.15/max(3, hypot(b[0]-a[0], b[1]-a[1])), 1.15/max(3, hypot(q[0]-p[0], q[1]-p[1]))
            lo, hi = zf[i]+(zf[i+1]-zf[i])*t+lift, zb[i]+(zb[i+1]-zb[i])*t+lift
            m.quad((*along(a,b,t),lo), (*along(a,b,t+w),lo), (*along(p,q,t+v),hi), (*along(p,q,t),hi), CONC)


def clip(ring, nx, ny, d):
    out = []
    for p, q in edges(ring):
        u, v = p[0]*nx+p[1]*ny-d, q[0]*nx+q[1]*ny-d
        if u >= 0: out.append(p)
        if u*v < 0: out.append(along(p, q, u/(u-v)))
    return out


def field(m):
    z = H(260.45)
    m.cap(ccw(FIELD), z, WARN)
    for pen in (RF_PEN, LF_PEN):
        m.cap(ccw(pen), z+.02, GRASS)
    grass = ccw(S((92.5,262),(91.5,245),(98.5,237.5),(110,236),(150,240.5),(200,250.5),(206.5,254.5),(208.3,262),
                  (207.6,281),(203.2,304),(196.5,322),(184,336.5),(166,345),(150,349.5),(139,351.5),(116,352),(111,347.5),(99,302)))
    m.cap(grass, z+.05, GRASS)
    if m.detail:
        for k in range(-14, 24, 2):
            band = clip(clip(grass, .72, -.694, k*6), -.72, .694, -(k+1)*6)
            if len(band) > 2: m.cap(band, z+.085, STRIPE)
    turn, (hx, hy) = -.0314, S((102.9,248.8))[0]
    def at(u, v): return hx+u*cos(turn)-v*sin(turn), hy+u*sin(turn)+v*cos(turn)
    # Skinned infield arc of 95 ft, centred on the mound.
    arc = []
    for i in range(25):
        t = -.255+(pi/2+.51)*i/24
        arc.append(at(max(-1.2, 13.04+28.96*cos(t)), max(-1.2, 13.04+28.96*sin(t))))
    m.cap(ccw([at(-1.2,-1.2)]+arc), z+.13, DIRT)
    m.cap([at(1.2,1.2),at(24.5,1.2),at(26.1,3.7),at(26.1,26.1),at(3.7,26.1),at(1.2,24.5)], z+.17, GRASS)
    m.cap(circle(*at(0,0), 3.96, 20), z+.2, DIRT)
    m.column(*at(13.04,13.04), z+.17, 2.75, .25, DIRT, 16, 1.6)
    for u, v in ((0,0),(27.4,0),(27.4,27.4),(0,27.4)):
        m.box(*at(u,v), z+.2, .7, .7, .13, "fffaf0", turn)
    for end in ((100.3,0),(0,100.3)):
        p, q = at(*[c*.03 for c in end]), at(*end)
        n = (.14 if end[1] else 0, .14 if end[0] else 0)
        m.quad((p[0]-n[0],p[1]-n[1],z+.23), (q[0]-n[0],q[1]-n[1],z+.23), (q[0]+n[0],q[1]+n[1],z+.23), (p[0]+n[0],p[1]+n[1],z+.23), "fffaf0") if end[0] else \
            m.quad((p[0]+n[0],p[1],z+.23), (q[0]+n[0],q[1],z+.23), (q[0]-n[0],q[1],z+.23), (p[0]-n[0],p[1],z+.23), "fffaf0")
        m.column(*q, z, .16, 14, "e9c33e", 6)
    for a, b in zip(FENCE, FENCE[1:]):
        m.wall(b, a).box(hypot(b[0]-a[0], b[1]-a[1])/2, z, hypot(b[0]-a[0], b[1]-a[1])+.2, .45, 2.6, GREEN, -.2)


def outfield(m):
    base = H(260.45)
    # Bleachers and drink rails directly behind the fence.
    rail_l = S((186.5,345.5),(168,354.3),(151.5,359.8),(142,362))
    fence_l = [FENCE[5], FENCE[6], FENCE[7], FENCE[8]]
    rail_r = S((217.6,280),(213.3,307),(208.3,321.5),(203,331.5))
    fence_r = [FENCE[1], FENCE[2], FENCE[3], FENCE[4]]
    for near, far in ((fence_l[::-1], rail_l[::-1]), (fence_r[::-1], rail_r[::-1])):
        n = len(near)
        tier(m, near, far, [base+2.5]*n, [H(265.4)]*n, 4, 2)
        curtain_wall(m, far[::-1], [base]*n, [H(265.4)]*n, CONC)
    # Upper pools spill over a rock ledge into a lower basin.
    left = [S((142.5,366.5),(152.5,364.5),(169.5,359),(188.5,350)), S((143.5,374.5),(153,373),(171,367.5),(190,359))]
    right = [S((206.5,333.5),(212,323),(217.5,308),(221.5,284)), S((216,335.5),(221.5,334.5),(231,311),(235,287.8))]
    for (lip, back), rail in ((left, rail_l[::-1]), (right, rail_r[::-1])):
        n = len(lip)
        strip(m, rail, lip, [H(262.8)]*n, [H(262.8)]*n, POOL)
        curtain_wall(m, lip, [H(262.8)]*n, [H(266.9)]*n, "82959a")
        strip(m, lip, back, [H(267.1)]*n, [H(267.1)]*n, POOL)
        curtain_wall(m, back, [H(267.1)]*n, [H(271.2)]*n, "a49f92")
        for i in range(n-1):
            w = m.wall(lip[i], lip[i+1])
            count = max(1, round(w.length/6))
            for k in range(count):
                s = w.length*(k+.5)/count
                w.panel(s, H(262.8), w.length/count*.72, 4.35, FALL, .25)
                x, y = along(along(lip[i], lip[i+1], (k+.5)/count), along(back[i], back[i+1], (k+.5)/count), .45)
                m.column(x, y, H(267.1), .2, 4.6 if k%2 else 6, FALL, 5, .55, cap=False)
    # A floor and side walls close the pit behind the fence, then shelves meet the concourse.
    back = PIT_OUT
    n = len(back)
    m.cap(ccw(back+S((214,268),(212.4,279.5),(207.8,305.5),(204.2,319),(199,330.5),(185,342.2),(166.6,349.9),(150.4,355),
                     (140.3,356.8),(116.5,357.5))), H(260.42), CONC)
    curtain_wall(m, back, [base]*n, [H(271.35)]*n, CONC)
    for a, b in (((142,356.8),(143.5,380)), ((236.3,279.5),(213,279.5))):
        a, b = S(a, b)
        m.quad((*a,base), (*b,base), (*b,H(271.2 if a[0] < 50 else 266.2)), (*a,H(267.1)), CONC)
        m.quad((*b,base), (*a,base), (*a,H(267.1)), (*b,H(271.2 if a[0] < 50 else 266.2)), CONC)
    for ring in (S((143.5,374.5),(143,380),(150,378),(170,373.5),(187,365),(197,355.5),(190,359),(171,367.5),(153,373)),
                 S((216,335.5),(219,336.5),(222,335.5),(231.5,311),(235.6,288),(235,287.8),(231,311),(221.5,334.5)),
                 S((222.3,279.5),(236.3,279.5),(235.6,288),(235,287.8),(221.5,284))):
        m.cap(ccw(ring), H(271.2), CONC)
    a, b = S((221.5,284),(235,287.8))
    m.quad((*b,H(262.8)), (*a,H(262.8)), (*a,H(271.2)), (*b,H(271.2)), "a49f92")
    # Dark green batter's eye steps up to the video board.
    eye = S((199,330.5),(203,331.5),(206.5,333.5),(216,335.5),(219,336.5),(197,355.5),(190,359),(188.5,350),(186.5,345.5),(185,342.2))
    m.prism(ccw(eye), base, H(265.2), GREEN)
    ux, uy = -.716, .698
    def block(d, wide, deep, z, top, paint):
        cx, cy = S((206.6+.698*d, 344.5+.716*d))[0]
        m.box(cx, cy, z, wide, deep, top-z, paint, atan2(uy, ux))
    block(-5, 23, 5, H(265.2), H(268.3), GREEN)
    block(-1.5, 17, 4, H(265.2), H(271.9), GREEN)
    # Stands beside each bullpen.
    rf, rb = S((222.3,279.5),(223,270.5),(220.4,252.8)), S((236.3,279.5),(236.5,265),(234,247))
    lf, lb = S((113.5,365.5),(142,366.5)), S((109.5,378),(143.5,377.5))
    for f, b, z, t in ((rf, rb, 266, 271), (lf, lb, 265.6, 269.3)):
        n = len(f)
        curtain_wall(m, f, [base]*n, [H(z)]*n, GREEN)
        tier(m, f, b, [H(z)]*n, [H(t)]*n, 8, 3)
    f, b = S((212,253.5),(220.4,252.8)), S((234,247),(234,247))
    m.tri((*b[0],H(271)), (*f[0],H(262)), (*f[1],H(266)), seats(NAVY))
    m.quad((*f[0],base), (*f[1],base), (*f[1],H(266)), (*f[0],H(262)), GREEN)
    f = S((115.5,358),(113.5,365.5),(109.5,378),(108,381))
    m.quad((*f[0],H(262)), (*f[1],H(265.6)), (*f[2],H(269.3)), (*f[3],H(270.8)), seats(NAVY))
    m.quad((*f[0],base), (*f[1],base), (*f[1],H(265.6)), (*f[0],H(262)), GREEN)


def board(m):
    """Crown-topped video board. The screen stays blank."""
    mid = S((206.6,344.5))[0]
    ux, uy = -.716, .698
    a = (mid[0]-ux*12.95, mid[1]-uy*12.95)
    b = (mid[0]+ux*12.95, mid[1]+uy*12.95)
    w = m.wall(b, a)          # right-hand side looks toward home plate
    L = w.length
    low, spring = H(272.7), H(304.7)
    outline = [(0,low+3.2), (L*.12,low+1.9), (L*.38,low+1), (L/2,low), (L*.62,low+1), (L*.88,low+1.9), (L,low+3.2)]
    crown = [(L,H(313))]
    for k in range(3):
        s1, s0 = L*(3-k)/3, L*(2-k)/3
        for t in (.12,.3,.5,.7,.88):
            crown.append((s1+(s0-s1)*t, H(307.2)+5.8*abs(2*t-1)**1.7))
        crown.append((s0, H(313)))
    ring = outline+crown
    from art import earcut, np
    idx = earcut.triangulate_float64(np.array(ring, dtype=float), np.array([len(ring)], dtype=np.uint32)).reshape(-1, 3)
    gold, dark = metal("a8965f"), "2c333b"
    for i, j, k in idx:
        p = [ring[q] for q in (i, j, k)]
        if (p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[1][1]-p[0][1])*(p[2][0]-p[0][0]) < 0: p = p[::-1]
        m.tri(*[w.pt(s, z, 1.5) for s, z in p], gold)
        m.tri(*[w.pt(s, z, -1.5) for s, z in p[::-1]], dark)
    for (s, z), (t, y) in edges(ring):
        m.quad(w.pt(s,z,-1.5), w.pt(t,y,-1.5), w.pt(t,y,1.5), w.pt(s,z,1.5), dark)
    screen = display("426f9c")
    w.panel(L/2, low+3.7, L-1, spring-low-3.7, screen, 1.62)
    shield = [(.5+(t-.5)*(L-1)/L, z+.5) for t, z in [(q/L, z) for q, z in outline]]
    for (t, z), (u, y) in zip(shield, shield[1:]):
        m.quad(w.pt(t*L,z,1.62), w.pt(u*L,y,1.62), w.pt(u*L,low+3.7,1.62), w.pt(t*L,low+3.7,1.62), screen)
    if m.detail: w.panel(L/2, spring, L-.8, .3, metal("c0ab6c"), 1.7)
    for k in range(4):
        x, y, z = w.pt(L*k/3, H(312.75), 0)
        m.dome(x, y, z, .85, .95, lit("f4d98c"), *((8, 3) if m.detail else (6, 2)))
    for s in (L*.25, L*.75):
        m.beam(w.pt(s, H(271), -2.6), w.pt(s, spring-3, -2.1), .5, metal("56635f"), 6)


def lamps(m, path, low, high, posts=(), foot=0):
    """A truss of field lights facing the diamond, to the right of the path."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        L = w.length
        w.box(L/2, high-.3, L, .9, .3, STEEL, -.5)
        if m.detail: w.box(L/2, low, L, .9, .35, STEEL, -.5)
        rows, count = 2, max(1, round(L/(2.2 if m.detail else 9)))
        step, room = L/count, (high-low-.65)/rows
        w.panel(L/2, low+.35, L, high-low-.65, "8a9698", -.2)
        m.quad(w.pt(L,low,-.7), w.pt(0,low,-.7), w.pt(0,high,-.7), w.pt(L,high,-.7), "9aa5a7")
        for j in range(rows):
            for k in range(count):
                w.panel(step*(k+.5), low+.35+room*(j+.16), step*.74, room*.68, lit("fff4d2"), .02)
        m.light(*w.xy(L/2, 2), low, 11, "ffefc7")
    for x, y in posts:
        m.column(x, y, foot, .62, low-foot, metal(WHITE), 8, .46)


def bowl(m):
    base = H(260.45)
    n = len(LOW_F)
    rise = [H(261.9)]*n
    zb = [H(z) for z in LOW_Z]
    curtain_wall(m, LOW_F, [base]*n, rise, GREEN)
    cross0, cross1 = mix(LOW_F, LOW_B, .6), mix(LOW_F, LOW_B, .66)
    z0 = mixz(rise, zb, .62)
    tier(m, LOW_F, cross0, rise, z0, 11, 2)
    strip(m, cross0, cross1, [z+.08 for z in z0], [z+.08 for z in z0], CONC)
    tier(m, cross1, LOW_B, z0, zb, 7, 2)
    # Dugout roofs project a little from the two foul-side walls.
    for a, b in (((150.5,234.6),(136,232.6)), ((131,232.2),(111,229.8)), ((85,258.5),(88,275)), ((88.5,279),(92.3,296))):
        a, b = S(a, b)
        w = m.wall(a, b)
        w.box(w.length/2, base, w.length, 2.4, 1.75, "3e4a5b", .4, "4c70a8")
    # Loge and club windows sit in shadow below the upper deck.
    under = LOW_B[2:15]
    lz = zb[2:15]
    for i in range(len(under)-1):
        w = m.wall(under[i], under[i+1])
        m.quad(w.pt(0,lz[i]), w.pt(w.length,lz[i+1]), w.pt(w.length,H(272)), w.pt(0,H(272)), CONC)
        w.panel(w.length/2, H(272), w.length, 3, curtain("45566a"), 0)
        w.panel(w.length/2, H(275), w.length, .9, PALE, .1)
        w.panel(w.length/2, H(275.9), w.length, 3.1, glass("34414f"), 0)
        if m.detail:
            for k in range(1, round(w.length/4.4)):
                w.panel(k*w.length/round(w.length/4.4), H(272), .3, 7, PALE, .12)
    # Upper deck, with a light fascia and a raking underside.
    n = len(UP_F)
    front, top = [H(279.2)]*n, [H(z) for z in UP_Z]
    f = [1 if i < 4 or i > 17 else .78 for i in range(n)]
    seat_b = [along(p, q, t) for p, q, t in zip(UP_F, UP_B, f)]
    curtain_wall(m, UP_F, [H(277.7)]*n, front, PALE)
    curtain_wall(m, UP_F, [z for z in front], [z+.45 for z in front], metal("a9b4bb"))
    tier(m, UP_F, seat_b, front, top, 16, 2)
    strip(m, seat_b, UP_B, top, top, CONC)
    strip(m, UP_F[::-1], UP_B[::-1], [H(277.7)]*n, [min(H(284), z-1.2) for z in top[::-1]], "a9a08e")
    # Back of the deck. Open concourse below a deep concrete band.
    for i in range(n-1):
        a, b = UP_B[i], UP_B[i+1]
        w = m.wall(b, a)
        roofed = 4 <= i < 17
        if roofed:
            w.panel(w.length/2, H(284), w.length, 13, SHADE, 0)
            w.box(w.length/2, H(296.6), w.length+.3, .6, 6.2, TAN, .1)
            if m.detail:
                for k in range(3):
                    w.box(w.length*(k+.5)/3, H(284), .7, .7, 12.7, CONC, .2)
        else:
            m.quad((*b,H(270)), (*a,H(270)), (*a,top[i]+1.1), (*b,top[i+1]+1.1), TAN)
            m.quad((*a,top[i]), (*b,top[i+1]), (*b,top[i+1]+1.1), (*a,top[i]+1.1), TAN)
    for i in (4, 17):      # end walls below the canopy
        a, b = seat_b[i], UP_B[i]
        q = [(*a,top[i]), (*b,top[i]), (*b,H(302.8)), (*a,H(303.6))]
        m.quad(*q, TAN); m.quad(*q[::-1], TAN)


def canopy(m):
    n = len(ROOF_F)
    zf, zb = [H(306)]*n, [H(303.2)]*n
    strip(m, ROOF_F, ROOF_B, zf, zb, standing_seam(WHITE))
    strip(m, ROOF_F[::-1], ROOF_B[::-1], [z-.8 for z in zf], [z-.5 for z in zb], "bfc3bf")
    curtain_wall(m, ROOF_F, [z-.8 for z in zf], zf, WHITE)
    curtain_wall(m, ROOF_B[::-1], [z-.5 for z in zb], zb, WHITE)
    for i in (0, n-1):
        q = [(*ROOF_F[i],zf[i]-.8), (*ROOF_B[i],zb[i]-.5), (*ROOF_B[i],zb[i]), (*ROOF_F[i],zf[i])]
        m.quad(*q, WHITE); m.quad(*q[::-1], WHITE)
    if m.detail:
        for i in range(n):
            m.beam((*ROOF_F[i],H(306.08)), (*ROOF_B[i],H(303.28)), .13, "cdd3d2", 4)
            if 0 < i < n-1:
                m.beam((*UP_B[i+4],H(296)), (*along(ROOF_F[i],ROOF_B[i],.35),H(304.1)), .3, STEEL, 4)
    lamps(m, BAR, H(306.6), H(309.7))
    for p, q in RAFTERS:
        m.beam((*p,H(306.4)), (*q,H(303)), .42, STEEL, 5)
        m.beam((*q,H(289)), (*q,H(303)), .42, STEEL, 5)
        if m.detail: m.beam((*along(q,p,.06),H(292)), (*along(q,p,.6),H(304.9)), .26, STEEL, 4)


def shell(m, ring, top, wall, cap, bays=0, sides=None):
    ring = ccw(ring)
    m.prism(ring, -1, top, wall, cap)
    if not m.detail: return
    for w in m.walls(ring):
        w.panel(w.length/2, top-.9, w.length, .9, PALE, .12)
        for i in range(1, round(w.length/5.5)):      # joints between precast panels
            w.panel(w.length*i/round(w.length/5.5), 0, .16, top-.9, "a5977f", .06)
        if bays and w.length > bays:
            k = round(w.length/bays)
            for i in range(k+1): w.box(w.length*i/k, 0, .28, .55, top-.9, PALE, .2)


def outside(m):
    roof = standing_seam("e6e7e1")
    shell(m, S((25.5,302.3),(28.8,309.8),(35,322.3),(43.8,337.3),(52.5,351),(61.3,357.3),(77.5,359.8),(67.5,349.8),
               (56.3,332.3),(47.5,318.5),(39.3,304.8)), H(285), TAN, "d8d4c8")
    shell(m, S((39.3,304.8),(25.5,302.3),(20.5,289.8),(19.3,282.3),(21.3,279.8),(20.5,254.8),(20.8,236.8),(27.5,237.3),
               (25.5,254.8),(27,272.3),(31.3,289.8)), H(291.4), TAN, roof)
    # Glazed southwest pavilion with a roof terrace set into its outer edge.
    arc = S((7.5,227.3),(8.8,214.8),(12.5,202.3),(20,187.3),(28.8,177.3),(40,167.3),(55,159.8),(67.5,156))
    inner = S((17,226),(18,216),(21.5,206),(28,194),(36,184),(46,174.5),(58,168),(70,164.5))
    rest = S((76.3,154.8),(86.3,168.5),(95,173.5),(80,178.5),(65,186),(51.3,196),(40.5,208.5),(32.5,222.3),(27.5,237.3),(20.8,236.8))
    m.prism(ccw(inner+S((68,156))+rest), H(284), H(291.9), PALE, roof)
    m.prism(ccw(arc+inner[::-1]), H(288.2), H(288.7), CONC, "c9b08f")
    skin = arc
    for i in range(len(skin)-1):
        w = m.wall(skin[i], skin[i+1])
        w.panel(w.length/2, -1, w.length, 5.2, glass("4a5a62"), 0)
        w.panel(w.length/2, 4.2, w.length, 1.2, PALE, .15)
        w.panel(w.length/2, 5.4, w.length, 11.4, curtain("596d78"), 0)
        w.box(w.length/2, H(287.3), w.length+.3, .8, 2.3, PALE, -.1)
        if m.detail:
            k = round(w.length/1.9)
            for j in range(k+1): w.panel(w.length*j/k, 5.4, .3, 11.4, "ccd0cb", .3)
            w.panel(w.length/2, 10.8, w.length, .5, PALE, .2)
    for a, b in ((rest[-1], arc[0]), (arc[-1], rest[0]), (rest[0], rest[1])):
        w = m.wall(a, b)
        w.panel(w.length/2, -1, w.length, H(291.9)+1, TAN, .02)
    shell(m, S((86.3,168.5),(110,164.8),(128.8,165.3),(132.5,162.3),(152.5,169.8),(155,180.5),(132.5,173.5),(112.5,171),(95,173.5)),
          H(291), TAN, roof)
    shell(m, S((152.5,169.8),(172.5,177.8),(187.5,186),(198.8,194.8),(202.5,198.5),(210,204.8),(200,207.3),(185,196),(172.5,188.5),(155,180.5)),
          H(285), TAN, "d8d4c8")
    if m.detail:           # doorways and rooftop plant
        for a, b in (((21.3,279.8),(20.5,254.8)), ((110,164.8),(128.8,165.3)), ((28.8,309.8),(35,322.3)), ((172.5,177.8),(187.5,186))):
            a, b = S(a, b)
            if a[0] < -90 and b[1] > a[1]: a, b = b, a
            w = m.wall(a, b)
            w.row(4, 0, 3.6, w.length/4*.7, glass("46565f"), 0, .12)
        for x, y, z in ((37,318,285),(47,334,285),(55,345,285),(178,185,285),(193,196,285),(140,169,291)):
            m.box(x-CX, y-CY, H(z), 3.2, 3.2, 1.5, "b9bdba", .5)


def ramp(m, x, y, top):
    """Freestanding helical ramp around an open well."""
    x, y = x-CX, y-CY
    r, q, turns = 14.6, 6.3, 3
    n = 28 if m.detail else 12
    rise = (top-1.2)/turns
    m.sides(circle(x,y,r-1.1,n), -1, circle(x,y,r-1.1,n), top-.6, "857e72")
    inner = circle(x,y,q,n)
    for a, b in edges(inner):
        m.quad((*b,-.5), (*a,-.5), (*a,top), (*b,top), "9b9384")
    m.cap(inner, .1, "6f6c66")
    for i in range(turns*n):
        a, b = tau*i/n, tau*(i+1)/n
        za, zb = rise*i/n, rise*(i+1)/n
        p, s = (x+r*cos(a),y+r*sin(a)), (x+r*cos(b),y+r*sin(b))
        m.quad((*p,za), (*s,zb), (*s,min(top,zb+1.75)), (*p,min(top,za+1.75)), CONC)
        if m.detail:
            u, v = (x+(r-1.1)*cos(a),y+(r-1.1)*sin(a)), (x+(r-1.1)*cos(b),y+(r-1.1)*sin(b))
            m.quad((*p,za+1.75), (*s,zb+1.75), (*v,zb+1.75), (*u,za+1.75), PALE)
    outer = circle(x,y,r,n)
    m.sides(outer, top-1.7, outer, top, CONC)
    m.cap(outer, top, "ddd6c6", [inner])


def shed(m, near, far, z, posts=1):
    """Thin entry or concourse canopy on slender posts."""
    ring = ccw(near+far[::-1])
    m.prism(ring, z-.45, z, WHITE, standing_seam("e4e7e4"), bottom=True)
    for a, b in list(zip(near, far))[::posts]:
        for t in (.18,.82) if m.detail else (.5,): m.column(*along(a,b,t), -.3, .24, z-.2, STEEL, 5 if m.detail else 3, cap=False)


def concourse(m):
    with m.drape():
        m.cap(OUTER, .12, pavers("cfc9bc"), [PIT])
    out = S((138.8,417.3),(160,412.8),(180,403.5),(200,391),(217.5,377.3),(235,359.8),(250,339.8),(261.3,319.8),(268.8,299.8),(273.8,267.3))
    ins = S((128,409.3),(150,405.3),(170,397.8),(188.8,386),(206.3,371),(221.3,354.8),(236.3,334.8),(248.8,312.3),(256.3,292.3),(263.8,261))
    shed(m, ins, out, H(276))
    for i in range(len(out)-1):       # concession fronts under the ring canopy
        a, b = along(ins[i],out[i],.62), along(ins[i+1],out[i+1],.62)
        w = m.wall(a, b)
        w.box(w.length/2, .2, w.length*.86, 4.2, 3.5, TAN, -1.2)
        if m.detail: w.row(4, 1.3, 1.7, w.length*.13, glass("4d5e68"), w.length*.1, .95)
    shed(m, S((95,423.5),(88,407),(80,394.8)), S((102.5,423.5),(97,408),(90,398.5)), 5)
    shed(m, S((-18.8,291.8),(-21.3,267.3),(-20,241)), S((-26.3,291),(-29.3,267.3),(-26,240)), 5)
    shed(m, S((247.5,217),(259,227.8),(277.5,236)), S((249.5,214.8),(262.5,223),(277.5,229.8)), 5)
    shed(m, S((88,130),(100,125),(112,122.7),(128,122.7),(137,126)), S((84,126),(92,118.5),(105,114.5),(131,114.5),(139,118)), 5)
    # Left-field hall and right-field restaurant blocks.
    shell(m, S((92.5,382.5),(90,392.3),(121.3,399.8),(151.3,394.8),(146,384.3)), H(277.6), PALE, "e6e2d6")
    shell(m, S((109.5,378),(108.5,383),(146,384.3),(143.7,377.9)), H(275), PALE, "d5cfc0")
    a, b = S((109.7,378),(143.5,377.8))
    w = m.wall(a, b)
    w.panel(w.length/2, .3, w.length*.94, 3, curtain("4c6780"), .15)
    shell(m, S((152,381),(154,391.3),(188,378),(183,370.8)), H(276.4), TAN, "bfc4c2")
    m.column(*S((172.5,372.8))[0], 0, 6.6, H(277.2), PALE, 18, cap="cfd2cb")
    shell(m, S((236.6,302.3),(243,300),(243.8,281),(252.3,279.8),(252.6,273.5),(238,273.5)), H(275.2), TAN, "c9c9c2")
    shell(m, S((238,273.5),(252.5,273.5),(255,257.3),(250,241),(236,246.5),(238.2,256)), H(279.4), PALE, "ece9df")
    shell(m, S((236,246.5),(250,241),(245,226),(237,228.5)), H(275.3), PALE, "dcd8cc")
    a, b = S((238.2,256.4),(238,273.2))
    w = m.wall(b, a)
    w.panel(w.length/2, .4, w.length, 3.6, curtain("4c6780"), .15)
    w.panel(w.length/2, 4.6, w.length, 2.8, display("3f6696"), .2)


def build(m):
    field(m)
    outfield(m)
    bowl(m)
    canopy(m)
    outside(m)
    ramp(m, 9.5, 247.5, H(284.5))
    ramp(m, 95, 155.5, H(283.2))
    concourse(m)
    board(m)
    one = S((206.3,361),(198,365.2),(188.5,370.3),(179.5,374.8),(170.5,378.2))
    two = S((237.5,306),(234.5,316),(230.8,325.3),(226.5,334),(221.3,342.3))
    lamps(m, two[::-1], H(313.2), H(316.1), [two[0],two[2],two[4]], 0)
    lamps(m, one[::-1], H(313.2), H(316.1), [one[0],one[2],one[4]], 0)
    for x, y in S((243,306),(245,303),(247,300)):     # three plain poles beside the right-field pools
        m.column(x, y, 0, .12, 12, "f3f1e8", 6 if m.detail else 4, .07)
        if m.detail: m.quad((x,y,11.6), (x+2.6,y+.5,11.5), (x+2.6,y+.5,9.9), (x,y,10), "8fa9c6")
