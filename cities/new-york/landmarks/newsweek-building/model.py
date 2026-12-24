"""444 Madison Avenue. Madison faces local +X."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="Newsweek Building", at=[-73.97609342, 40.75764456],
             angle=-29.3, group="building", replace=[[0, 0, 9, 12]],
             view=[0, 0, 87, 17.72, 50, -123], detail=95)


def build(m):
    stone = ashlar("e1d4be")
    buff = brick("cbb59c")
    trim = ashlar("eadbc1")
    roof = metal("857e75")
    bronze = metal("706056")
    dark = glass("425666")
    light = window("738697")

    def facade(a, b, low, high, floors, side, shaft=False):
        x, y = a
        dx, dy = b[0]-x, b[1]-y
        length = abs(dx)+abs(dy)
        dx, dy = dx/length, dy/length

        def face(u, w, z, h, paint, offset):
            def point(t, v):
                return x+t*dx+dy*offset, y+t*dy-dx*offset, v
            m.quad(point(u, z), point(u+w, z), point(u+w, z+h), point(u, z+h), paint)

        face(0, length, high-.46, .46, trim, .09)
        if m.detail:
            face(0, length, high-.74, .22, bronze, .08)
        if length < 4:
            return
        count = (5 if dx else 10) if shaft else round(length/2.42)
        pitch = (length-1.2)/count
        step = (high-low)/floors
        for i in range(count):
            center = .6+(i+.5)*pitch
            width = pitch*(.66 if shaft else .59)
            u = center-width/2
            if shaft or low == 12:
                face(u-.09, width+.18, low, high-low-.8, bronze if m.detail else dark, .055)
            if m.detail and shaft and i and (dx or i % 2):
                t = center-pitch/2
                m.box(x+t*dx, y+t*dy, low, .46, .46, high-low-.5, stone, bottom=False)
            if not m.detail and not (shaft or low == 12):
                face(u, width, low+.55, high-low-1.55, dark, .09)
            for j in range(floors):
                code = (i*47+j*71+side*31+int(low)*3+i*j*13) % 101
                on = code < 19
                if not m.detail and not on:
                    continue
                z = low+j*step+.68
                h = step-.68-1.06
                face(u, width, z, h, light if on else dark, .14)
                if m.detail:
                    face(u-.07, width+.14, z-.14, .14, stone, .17)
                    if shaft:
                        face(u, width, z+h*.64, .1, bronze, .18)

    def tier(plan, bottom, top, floors, shaft=False):
        m.prism(plan, bottom, top, buff, cap=roof)
        for side, a in enumerate(plan):
            facade(a, plan[(side+1) % len(plan)], bottom, top, floors, side, shaft)

    def plan(east, south, north):
        return [(-15, south), (east, south), (east, north),
                (-7.6, north), (-7.6, 1.2), (-15, 1.2)]

    base = plan(13, -28.8, 31.9)
    m.prism(base, -.8, 12, stone, cap=False)
    for side in range(3):
        facade(base[side], base[side+1], 6, 12, 1, side)
    for i in range(-7, 8):
        y = 1.55+4*i
        m.box(13, y, .25, .32, 3.45, 5.45, dark, bottom=False)
        if m.detail:
            m.box(13.2, y, .25, .16, .13, 5.45, bronze)
            m.box(13.2, y, 4, .16, 3.46, .2, bronze)
    m.box(13.25, 1.55, 0, .4, 6.8, 8.4, dark)
    m.box(14.5, 1.55, 4.7, 3.2, 7.6, .45, metal("c5c4bb"))
    for y in (-.65, 1.55, 3.75):
        m.box(13.5, y, .1, .2, 1.85, 3.8, light)
    tier(base, 12, 50.4, 10)
    tier(plan(9.7, -25.3, 28.3), 50.4, 64, 4)
    tier(plan(6.7, -22.2, 25.1), 64, 78, 4)
    tier(plan(4.8, -20.7, 24), 78, 83, 1)
    # Projecting middle bays continue above each pair of shoulders.
    for x, z, y, width, height in [(9.7, 50.4, -9.7, 3.3, 6.7),
                                    (6.7, 64, -8.9, 3, 5.8)]:
        m.box(x+width/2, y+10.5, z, width, 21, height, buff, top=roof, bottom=False)
        facade((x+width, y), (x+width, y+21), z, z+height, 2, 1)
    m.box(-11.3, -6.75, 83, 7.4, 15.9, 4.2, buff, top=roof, bottom=False)
    tier([(-7.6,-14.7),(4.8,-14.7),(4.8,16.9),(-7.6,16.9)], 83, 151.4, 18, True)
    tier([(-7.6,-12.1),(4.8,-12.1),(4.8,14.7),(-7.6,14.7)], 151.4, 158.7, 2)
    for y in (-12.1, 14.7):
        for i in range(-2, 3):
            h = 2.7-abs(i)*.85
            m.box(-1.4+i*1.55, y, 155.8, 1.5, .72, h, trim, bottom=False)
    for x in (-7.6, 4.8):
        for y in (-10, -4.35, 1.3, 6.95, 12.6):
            m.box(x, y, 151.4, .68, .72, 7.65, stone, bottom=False)
    m.box(-1.4, 1.3, 158.7, 10.6, 24.8, .4, bronze, bottom=False)
    if m.detail:
        # Low louvred mechanical enclosure and paired exhaust fans.
        m.box(-1.4, -2, 159.1, 5.6, 13, 1.25, roof, bottom=False)
        for z in (159.3, 159.65, 160):
            m.box(-1.4, -2, z, 5.8, 13.2, .14, bronze, bottom=False)
        for y in (-5, 1):
            m.column(-1.4, y, 160.35, 1.95, .36, metal("bcb6aa"), 12)
            m.column(-1.4, y, 160.71, 1.57, .1, metal("473f3a"), 12)
        for x in (-6.5, 3.7):
            m.box(x, 1.3, 159.1, .28, 24.8, .45, stone, bottom=False)
