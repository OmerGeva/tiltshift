"""The Executive Residence and its gardens, colonnades and wings in 2023."""
from math import pi, sin, cos
from art import (rectangle, washed, floodlit, warm, lit,
                 ashlar, standing_seam, pavers, water, spray)
from details import flag, hip

PLACE = dict(
    name='The White House',
    at=[-77.03655829, 38.89766574],
    angle=0,
    group='civic',
    order=2,
    detail=108,
    replace=[[-10.21, -6.2, 4, 4]],
    clear=[[0, 2, 52, 27], [-87, -20, 45, 30], [79, -10, 25, 40]],
    view=[0, -2.2, 8.5, 19.38, 69, -7],
)

# The reference datum sits above the South Lawn but below the north drive.
# 168 by 85½ feet, 60 feet up to the south parapet, 70 to the roof.
south, north = -11.03, 15.03
state, truman, architrave, coping = 2.92, 8.94, 14.42, 16.04
stone = washed("fff8ee")
white = floodlit("d9c7af")
shadow = washed("cbc8c1")
base = ashlar("eee8db")
slate = standing_seam("788594")
deck = "c6c2bb"
iron = "293945"
panes = [warm("3b4c5d"), "304256", warm("394653"), "243347", "415466"]


def sash(w, s, z, width, h, glass, *, hood=None, door=False, fine=False):
    """Recess shade, white meeting rails, sill and projecting State Floor hood."""
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h, glass, .08)
        return
    w.panel(s, z-.08, width+.21, h+.22, "86888a", .06)
    w.panel(s, z, width, h, glass, .11)
    w.panel(s, z+h*.52, width, .106, stone, .16)
    if fine:
        for dx in (-width/6, width/6):
            w.panel(s+dx, z, .065, h, stone, .18)
        for k in (.25, .76):
            w.panel(s, z+h*k, width, .063, stone, .16)
        for dx in (-1, 1):
            w.panel(s+dx*(width/2+.13), z-.06, .18, h+.25, white, .18)
        w.box(s, z-.19, width+.63, .37, .17, white, .14)
    else:
        w.panel(s, z, .082, h, stone, .18)
        w.panel(s, z-.17, width+.34, .16, stone, .16)
    if door:
        w.panel(s, z, .13, h, white, .22)
        w.panel(s, z, width, .55, iron, .19)
    if hood is None:
        return
    b = z+h+.23
    w.box(s, b, width+.84, .52, .19, white, .18)
    if hood == "flat":
        return
    n = 2 if hood == "point" else 6
    for i in range(n):
        def at(j, rise, out):
            u = j/n
            return w.pt(s+(u-.5)*(width+.77), b+.18+rise*sin(pi*u), out)
        m.tri(w.pt(s, b+.18, .20), at(i+1, .59, .20), at(i, .59, .20), shadow)
        m.quad(at(i, .59, .32), at(i+1, .59, .32),
               at(i+1, .59, 0), at(i, .59, 0), white)
        m.wire(at(i, .59, .34), at(i+1, .59, .34), .093, white)


def ionic(m, x, y, z, angle=0):
    """Tapered, smooth shafts on square plinths. Paired scrolls face out."""
    if not m.detail:
        m.column(x, y, z, .61, architrave-z, white, 7, .51, False)
        return
    m.box(x, y, z, 1.52, 1.52, .35, stone, angle, bottom=False)
    m.column(x, y, z+.35, .71, .22, white, 10, .62, False)
    m.column(x, y, z+.57, .595, architrave-z-1.24, white, 10, .485, False)
    m.column(x, y, architrave-.67, .49, .42, stone, 10, .72, False)
    m.box(x, y, architrave-.25, 1.49, 1.49, .25, white, angle, top=False)
    for dx in (-.54, .54):
        a, b = x+dx*cos(angle), y+dx*sin(angle)
        m.beam((a+.61*sin(angle), b-.61*cos(angle), architrave-.39),
               (a-.61*sin(angle), b+.61*cos(angle), architrave-.39), .215, white, 6)


def rail(w, z, h=.95, dark=False):
    """Stone uprights under a continuous coping, or the iron balcony rail."""
    m = w.model
    paint = iron if dark else stone
    n = max(1, round(w.length/(.30 if dark else .40)))
    def line(x, y, b, t, r):
        m.wire(w.pt(x, b), w.pt(y, t), r, paint)
    line(0, w.length, z+h, z+h, .063 if dark else .122)
    line(0, w.length, z+.115, z+.115, .041 if dark else .107)
    if m.detail:
        for j in range(n):
            x = w.length*j/n
            line(x, x, z+.08, z+h, .034 if dark else .09)


