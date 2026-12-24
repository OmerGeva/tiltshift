"""The Cannon House Office Building, its paired colonnade and renewed court."""
from math import hypot, sin, cos, pi, tau
from art import ashlar, glass, warm, metal, standing_seam, circle, edges, leaf, water
from architecture import pillar, steps, mechanical
from details import flag

PLACE = dict(
    name='Cannon House Office Building',
    at=[-77.00694866, 38.88677643],
    angle=0,
    group='civic',
    order=95,
    detail=62,
    replace=[[5.59, 6.15, 4, 4]],
    view=[-2, 4.93, 13.5, 17.42, 55, 146],
)

marble = ashlar("e6e1d6")
base = ashlar("dcd6c9")
shade = ashlar("c9c2b4")
lime = ashlar("ddd2be")
trim = "efeade"
joint = "c4bdaf"
membrane = "c8ccca"
slate = standing_seam("5d6464")
frame = metal("4b5157")
dark = [glass("44525e"), glass("4d5a63"), glass("3e4b57")]
lamp = [warm("6b665c"), warm("5f6062")]

# Metres above the model origin. The street climbs about five metres from
# C Street to Independence Avenue.
COURT, BELT, ORDER, HEAD, ROOF, TOP = 2.65, 12.1, 12.6, 21.7, 24.3, 27.5

# Surveyed outline, reduced to the pavilions and long ranges.
PLAN = [(-42.3,-45.5),(-35.6,-69.4),(70.3,-69.6),(70.3,-46.7),(69.7,-46.7),
        (69.7,44.4),(71.7,44.4),(71.7,64.2),(69.7,64.2),(69.7,69.5),
        (46.9,69.5),(46.9,69.0),(-40.6,69.0),(-40.6,69.5),(-63.9,69.5),
        (-71.7,59.2),(-65.4,36.9),(-62.8,37.7),(-39.5,-44.5)]
SW, SOUTH, SE, EAST, NE, NORTH_E, NORTH, NORTH_W, CORNER, WEST_N, WEST = (
    0, 1, 2, 4, 6, 9, 11, 13, 14, 15, 17)
# The court reads counterclockwise here. Its walls use the reversed ring.
YARD = [(-31.3,14.5),(-14.7,-42.9),(-10.6,-46.3),(42.8,-46.7),(46.3,-42.5),
        (46.4,38.9),(42.7,42.7),(-9.9,42.9),(-11.4,40.7),(-29.4,16.8)]
# Openings behind the giant order: wall, centre from the middle, width, depth.
LOGGIAS = {NORTH:(0,86.4,3.3), NORTH_E:(0,7.4,1.7), NORTH_W:(0,7.4,1.7),
           CORNER:(0,7.4,1.7), WEST_N:(0,7.4,1.7), SW:(0,7.4,1.7),
           NE:(0,15.6,2.4)}


