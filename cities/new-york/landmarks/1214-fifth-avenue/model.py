from art import glass, metal, window, warm, ashlar

BASE = [(-20.45,-11.2), (18.8,-11.2), (18.8,11.65), (9.4,11.65),
        (9.4,13), (-17.65,13), (-17.65,6.9), (-20.45,6.9)]
MID = BASE[:2] + [(14.25,10.5), (9.4,10.5)] + BASE[4:]
CROWN = [(-12.75,-11.2), (18.8,-11.2), (14.25,10.5), (-16.55,10.5)]
PLACE = dict(name="1214 Fifth Avenue", at=[-73.95230,40.79117], angle=-28.8,
             group="building", replace=[BASE], view=[0,0,82,17.79,61,63])

stone = ashlar("e0d5be")
trim = metal("ddd5c2")
bronze = metal("766659")
blue = glass("55768b")
panes = [glass(c) for c in ("52738b","66879c","7391a1","47667f")]


def facade(m, ring, low, high, count, first, office=False):
    m.prism(ring, low, high, stone if office else blue, cap="949496")
    rise = (high-low)/count
    for side, w in enumerate(m.walls(ring)):
        length = w.length
        n = max(1, round(length/3.45))
        bay = length/n
        for row in range(count):
            floor = row+first
            z = low+row*rise
            if not office or length > 7:
                w.panel(length/2, z, length, .24 if not office else .35, trim, .13)
            if length < 2:
                continue
            for j in range(n):
                s = (j+.5)*bay
                k = ((floor*137 + j*311 + side*59 + j*floor*17)**2 % 1009)
                lit = k%11 < (1 if office else 2)
                width = bay*(.68 if office else .96)
                sill = .93 if office else .34
                h = rise-(1.6 if office else .63)
                if m.detail or lit or office:
                    w.panel(s, z+sill, width, h,
                            window("80929b") if lit else panes[k%4], .06)
                if m.detail:
                    w.panel(s, z+sill, .085, h, bronze, .095)
                    if not office:
                        w.panel(s, z+rise-.76, width, .075, bronze, .1)
                # Two-storey piers alternate by half a bay every other pair.
                if not office and row%2 == 0:
                    x = (j+(.5 if (floor//2)%2 else .08))*bay
                    height = min(2*rise, high-z)
                    w.panel(x,z,.43,height,trim,.16)
                    if m.detail:
                        w.panel(x+.24,z,.065,height,bronze,.17)
        if m.detail:
            for j in range(1,n):
                w.panel(j*bay,low,.085,high-low,bronze,.105)
        w.panel(.09, low, .18, high-low, trim, .19)


def build(m):
    m.prism(BASE,0,6,stone,cap=False)
    front = m.walls(BASE)[0]
    for i in range(13):
        s = 1.6+3*i
        front.panel(s,.18,2.76,5.38,warm("928673") if i in (2,4) else blue,.07)
        if m.detail:
            front.panel(s,.18,.11,5.38,bronze,.12)
    front.box(10.5,3.8,6,2.6,.26,bronze,1.2)
    front.box(10.5,5.7,15,.6,.32,trim,.2)
    if m.detail:
        for x in (4.5,16.5):
            m.column(*front.xy(x,.28),0,.42,5.7,stone,12)
        m.light(*front.xy(10.5,1),3.5,7,"ffc994",False)

    facade(m,BASE,6,45.6,9,1,True)
    facade(m,BASE,45.6,114.9,20,10)
    facade(m,MID,114.9,141.3,8,30)
    facade(m,CROWN,141.3,159.4,5,38)
    # Open glass screen around the stepped mechanical roofs.
    for w in m.walls(CROWN):
        w.box(w.length/2,159.4,w.length,.32,5.9,glass("688498"))
        w.box(w.length/2,165.3,w.length+.18,.53,.19,trim)
        for j in range(round(w.length/3.4)):
            w.panel((j+.5)*w.length/round(w.length/3.4),159.4,.18,5.9,trim,.2)
    m.prism([(-11.55,-9.5),(1.3,-9.5),(1.3,-3.9),(5.2,-3.9),
             (5.2,9.1),(-14.85,9.1)],159.4,162.9,metal("858887"))
    m.prism([(-4.35,-9.5),(1.3,-9.5),(1.3,-3.9),(5.2,-3.9),
             (5.2,5.4),(-4.85,5.4),(-4.85,-3.9),(-4.35,-3.9)],
            162.9,166.4,metal("adb0ab"))
    if m.detail:
        for y in (-4,1,6):
            m.box(10,y,159.4,4,3,1.3,metal("a2a8a4"))
            m.column(10,y,160.7,1.15,.2,metal("555e61"),12)