def residence(m):
    plan = rectangle(0, 2, 51.2, north-south)
    m.prism(plan, -3, state, base, False)
    m.prism(plan, state, architrave, stone, False)
    for z, top, d, paint in [(2.49, state, .31, white), (architrave, 14.79, .43, white),
                              (14.79, 15.53, .30, stone), (15.53, coping, .78, white)]:
        m.box(0, 2, z, 51.2+2*d, north-south+2*d, top-z, paint, top=deck if top==coping else None)
    for i, w in enumerate(m.walls(plan)):
        c = w.length/2
        n, spacing = (11, 4.5) if i%2 == 0 else (7, 3.56)
        for j in range(n):
            offset = j-n//2
            s = c+spacing*offset
            if i == 0 and abs(offset) < 2:
                continue  # the bow
            if i == 2 and offset == 0:
                # North entrance and a fanlight with a stone surround.
                w.arch(c, state, 3.05, 5.0, shadow, .14)
                w.arch(c, state, 2.60, 4.77, warm("31414c"), .19)
                if m.detail:
                    w.panel(c, state, 2.28, 3.34, "263241", .23)
                    w.panel(c, state+3.34, 2.60, .15, white, .26)
                    w.panel(c, state, .10, 3.34, "c2a45f", .27)
                    for k in range(1, 6):
                        a = pi*k/6
                        m.wire(w.pt(c, 6.35, .27), w.pt(c+1.3*cos(a), 6.35+1.3*sin(a), .27), .045, white)
            else:
                if i != 2 and (i == 0 or abs(offset) > 1):
                    sash(w, s, -.34, 1.64, 2.21, panes[(j+2*i)%5])
                sash(w, s, 3.63, 1.82, 3.53, panes[(j+i)%5], fine=True,
                     hood="round" if offset%2 else "point")
            sash(w, s, 9.66, 1.76, 3.14, panes[(j+3+i)%5], fine=True, hood="flat")
        if m.detail:
            if i != 2:
                for j in range(n+1):
                    s = c+spacing*(j-n/2)
                    if i == 0 and abs(s-c) < 8:
                        continue
                    w.box(s, state, .82, .27, architrave-state, stone, .065)
                    for b in (state, architrave-.4):
                        w.box(s, b, 1.04, .39, .4, white, .10)
            for j in range(2*n+1):
                s = .45+j*(w.length-.9)/(2*n)
                w.panel(s, 15.18, .29, .34, shadow, .36)

    # Open balustrade on all four sides, broken at the porticoes.
    for i, w in enumerate(m.walls(rectangle(0, 2, 52.10, 26.96))):
        limits = [(0, w.length)]
        if i%2 == 0:
            gap = 9.36 if i == 0 else 8.47
            limits = [(0, w.length/2-gap), (w.length/2+gap, w.length)]
        for a, b in limits:
            rail(m.wall(w.xy(a), w.xy(b)), coping, 1.01)
            if m.detail:
                count = round((b-a)/4.35)
                for j in range(count+1):
                    w.box(a+(b-a)*j/count, coping, .68, .57, 1.12, stone)