def inset(ring, d):
    """Offset a counterclockwise ring inward, keeping one corner per corner."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax,ay),(bx,by),(cx,cy) = ring[i-1], ring[i], ring[(i+1)%n]
        l1, l2 = hypot(bx-ax,by-ay), hypot(cx-bx,cy-by)
        ux,uy,vx,vy = (bx-ax)/l1,(by-ay)/l1,(cx-bx)/l2,(cy-by)/l2
        k = d/(1+ux*vx+uy*vy)
        out.append((bx-k*(uy+vy), by+k*(ux+vx)))
    return out


def annulus(m, outer, inner, z, paint, up=True):
    for (a,b),(c,d) in zip(edges(outer), edges(inner)):
        if up:
            m.quad((*a,z),(*b,z),(*d,z),(*c,z),paint)
        else:
            m.quad((*b,z),(*a,z),(*c,z),(*d,z),paint)


def band(m, ring, z, top, out, paint):
    """A mitred string course or cornice around every return."""
    edge = inset(ring, -out)
    m.sides(edge, z, edge, top, paint)
    annulus(m, edge, ring, top, paint)
    if m.detail:
        annulus(m, edge, ring, z, shade, False)


def pane(seed):
    """Scattered occupied rooms, identical at both levels of detail."""
    k = (seed*2654435761 >> 7) % 97
    return lamp[k%2] if k < 19 else dark[k%3]


def opening(w, s, z, width, h, paint, out=.1, arched=False):
    if w.model.detail:
        edge = .2
        if arched:
            w.arch(s, z-.05, width+2*edge, h+edge+.05, trim, out-.045, 7)
        else:
            w.panel(s, z-.05, width+2*edge, h+edge+.05, trim, out-.045)
        w.panel(s, z-.3, width+.65, .25, trim, out+.06)
    if arched:
        w.arch(s, z, width, h, paint, out, 7 if w.model.detail else 2)
    else:
        w.panel(s, z, width, h, paint, out)
    if w.model.detail:
        if width > 1.55:
            w.panel(s, z, .1, h-.05, trim, out+.045)
        w.panel(s, z+h*.56, width, .1, trim, out+.045)


def low_window(w, s, z, width, h, paint):
    """Small dark basement panes drop out at a distance. Lit ones stay."""
    if w.model.detail or paint in lamp:
        opening(w, s, z, width, h, paint)


def grade(x, y):
    """Approximate finished ground beside the walls."""
    return max(0, (y+66)*.037)


def range_bays(m, w, i, n, start=0, end=None, pilasters=False):
    """Low basement, arched first floor and two rows of office windows."""
    end = w.length if end is None else end
    step = (end-start)/n
    for j in range(n):
        s = start+(j+.5)*step
        k = i*131+j*7
        if grade(*w.xy(s)) < 3.2:
            low_window(w, s, 3.5, 1.45, 1.75, pane(k+1))
        opening(w, s, 7.1, 1.75, 3.65, pane(k+2), arched=True)
        opening(w, s, 13.7, 1.5, 2.75, pane(k+3))
        opening(w, s, 18.35, 1.5, 2.0, pane(k+4))
    if pilasters:
        for j in range(n+1):
            s = start+.55+(end-start-1.1)*j/n
            pilaster(w, s, .95)


def pilaster(w, s, width):
    if w.model.detail:
        w.box(s, ORDER, width, .5, HEAD-ORDER, trim, .12)
    else:
        w.panel(s, ORDER, width, HEAD-ORDER, trim, .3)


def order(m, w, s, out, r=.72):
    pillar(m, *w.xy(s, out), ORDER, HEAD-ORDER, r, marble, trim)


def pavilion(m, w, i, door=False):
    """A great arched window between two columns, framed by pilasters."""
    c = w.length/2
    deep = LOGGIAS[i][2]
    opening(w, c, 13.15, 3.7, 7.1, lamp[0], .08-deep, True)
    for sign in (-1,1):
        order(m, w, c+sign*2.72, -.62)
        if w.length > 16:
            s = c+sign*7.35
            opening(w, s, 13.7, 1.6, 3.3, pane(i*31+sign))
            opening(w, s, 7.1, 1.9, 3.75, pane(i*37+sign), arched=True)
            if m.detail:
                m.tri(w.pt(s-1.4,17.45,.32), w.pt(s+1.4,17.45,.32),
                      w.pt(s,18.35,.32), trim)
                w.box(s, 17.3, 2.8, .4, .18, trim, .15)
                w.panel(s, 19.3, 2.3, 1.3, trim, .07)
            for x in (4.7,10.1):
                pilaster(w, c+sign*x, 1.05)
    # Balcony over the entrance or central ground floor window.
    w.box(c, BELT-.15, 5.2, 1.1, .65, trim, .5)
    w.box(c, ORDER, 4.8, .25, .95, trim, .85)
    if door:
        w.panel(c, 6.7, 3.3, 4.7, trim, .07)
        w.panel(c, 6.7, 2.4, 3.1, "70463c", .13)
        w.panel(c, 9.95, 2.4, .95, lamp[0], .13)
    else:
        opening(w, c, 7.1, 1.9, 3.75, pane(i*41), arched=True)


def shell(m):
    m.sides(PLAN, -3.8, PLAN, BELT+.5, base)
    walls = m.walls(PLAN)
    # Notch the giant order into the body so its shadows are real.
    body = []
    for i,w in enumerate(walls):
        body.append(w.a)
        if i in LOGGIAS:
            off, width, deep = LOGGIAS[i]
            a, b = w.length/2+off-width/2, w.length/2+off+width/2
            body += [w.xy(a), w.xy(a,-deep), w.xy(b,-deep), w.xy(b)]
            m.quad(w.pt(a,ORDER),w.pt(b,ORDER),w.pt(b,ORDER,-deep),
                   w.pt(a,ORDER,-deep),shade)
            m.quad(w.pt(b,HEAD),w.pt(a,HEAD),w.pt(a,HEAD,-deep),
                   w.pt(b,HEAD,-deep),shade)
    m.sides(body, ORDER, body, HEAD, marble)
    m.sides(PLAN, HEAD, PLAN, ROOF, marble)
    band(m, PLAN, 6.05, 6.4, .16, trim)
    band(m, PLAN, BELT, ORDER, .3, trim)
    band(m, PLAN, 23.35, 24.0, .72, trim)
    if m.detail:
        band(m, PLAN, 22.35, 22.55, .14, trim)
        for w in walls:
            if w.length > 5:
                for j in range(4):
                    w.panel(w.length/2, 7.3+j*1.2, w.length, .09, joint, .035)
                n = round(w.length/1.82)
                for j in range(n):
                    w.panel((j+.5)*w.length/n, 23.02, .72, .33, trim, .3)
    # Parapet with openwork bays, flush above the cornice.
    a, b = inset(PLAN,.12), inset(PLAN,.68)
    m.sides(a, 24, a, 25.75, marble)
    annulus(m, a, b, 25.75, trim)
    m.sides(b[::-1], ROOF, b[::-1], 25.75, marble)
    if m.detail:
        for w in m.walls(a):
            if w.length < 5:
                continue
            n = max(1, round(w.length/5.8))
            step = w.length/n
            for j in range(n):
                s = (j+.5)*step
                w.panel(s, 24.55, 2.9, .82, "a9a498", .04)
                for k in range(4):
                    w.panel(s+(k-1.5)*.72, 24.55, .32, .82, trim, .085)
    m.cap(PLAN, ROOF, membrane, holes=[YARD[::-1]])
    return walls


def fronts(m, walls):
    north = walls[NORTH]
    deep = LOGGIAS[NORTH][2]
    step = LOGGIAS[NORTH][1]/16
    left = (north.length-LOGGIAS[NORTH][1])/2
    # Fifteen pairs here and two in each end pavilion make thirty-four.
    for j in range(16):
        s = left+(j+.5)*step
        opening(north, s, 7.1, 1.75, 3.65, pane(911+j*5), arched=True)
        opening(north, s, 13.4, 1.65, 3.0, pane(912+j*5), .1-deep)
        opening(north, s, 18.2, 1.65, 2.1, pane(913+j*5), .1-deep)
        if m.detail:
            north.box(s, ORDER, 2.6, .28, .95, trim, -.3)
        if j:
            for q in (-.86,.86):
                order(m, north, left+j*step+q, -.78)
    for i in (NORTH_E,NORTH_W,CORNER,WEST_N,SW):
        pavilion(m, walls[i], i, i in (NORTH_E,CORNER))
    w = walls[NE]
    c = w.length/2
    for k in (-1,0,1):
        s = c+k*5.1
        opening(w, s, 7.1, 1.75, 3.65, pane(701+k), arched=True)
        opening(w, s, 13.4, 1.65, 3.0, pane(711+k), .1-2.4)
        opening(w, s, 18.2, 1.65, 2.1, pane(721+k), .1-2.4)
    for q in (-6.7,-3.35,-1.75,1.75,3.35,6.7):
        order(m, w, c+q, -.78)
    range_bays(m, walls[SOUTH], 1, 22)
    range_bays(m, walls[SE], 2, 4)
    range_bays(m, walls[EAST], 4, 19)
    range_bays(m, walls[WEST], 7, 16, pilasters=True)

    # Raised terraces beside the corner stair and the First Street door.
    for i,s,width in ((NORTH_W,10.2,18.6),(WEST_N,13,18.6)):
        w = walls[i]
        w.box(s, 1.5, width, 4.2, 4.3, base, 2.1, top=shade)
        w.box(s, 5.8, width, .4, .8, trim, 4)
    w = walls[CORNER]
    c = w.length/2
    steps(w, c, 6.7, 8.8, 7.2, 2.8, marble, out=.3, rails=1, count=14, base=2)
    m.light(*w.xy(c,3), 9.6, 9, "ffdb9a")
    w = walls[NORTH_E]
    c = w.length/2
    steps(w, c, 6.7, 7, 3.4, 1.4, marble, out=.3, rails=.8, count=8, base=3)
    m.light(*w.xy(c,2.5), 9.6, 7, "ffdb9a")


def court_walls(m):
    ring = YARD[::-1]
    m.sides(ring, COURT-3, ring, ROOF+.1, lime)
    walls = m.walls(ring)
    for i,w in enumerate(walls):
        c = w.length/2
        w.box(c, 6.0, w.length, .3, .3, trim, .1)
        w.box(c, 11.95, w.length, .36, .4, trim, .13)
        w.box(c, 23.6, w.length+.3, .9, .6, trim, .3)
        if w.length < 4:
            if w.length > 3.5:
                for k,z in enumerate((7.2,13.5,18.3)):
                    opening(w, c, z, 1.5, 2.6, pane(i*53+k))
            continue
        hall = 25 < w.length < 32
        n = 7 if hall else round(w.length/4.75)
        for j in range(n):
            s = (j+.5)*w.length/n
            k = i*61+j*5+400
            low_window(w, s, 3.75, 1.35, 1.6, pane(k))
            opening(w, s, 7.1, 1.6, 3.4, pane(k+1), arched=True)
            if hall and 0 < j < 6:
                opening(w, s, 14.3, 1.9, 4.6, pane(k+2))
            else:
                opening(w, s, 13.5, 1.45, 2.7, pane(k+2))
                opening(w, s, 18.35, 1.45, 2.0, pane(k+3))
        if hall:
            # The terrace and its two stairs serve the former Caucus Room side.
            w.box(c, COURT-.5, 15, 5.6, 4.0, trim, 2.8, top=shade)
            w.panel(c, COURT, 10.5, 2.6, glass("4a5660"), 5.68)
            for sign in (-1,1):
                steps(w, c+sign*9.4, COURT+3.5, 3.4, 6.6, 3.4, marble, out=.2,
                      count=12, base=COURT-.5)
            m.light(*w.xy(c,7), COURT+2.2, 7, "ffd59a")


def roof(m):
    """The rebuilt fifth floor turns around three and a half sides."""
    z = ROOF
    edge = [(-61.5,69),(-32.6,-69),(69.7,-69),(69.7,69)]
    west, south, east = (m.wall(edge[i],edge[i+1]) for i in range(3))
    north = m.wall(edge[3], (-61.5,69))
    def ring(d, hip):
        r = inset(edge, d)
        return [west.xy(33+hip,-d), r[1], r[2], r[3], north.xy(110-hip,-d)]
    low, high = ring(2.1,0), ring(6.4,4.3)
    for (a,b),(c,d) in zip(zip(low,low[1:]), zip(high,high[1:])):
        m.quad((*a,z),(*b,z),(*d,TOP),(*c,TOP),membrane)
    back = inset(YARD, -1.15)
    inner = back[:8]
    top = high+inner[::-1]
    m.cap(top, TOP, membrane)
    # Hipped ends meet the lower roof around the rotunda.
    m.quad((*low[-1],z),(*inner[-1],z),(*inner[-1],TOP),(*high[-1],TOP),frame)
    m.quad((*inner[0],z),(*low[0],z),(*high[0],TOP),(*inner[0],TOP),frame)
    # Charcoal bays and pale fins on the court side.
    chain = inner[::-1]
    for i,(a,b) in enumerate(zip(chain,chain[1:])):
        w = m.wall(a,b)
        c = w.length/2
        w.panel(c, z, w.length, TOP-z, frame, 0)
        w.box(c, TOP-.12, w.length+.5, .8, .3, trim, .1)
        if w.length < 6:
            continue
        n = round(w.length/4.75)
        for j in range(n):
            s = (j+.5)*w.length/n
            for q in (-.83,.83):
                w.panel(s+q, z+.55, 1.5, 2.2, pane(i*83+j*3+600), .07)
            if m.detail:
                for q in (-1.72,1.72):
                    w.box(s+q, z+.3, .14, .4, 2.75, trim, .2)
    # Dark, shallow roof over the rotunda and hall. Only a small round
    # skylight shows outside; the coffered dome is entirely indoors.
    eave = [back[0],back[9],back[8],back[7],(-39.5,62.5),(-59,62.5),(-64.6,55.2),(-59.6,37.5)]
    eave = eave[::-1]
    area = sum(a[0]*b[1]-b[0]*a[1] for a,b in edges(eave))
    if area < 0:
        eave.reverse()
    cx = sum(p[0] for p in eave)/8
    cy = sum(p[1] for p in eave)/8
    crown = [(cx+(x-cx)*.62, cy+(y-cy)*.62) for x,y in eave]
    m.prism(eave, z, z+.6, frame, cap=False)
    m.prism(eave, z+.6, 26.7, slate, cap=slate, roof=crown)
    m.column(-54.2,54.2,25,2.7,2.0,trim,16)
    m.dome(-54.2,54.2,27,2.35,.75,glass("8aa5b0"),16,3)
    for x,y,w,d,h in ((52.5,55.5,9,6.5,2.2),(58.5,33,6,11,1.7),
                      (58.5,-41,7,8,2.0),(-17.5,-57.5,9,6,2.2)):
        mechanical(m, x, y, TOP, w, d, h, "777f82", "949b9c", vents=2)
    for x,y in ((49.3,43.5),(48.8,-47.8),(-15.5,-48.6)):
        m.box(x, y, TOP, 3.2, 3.2, 1.0, trim, pi/4)
    flag(m, -65.6, 62.7, ROOF, 12.2)


def garden(m):
    """The renewed court, reduced to its lawns, round plaza and fountain."""
    z = COURT
    stone, soil, lawn = "dcd8cd", "8b9468", leaf("7f9d66")
    m.cap(YARD, z, soil)
    walk = inset(YARD, 5.4)
    m.cap(walk, z+.16, stone)
    m.cap(inset(YARD, 7.6), z+.32, lawn)
    x, y = 4.8, 7.3
    n = 32 if m.detail else 14
    m.cap(circle(x,y,16.8,n), z+.48, stone)
    # Broad approach from the hall terrace.
    dx, dy = .782, -.624
    a, b = (-14.6,22.8), (x-8*dx,y-8*dy)
    u, v = 5*dy, -5*dx
    m.quad((a[0]+u,a[1]+v,z+.48),(b[0]+u,b[1]+v,z+.48),
           (b[0]-u,b[1]-v,z+.48),(a[0]-u,a[1]-v,z+.48),stone)
    # Walks sweep from the plaza to three corners.
    for p,q,r in (((14,-6),(20,-24),(37.5,-39)),((-5,-5),(-2,-24),(-9,-39)),
                  ((16,18),(27,24),(39,34.5))):
        path = []
        cuts = 7 if m.detail else 4
        for i in range(cuts+1):
            t = i/cuts
            path.append(tuple((1-t)**2*f+2*t*(1-t)*g+t*t*h for f,g,h in zip(p,q,r)))
        side = []
        for i,c in enumerate(path):
            e, f = path[max(0,i-1)], path[min(cuts,i+1)]
            l = hypot(f[0]-e[0],f[1]-e[1])
            nx, ny = (f[1]-e[1])/l*1.15, -(f[0]-e[0])/l*1.15
            side.append(((c[0]+nx,c[1]+ny,z+.48),(c[0]-nx,c[1]-ny,z+.48)))
        for (a1,b1),(a2,b2) in zip(side,side[1:]):
            m.quad(a1,a2,b2,b1,stone)
    # Four curved planters leave the approach open.
    for k in range(4):
        t0 = 2.468+tau*(k+1)/5-.47
        k0 = 5 if m.detail else 3
        arc = [t0+.94*i/k0 for i in range(k0+1)]
        bed = [(x+13.6*cos(t),y+13.6*sin(t)) for t in arc]
        bed += [(x+10.4*cos(t),y+10.4*sin(t)) for t in reversed(arc)]
        m.prism(bed, z+.4, z+1.45, trim, cap="7f9a5c")
        t = t0+.47
        m.tree(x+12*cos(t), y+12*sin(t), z+1.4, 4.2)
        m.light(x+15*cos(t), y+15*sin(t), z+2.4, 6, "ffd59a")
    m.column(x,y,z+.4,3.9,.62,trim,n//2)
    m.column(x,y,z+.92,3.2,.18,water("536b78"),n//2)


def build(m):
    walls = shell(m)
    fronts(m, walls)
    court_walls(m)
    roof(m)
    garden(m)
