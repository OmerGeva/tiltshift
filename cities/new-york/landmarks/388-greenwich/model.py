"""388 Greenwich Street, looking across the south frontage toward the Hudson."""
from art import glass, metal, rectangle, window

PLACE = dict(name="388 Greenwich Street (Citi Headquarters)", group="tower",
             at=[-74.01117, 40.72066], angle=-6.67, replace=[[0, 0, 12, 12]],
             anchor=[-4, 0, 174], detail=85, view=[0, 0, 84, 17.38, 58, 39])

STONE = "c59e86"
TRIM = "e2c2a6"
SILL = "956f60"
ROOF = "938d85"
STEEL = metal("b9c6c9")
DARK = metal("414d58")


def occupied(side, i, j):
    return (i*17 + j*31 + i*j*7 + side*19 + j*j*3) % 53 < 8


def offices(m, wall, side, bays, end=False):
    w = wall.length / bays
    for i in range(35):
        z = 9 + i*4.14
        if end and z > 83:
            break
        if z+3 > 150.8:
            break
        if m.detail:
            wall.panel(wall.length/2, z-.22, wall.length, .15, SILL, .08)
        else:
            wall.panel(wall.length/2, z+.45, wall.length-.9, 2.34, glass("484953"), .09)
        for j in range(bays):
            x = (j+.5)*w
            on = occupied(side, i, j)
            if m.detail or on:
                tint = window("77716b") if on else glass("464957")
                wall.panel(x, z+.45, w*.76, 2.34, tint, .16)
                if m.detail:
                    wall.panel(x, z+.45, .13, 2.34, TRIM, .23)
                    wall.panel(x, z+.27, w*.82, .18, TRIM, .24)
    for j in range(bays+1):
        x = j*w
        h = 85.4 if end else (154.95 if 4 < j < bays-4 else 150.7)
        if m.detail or j%4 == 0:
            wall.box(x, 0, .55 if j%4 else .87, .55, h, TRIM, .14)
        if j < bays:
            wall.panel(x+w/2, .3, w-.5, 7.8, glass("597583"), .1)
    for z in (8.4, 63, 84.7, 134, 149.8):
        if not end or z < 85:
            wall.box(wall.length/2, z, wall.length, .94, .56, TRIM, .1)


def bow(m, east, low, high, radius, segments, pale=False):
    # Both ends narrow above the shoulders. The Greenwich side has a shallow ridge.
    sign = 1 if east else -1
    base = 24 if east else -32.6
    path = []
    for j in range(segments+1):
        t = 2*j/segments-1
        x = (40.3 if pale else 39-abs(t)*radius*.155) if east else -39.7+3*(radius*t/18.6)**2
        path.append((x, sign*t*radius-.55))
    ring = [(base, path[0][1]), *path, (base, path[-1][1])]
    m.prism(ring, low, high, glass("91b7c7" if pale else "405b75"), cap=ROOF)
    for k, wall in enumerate(m.walls(ring)[:-1]):
        w = wall.length
        n = max(1, round(w/3))
        frame = STEEL if pale else DARK
        courses = round((high-low)/4.14)
        pitch = (high-low)/courses
        for i in range(courses):
            z = low + i*pitch
            wall.panel(w/2, z, w, .47 if pale else .85, frame, .11)
            if m.detail:
                wall.panel(w/2, z+.85, w, .13, STEEL, .15)
            for j in range(n):
                if occupied(3+east, i+round(low/4), k*3+j):
                    wall.panel(w*(j+.5)/n, z+1, w/n-.32, pitch-1.38, window("9bacae"), .09)
        if m.detail:
            for j in range(n*2):
                wall.panel(w*j/(2*n), low, .12, high-low, frame, .19)
        wall.panel(w/2, high-.4, w, .4, STEEL, .18)


def build(m):
    # Masonry spine and the shallower returns beside the entrance.
    m.box(-4.3, 0, 0, 56.6, 50.4, 150.8, STONE, top=ROOF, bottom=False)
    for side, s in enumerate((-1, 1)):
        y = s*25.2
        a, b = (-32.6, y), (24, y)
        offices(m, m.wall(a, b) if s < 0 else m.wall(b, a), side, 16)
        m.box(28.35, s*22.02, 0, 8.7, 6.25, 85.4, STONE, top=ROOF, bottom=False)
        a, b = (24, s*25.145), (32.7, s*25.145)
        offices(m, m.wall(a, b) if s < 0 else m.wall(b, a), side+6, 3, True)
        # Fenestration on the narrow exposed returns.
        for x, direction, limit in [(-32.6, -1, 150), (24, 1, 150), (32.7, 1, 85)]:
            for i in range(34):
                z = 9.45+i*4.14
                if z+2.4 > limit or (x == 24 and z < 85):
                    continue
                w = m.wall((x, 22*s-direction*2.5), (x, 22*s+direction*2.5))
                w.panel(2.5, z, 3.8, 2.35, glass("484955"), .12)
                if m.detail:
                    w.panel(2.5, z, .2, 2.35, TRIM, .2)

    for east in (False, True):
        bow(m, east, 0, 63, 18.6, 6, True)
        bow(m, east, 63, 135, 18.6, 6)
        bow(m, east, 135, 155, 11.1, 4)

    # Stepped parapets and recessed mechanical grilles.
    m.box(-4.3, 0, 150.8, 29, 50.4, 4.2, STONE, top=ROOF, bottom=False)
    m.box(-4.3, 0, 150.83, 56.55, 29, 11.3, STONE, top=ROOF, bottom=False)
    m.box(-4.3, 0, 162.13, 60, 18.3, 11.67, STONE, top="aca9a1")
    for wall in m.walls(rectangle(-4.3, 0, 60, 18.3)):
        w = wall.length
        wall.panel(w/2, 164, w-3, 7.5, DARK, .08)
        if m.detail:
            for i in range(12):
                wall.panel(w/2, 164+i*.62, w-3, .19, metal("858282"), .2)
        for i in range(1, round(w/5)):
            wall.box(i*w/round(w/5), 163, .75, .56, 9.4, TRIM, .11)
        wall.box(w/2, 173.1, w+.45, .73, .7, TRIM, .12)
    for x in (-24, -4, 16):
        m.box(x, 0, 173.8, 11, 8, .68, DARK, bottom=False)
        if m.detail:
            for dx in (-2.6, 2.6):
                m.column(x+dx, 0, 174.48, 2.15, .42, STEEL, 12, cap="50585b")
    m.box(42.1, -.5, 5.9, 4.8, 24, .4, STEEL)
    for y in (-9, -3, 3, 9):
        m.box(40.6, y, .1, .45, 4, 5.7, glass("385162"))
        m.light(42, y, 5.5, 7, "ffd09a", True)