def roof(m):
    # Third floor set behind the parapet, with glazed rooms on the terraces.
    m.box(0, 2.2, coping, 44, 18.0, 2.95, stone, top=False, bottom=False)
    hip(m, 0, 2.2, 18.99, 44.44, 18.44, 1.31, slate, ridge=33)
    if m.detail:
        for i, w in enumerate(m.walls(rectangle(0, 2.2, 44, 18))):
            n = 17 if not i%2 else 7
            for j in range(n):
                s = (j+.5)*w.length/n
                if i == 0 and abs(s-22)<6:
                    continue
                w.panel(s, 16.66, 1.44, 1.89, panes[(j+3*i)%5], .085)
                w.panel(s, 16.66, .10, 1.89, white, .15)
        m.box(0, 2.2, 18.76, 44.51, 18.51, .24, white, top=False)
        m.box(0, 2.2, 20.24, 33.14, .22, .16, "a7afb0")
    # The bow of the Solarium is low enough for the roof to remain visible.
    bow = [(6.3*sin(a), -6.76-5.92*cos(a)) for a in [pi*(j/10-.5) for j in range(11)]]
    m.prism(bow, coping, 18.67, "657682", False if m.detail else slate)
    if m.detail:
        for a, b in zip(bow, bow[1:]):
            w = m.wall(a, b)
            w.panel(0, coping, .35, 2.75, white, .10)
            w.panel(w.length/2, 17.98, w.length, .10, stone, .09)
        m.prism(bow, 18.67, 18.90, white, slate)
    for x in (-16.5, -10.2, 10.2, 16.5):
        for y in (-2.7, 7.1):
            m.box(x, y, 19.32, 1.70, 1.24, 2.51, stone, top=False, bottom=False)
            m.box(x, y, 21.83, 1.97, 1.51, .35, white, top="777571", bottom=False)
            if m.detail:
                m.box(x, y, 21.39, 1.86, 1.39, .16, white)
                for d in (-.40, .40):
                    m.box(x+d, y, 22.18, .51, .72, .23, "99958b", top=iron, bottom=False)
    if m.detail:
        for x in (-5.10, 5.10):
            m.box(x, 2.2, 19.93, 5.68, 4.0, .65, stone, top=False)
            m.prism(rectangle(x,2.2,5.84,4.22), 20.58, 21.09, "586978",
                    "849aa3", roof=rectangle(x,2.2,5.14,3.52))
            for j in range(-2, 3):
                m.wire((x+1.01*j,.45,21.12), (x+1.01*j,3.95,21.12), .063, stone)
    flag(m, 0, 2.2, 20.29, 9.97, 1.33)
    if not m.detail:
        for k, paint in enumerate(("c14f48","fff2df","c14f48","fff2df","c14f48")):
            m.wall((0,2.2), (5.3,2.2)).panel(2.65, 27.35+.52*k, 5.3, .52, paint)
        m.wall((0,2.2), (5.3,2.2)).panel(1.06, 28.39, 2.12, 1.56, "324c78", .08)


def arc(r, angle):
    return (r*sin(angle), south-r*cos(angle))


def south_steps(m, side):
    """A matched pair of flights curves around the open arches of the podium."""
    n = 22 if m.detail else 5
    def step(r, t, z):
        return (*arc(r, side*(1.21-.85*t)), z)
    def level(t):
        return state-4.08*t
    for j in range(n):
        u, v = j/n, (j+1)/n
        a, b = level(u), level(v)
        m.quad(step(8.88,u,a), step(11.93,u,a), step(11.93,v,a), step(8.88,v,a), deck)
        m.quad(step(8.88,v,a), step(11.93,v,a), step(11.93,v,b), step(8.88,v,b), stone)
    for r in (9.18, 11.93):
        q = 10 if m.detail else 4
        for j in range(q):
            u, v = j/q, (j+1)/q
            a, b = level(u), level(v)
            m.quad(step(r,u,-2), step(r,v,-2), step(r,v,b+.24), step(r,u,a+.24), base)
            m.quad(step(r-.14,u,a+.24), step(r-.14,v,b+.24),
                   step(r+.14,v,b+.24), step(r+.14,u,a+.24), stone)
            if m.detail:
                m.wire(step(r,u,a+1.05), step(r,v,b+1.05), .065, iron)
                m.wire(step(r,u,a+.22), step(r,u,a+1.05), .048, iron)
                t = (u+v)/2
                m.wire(step(r,t,level(t)+.22), step(r,t,level(t)+1.05), .043, iron)
        for t in (0,1):
            x, y = step(r,t,0)[:2]
            m.box(x, y, level(t)-.48, .49, .49, 1.58, stone)
    x, y = step(10.55, 1, 0)[:2]
    m.light(x, y, -.50, 4.4, "ffc67e")


def arcade(w):
    """An actual opening with a deep soffit and a raised keystone."""
    m, c, z = w.model, w.length/2, .69
    r = c-.60
    n = 8 if m.detail else 4
    for s in (.3, w.length-.3):
        w.box(s, -2.0, .60, 1.12, 4.43, base, -.56, top=False)
    for j in range(n):
        a, b = pi*j/n, pi*(j+1)/n
        def at(t, out):
            return w.pt(c-r*cos(t), z+r*sin(t), out)
        m.quad(at(a, 0), at(b, 0), w.pt(c-r*cos(b), 2.45), w.pt(c-r*cos(a), 2.45), base)
        m.quad(at(a, -1.12), at(b, -1.12), at(b, 0), at(a, 0), shadow)
    if m.detail:
        w.box(c, z+r-.06, .48, .28, .47, white, .045)


