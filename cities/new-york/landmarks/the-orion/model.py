"""The Orion, looking across the Port Authority ramps toward 42nd Street."""
from art import glass, metal, warm, window

PLACE = dict(name="The Orion", at=[-73.9922719, 40.757872], angle=-29,
             group="building", view=[0, 2, 95, 17.36, 60, 56],
             detail=105, replace=[[-1, 1, 9, 9]])

silver = metal("b4cbd4")
slate = metal("435468")
roof = metal("84949e")
shadow = glass("20344b")
blue = glass("52789c")
ice = glass("6993ae")
band = metal("809eb3")


def plate(south):
    # The western return is narrow. The eastern one runs nearly a full bay block.
    return [(-11, south), (4.4, south), (4.4, 1.2), (19.7, 1.2),
            (19.7, 19.1), (-16.1, 19.1), (-16.1, 1.2), (-11, 1.2)]


def skin(m, ring, low, high, rows, seed):
    pitch = (high-low)/rows
    for face, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = abs(dx)+abs(dy)
        dx, dy = dx/length, dy/length
        bays = round(length/2.05)
        step = length/bays

        def panel(left, right, z, top, depth, paint):
            x, y = a[0]+dy*depth, a[1]-dx*depth
            p = x+dx*left, y+dy*left
            q = x+dx*right, y+dy*right
            m.quad((*p, z), (*q, z), (*q, top), (*p, top), paint)

        panel(0, length, low, high, 0, ice if face in (0, 3, 6) else blue)
        # Dark folded edges separate the projecting sheets of blue glass.
        panel(0, .38, low, high, .06, shadow)
        panel(length-.15, length, low, high, .07, silver)
        if m.detail:
            for j in range(1, bays):
                u = step*j
                panel(u-.055, u+.055, low, high, .09, silver if j%4 == 0 else slate)
        for i in range(rows):
            z = low+i*pitch
            if m.detail or i%2 == 0:
                panel(0, length, z+.04, z+.48, .12, band)
            for j in range(bays):
                # Hash each two-pane apartment separately, retaining the same
                # occupied rooms when the slim framing disappears at distance.
                key = seed+face*439+i*97+j//2
                h = (key*2654435761) & 0xffffffff
                h ^= h >> 15
                if h%13 < 2:
                    panel(j*step+.16, (j+1)*step-.16, z+.78, z+pitch-.5,
                          .05, warm("7395ad") if h%5 else window("96aabb"))
                elif m.detail and h%4 == 0:
                    panel(j*step+.15, (j+1)*step-.15, z+.56, z+pitch-.15,
                          .05, glass("446484" if h%3 else "7895ac"))
        panel(0, length, high-.32, high, .15, silver)
    m.cap(ring, high, roof)


def build(m):
    # Street podium and the low 41st Street garage.
    base = [(-11,-20), (4.4,-20), (4.4,1.2), (19.7,1.2),
            (19.7,23.9), (-16.1,23.9), (-16.1,-6.1), (-11,-6.1)]
    m.prism(base, -2, 13.8, shadow, cap=roof)
    m.box(-3.3, -28.2, -2, 15.4, 16.4, 15, slate, top=roof)
    for z in (5.8, 9.7, 13.45):
        m.box(1.8, 24, z, 36, .35, .35, silver)
    for j in range(12):
        x = -14.6+2.98*j
        m.box(x, 23.96, 0, 2.72, .16, 5.7, window("93abb5") if j in (4, 5, 7) else ice)
        if m.detail:
            m.box(x, 23.96, 6.2, 2.72, .16, 7.1, blue)
            m.box(x-1.45, 24, 0, .16, .32, 13.45, silver)
    m.box(.25, 25.2, 4.3, 9.4, 2.9, .32, silver)
    if m.detail:
        for x in (-3.9, 4.4):
            m.box(x, 26.3, 0, .18, .18, 4.3, slate)
        m.box(-3.3,-36.45,0,9,.2,4.5,shadow)
        for i in range(4):
            m.box(-3.3,-36.45,7+i,13,.24,.28,band)

    skin(m, plate(-20), 13.8, 87.1, 23, 31)
    # Recessed amenity level, exposed piers and southern terrace pavilion.
    m.prism([(-10,-11.5),(3.4,-11.5),(3.4,2.2),(18.7,2.2),
             (18.7,18.1),(-15.1,18.1),(-15.1,2.2),(-10,2.2)], 87.1, 93.5, shadow)
    m.box(.3,-15.25,87.1,7,5.5,6.4,blue,top=roof)
    for x in (-10.6,-7,-3.3,.4,4):
        m.box(x,-12,87.1,.55,.6,6.4,silver)
    for x in (-15.7,19.3):
        for y in (1.7,5.9,10.1,14.3,18.5):
            m.box(x,y,87.1,.54,.54,6.4,silver)
    for j in range(1,9):
        m.box(-15.7+j*3.89,18.6,87.1,.5,.5,6.4,silver)
    m.prism(plate(-12.5),93.5,94,slate,bottom=True,cap=False)
    skin(m, plate(-12.5), 94, 186, 29, 713)
    m.box(-3.3,5.15,186,15.4,8,5.75,slate,top=False)
    m.box(-3.3,5.15,191.75,15.7,8.3,.45,silver)
    if m.detail:
        for i in range(7):
            m.box(-3.3,5.15,186.6+.7*i,15.6,8.2,.19,band,top=False,bottom=False)
        for x in (8,13):
            m.box(x,10,186,3.7,6,1.4,band)
            for y in (8.7,11.3):
                m.column(x,y,187.4,1.08,.23,slate,12)