def south_portico(m):
    # Seven bays under the State Floor with the six freestanding Ionic
    # columns centered over the intermediate piers. The inner bow has doors.
    sweep = [pi*(j/7-.5) for j in range(8)]
    for a, b in zip(sweep, sweep[1:]):
        arcade(m.wall(arc(9.30, a), arc(9.30, b)))
    inner = [arc(5.71, a) for a in sweep]
    m.prism(inner, -2.2, architrave, stone, False)
    for i in range(1, 6):
        w = m.wall(inner[i], inner[i+1])
        for z, h in ((-.85, 2.94), (state+.09, 4.41), (truman+.11, 3.77)):
            sash(w, w.length/2, z, 1.64, h, panes[(2*i+round(z))%5], door=True, fine=True)

    n = 28 if m.detail else 14
    def ring(r):
        return [arc(r, pi*(j/n-.5)) for j in range(n+1)]
    for r, z, top, tint, cap in [
        (9.5,2.43,state,stone,deck), (8.15,truman-.39,truman,stone,deck),
        (9.45,architrave,14.79,white,False), (9.30,14.79,15.54,stone,False),
        (9.78,15.54,coping,white,deck)
    ]:
        m.prism(ring(r), z, top, tint, cap, bottom=True)
    for a in sweep[1:-1]:
        ionic(m, *arc(8.49, a), state, a)
    for r, z, h, dark in [(9.34, state, .87, False), (8.04, truman, 1.03, True),
                          (9.43, coping, 1.01, False)]:
        p = ring(r)
        for i, (a, b) in enumerate(zip(p, p[1:])):
            if z == state and (i < n/4 or i >= 3*n/4):
                continue
            rail(m.wall(a, b), z, h, dark)
    if m.detail:
        for a in sweep[1:-1]:
            m.box(*arc(9.42, a), coping, .57, .55, 1.12, stone, a, bottom=False)
    for side in (-1, 1):
        landing = [arc(r, side*a) for r, a in [(8.8,1.21), (11.93,1.21),
                                                (11.93,1.51), (8.8,1.51)]]
        m.prism(landing, 2.38, state, base, deck)
        rail(m.wall(landing[1], landing[2]), state, .92, True)
        south_steps(m, side)
    # Canvas canopy to the Diplomatic Reception Room at the foot of the steps.
    m.box(0, -23.18, 1.54, 2.24, 6.71, .32, "384d45")
    hip(m, 0, -23.18, 1.86, 2.24, 6.71, .37, "496255")
    for x in (-1.025, 1.025):
        for y in (-21.8, -26.42):
            m.column(x, y, -1.7, .083, 3.24, iron, 5, cap=False)
    m.light(0, -25.79, 1.21, 5, "ffd390")


def north_portico(m):
    # A bridge from the entrance to the raised carriage drive. The stairs
    # descend within the portico, leaving the cross-drive open at the front.
    m.box(0, 17.34, -1, 16.4, 4.62, 3.92, base, top=deck, bottom=False)
    m.box(0, 23.95, -1, 16.4, 8.60, 2.62, base, top="bcb8ae", bottom=False)
    n = 7 if m.detail else 3
    for j in range(n):
        m.box(0, 19.65+2.42*(j+.5)/n, 1.619, 13.24, 2.42/n,
              1.30*(1-j/n), stone, bottom=False)
    for side in (-1,1):
        # Splayed approach from each side of the drive.
        a, b = side*8.2, side*19.0
        m.quad((a,19.65,1.62), (a,28.25,1.62), (b,29.1,.20), (b,23.65,.20), "bcb8ae")
        m.quad((a,19.65,1.62), (b,23.65,.20), (b,23.65,-1), (a,19.65,-1), shadow)
        m.quad((a,28.25,1.62), (b,29.1,.20), (b,29.1,-1), (a,28.25,-1), shadow)
        m.box(side*7.39, 20.72, 1.62, 1.60, 2.14, 1.3, stone, bottom=False)
        for y, z in ((18.41,state), (21.03,state), (27.37,1.62)):
            ionic(m, side*7.09, y, z)
        ionic(m, side*2.45, 27.37, 1.62)
        m.tri((a,28.25,1.62), (b,29.1,.20), (a,32.45,.38), "bcb8ae")
    m.quad((-8.2,28.25,1.62), (8.2,28.25,1.62),
           (8.2,32.45,.38), (-8.2,32.45,.38), "bcb8ae")
    # Layered limestone cornice. A darker recessed tympanum throws the
    # white raking cornice into relief even when the facade is in shade.
    for z, h, width, tint in ((architrave,.37,16.87,white), (14.79,.74,16.55,stone),
                              (15.53,.51,17.41,white)):
        m.box(0, 21.86, z, width, 13.66+(width-16.55)*.72, h, tint)
    for side in (-1,1):
        x = side*8.76
        m.quad((x,14.86,16.21), (x,29.27,16.21), (0,29.27,19.15), (0,14.86,19.15), slate)
        m.quad((x,29.27,15.87), (x,29.27,16.21), (0,29.27,19.15), (0,29.27,18.81), white)
        m.quad((x,14.86,15.87), (x,14.86,16.21), (x,29.27,16.21), (x,29.27,15.87), white)
        if m.detail:
            m.wire((x,29.26,15.90), (0,29.26,18.84), .117, stone)
    m.tri((-8.76,14.86,16.21), (0,14.86,19.15), (8.76,14.86,16.21), slate)
    m.tri((-8.60,28.91,15.97), (0,28.91,19.01), (8.60,28.91,15.97), shadow)
    if m.detail:
        for x in (-6.91,-2.39,2.39,6.91):
            m.box(x, north, state, .98, .53, architrave-state, stone)
        for j in range(27):
            m.box((j-13)*.61, 28.76, 15.30, .26, .25, .23, stone, top=False)
        # Suspended iron lantern with luminous panes.
        m.wire((0,23.61,14.42), (0,23.61,8.71), .048, iron)
        m.column(0, 23.61, 7.21, .38, 1.04, lit("ffe0a0"), 8, .50)
        m.column(0, 23.61, 8.25, .59, .53, iron, 8, .095)
        m.column(0, 23.61, 6.89, .10, .32, iron, 8, .42)
        for a in [pi*j/4 for j in range(8)]:
            m.wire((.38*sin(a),23.61+.38*cos(a),7.21),
                   (.51*sin(a),23.61+.51*cos(a),8.25), .033, iron)
    m.light(0, 23.61, 7.66, 9, "ffce87", True)


def colonnades(m):
    # Glazed return on the north, open garden walk on the south.
    for sign, length in [(-1, 38.60), (1, 34.80)]:
        x, start = sign*(25.60+length/2), sign*25.60
        m.box(x, -1.86, -2.8, length, 10.74, 2.63, shadow, top=deck, bottom=False)
        m.box(x, .38, -.17, length, 6.26, 4.02, stone, top=False, bottom=False)
        m.box(x, -1.86, 3.85, length, 10.99, .71, stone, top=False)
        m.box(x, -1.86, 4.56, length, 11.36, .16, stone, top=deck, bottom=False)
        n = round(length/3.20)
        for j in range(n):
            u = start+sign*(j+.5)*length/n
            m.column(u, -6.68, -.17, .259, 4.02, stone, 7 if m.detail else 5, .205, False)
            if m.detail:
                m.box(u, -6.68, 3.62, .65, .65, .23, white, top=False)
                m.box(u, -6.68, -.17, .68, .68, .28, white, bottom=False)
        for a, y in [(1,-2.75), (-1,3.51)]:
            wall = m.wall((x-a*length/2,y), (x+a*length/2,y))
            for j in range(n):
                s = (j+.5)*length/n
                sash(wall, s, .18, 1.88, 3.11, panes[j%5])
            if m.detail:
                guard = m.wall((x-a*length/2,y-4.11 if a>0 else y),
                               (x+a*length/2,y-4.11 if a>0 else y))
                rail(guard, 4.72, .80)
        if m.detail:
            for dx in (-.25,0,.25):
                m.box(x+length*dx, 0, 4.72, 5.91, 2.44, .42, stone, top="7c909e", bottom=False)


def wing(m, x, y, width, depth, bottom, top, rows=2, sides=(0,1,2,3), spacing=3.86):
    """Simple steel sash windows and a projecting eaves course."""
    m.box(x, y, bottom-2.7, width, depth, top-bottom+2.26, stone, top=False, bottom=False)
    m.box(x, y, top-.44, width+.55, depth+.55, .44, stone, top=slate)
    h = (top-bottom-.55)/rows
    for i, w in enumerate(m.walls(rectangle(x,y,width,depth))):
        if i not in sides:
            continue
        n = round(w.length/spacing)
        for j in range(n):
            for k in range(rows):
                s = (j+.50)*w.length/n
                z = bottom+h*(k+.21)
                sash(w, s, z, 1.68, .62*h, panes[(j+i+k)%5])


def west_wing(m):
    # Main office block, the low extension along the Rose Garden and the
    # oval projecting from the southeastern corner of the 2023 West Wing.
    wing(m, -94.05, -20.84, 31.50, 30.60, -1.56, 7.12)
    wing(m, -71.25, -20.23, 14.10, 29.34, -1.10, 4.98, 1, (1,2))
    wing(m, -70.5, -1.02, 12.60, 9.08, -.55, 4.84, 1, (2,3))
    m.box(-94.05, -20.84, 7.12, 26.32, 23.54, .48, stone, top=slate, bottom=False)
    m.box(-114.39, -23.94, -4.30, 9.18, 5.1, 6.7, stone, top=slate, bottom=False)
    oval = [(-74.37+5.85*sin(a), -32.04-4.68*cos(a))
            for a in [pi*(j/12-.5) for j in range(13)]]
    m.prism(oval, -3.20, 5.09, stone, slate)
    for j in (1,4,7,10):
        w = m.wall(oval[j], oval[j+1])
        sash(w, w.length/2, -.40, 1.28, 3.98, panes[j%5])
    # Sheltered arrival at the head of the short loop drive.
    for x in (-97.95,-89.92):
        for y in (-3.31,.04):
            m.column(x, y, -1.75, .30, 5.27, stone, 7, .26, False)
    m.box(-93.94, -2.43, 3.52, 9.52, 6.24, .67, stone, top=slate)
    if m.detail:
        for j in (-1,0,1):
            m.box(-94.05+7.61*j, -20.84, 7.60, 5.10, 13.21, .43, stone, top="a9afb4", bottom=False)
            m.box(-94.05+7.61*j, -20.84, 8.03, 4.34, 10.81, .12, "727f88", bottom=False)
        for a, b in zip(oval, oval[1:]):
            w = m.wall(a,b)
            w.panel(w.length/2, 4.32, w.length, .59, white, .09)
    m.light(-93.94, -2.30, 3, 6, "ffd49b")


def east_wing(m):
    # The pre-demolition East Wing, with the visitor entrance and end pavilions.
    wing(m, 76.26, -9.69, 19.12, 41.72, -2.02, 7.81, sides=(0,2,3))
    wing(m, 63.56, -4.74, 6.28, 17.44, -1.55, 5.53, 1, (0,2))
    wing(m, 89.01, -9.67, 6.38, 34.50, -2.64, 5.71, sides=(0,1,2))
    m.box(76.26, -9.69, 7.81, 15.18, 37.4, .51, stone, top=slate, bottom=False)
    for y in (-22.81, 3.47):
        m.box(89.16, y, 5.71, 6.14, 8.11, 1.31, stone, top=slate, bottom=False)
        if m.detail:
            m.box(76.26, y, 8.32, 10.85, 6.58, .4, stone, top="a9afb4", bottom=False)
    if m.detail:
        for i in range(9):
            m.box(92.29, -9.67+(i-4)*2.05, -3.36, .59, .57, 8.62, stone)
        for j in range(10):
            m.wall((85.82,-26.94), (85.82,7.40)).panel(1.72+3.43*j,5.90,1.45,1.18,panes[j%5])
    m.light(90.77, 9.68, .80, 7, "ffd49b")


def fountain(m, y, radius):
    """A low stone rim, contrasting flower bed, water and white spray."""
    n = 18 if m.detail else 12
    m.column(0, y, -.14, radius+1.65, .47, "457247", n, cap="bd5c61")
    m.column(0, y, .33, radius+.41, .28, "e6ddcc", n)
    m.column(0, y, .61, radius, .04, water("6eb3be"), n)
    m.column(0, y, .65, 1.27, 2.76, spray("d5f6fb"), 7, .26)
    m.light(0, y, 1.45, 7, "b7dbff")


def gardens(m):
    with m.drape():
        # The survey leaves the covered landing open between two tapered paths.
        m.cap([(0,-26.37),(2,-26.37),(2,-21.54),(6.37,-19.36),(6.37,-12.64),
               (-6.37,-12.64),(-6.37,-19.36),(-2,-21.54),(-2,-26.37)], .24, pavers("c8bfb0"))
        for sign in (-1, 1):
            # The two established magnolias and the flowering borders
            # soften the ends of the house without covering the entrance.
            m.tree(sign*22.35, -18.10, .06, 10.7 if sign>0 else 11.8, "Magnolia")
            m.tree(sign*26.95, -17.66, .05, 5.4, "dogwood")
            for j in range(8):
                x = sign*(11.31+1.94*j)
                m.tree(x, -14.54, -.51, 2.04+.21*(j%3))
                if j > 1:
                    m.tree(sign*(9.9+1.94*j), 17.85, -.29, 2.52+.20*(j%2))
            for x, y, w, h in [(18.27,-14.43,15,1.02), (18.92,17.92,11.54,1.4)]:
                m.box(sign*x, y, -.16, w, 1.43, h, "386947", bottom=False)
                m.box(sign*x, y-1.16 if y<0 else y+1.16, -.15, w-.6, .92, .64,
                      "578342", top="c65757", bottom=False)
            for x in (13, 23):
                m.light(sign*x, -13.12, 1.15, 6, "ffd998")
                m.light(sign*x, 16.19, 1.24, 6, "ffd998")
            # Clipped box and seasonal color on either side of open lawns.
            x = -47.10 if sign < 0 else 44.13
            w = 27.36 if sign < 0 else 23.25
            for a in (-1,1):
                y = -20.33+8.54*a
                m.box(x, y, -.16, w, 1.37, .95, "376843", bottom=False)
                m.box(x, y-1.36*a, -.11, w-1.51, 1.46, .56, "638445",
                      top="e4ceac" if sign<0 else "cd6f65", bottom=False)
                for j in range(5):
                    m.tree(x+(j-2)*w/5.1, y-a*1.35, .12, 3.64, "crabapple")
                m.box(x+a*(w/2-.54), -20.33, -.14, 1.08, 15.73, .82, "477542", bottom=False)
            for x, y, h in [(28,45,10), (33,53,14), (19,76,13), (29,82,10),
                            (48,-63,15), (43,-88,12), (54,-98,16), (35,-116,13)]:
                m.tree(sign*x, y, .08, h, "elm")
        fountain(m, 65, 9.0)
        fountain(m, -122, 9.0)


def build(m):
    residence(m)
    roof(m)
    south_portico(m)
    north_portico(m)
    colonnades(m)
    west_wing(m)
    east_wing(m)
    gardens(m)
    # Illustrative planting, clear of surveyed paths and road beds.
    with m.drape():
        for x,y,h in [
            (53, 88, 13), (-99, -86, 17), (90, 78, 15), (87, 45, 9), (108, -80, 10), (-75, -61, 13),
            (-59, 90, 8), (72, 32, 15), (-80, 64, 9), (70, -67, 14), (-102, -112, 9), (108, 76, 9),
            (-107, 70, 17), (57, -93, 12), (-77, 46, 16), (103, -59, 11), (-84, -77, 10), (-76, -95, 16),
            (109, 57, 14), (79, 63, 8), (-55, -113, 10), (-58, 31, 13), (94, 60, 10), (95, -81, 15),
            (-105, 26, 17), (85, 29, 16), (100, -104, 16), (-99, -69, 13), (-69, -116, 16), (109, 90, 8),
            (58, 25, 14), (61, -54, 17), (98, -122, 8), (55, -117, 12), (-84, 29, 14), (86, -92, 17),
            (-83, -110, 12), (70, 50, 15), (-58, -85, 10), (-107, 95, 16), (92, 96, 15), (44, 21, 9),
            (87, -112, 15), (108, 39, 13), (46, 59, 10), (-44, 80, 16), (-98, -99, 11), (91, -52, 11),
            (-48, 65, 14), (55, 73, 12), (92, -66, 13), (78, -55, 9), (-92, 84, 9), (82, -79, 12),
        ]:
            m.tree(x,y,.1,h,"Quercus")
