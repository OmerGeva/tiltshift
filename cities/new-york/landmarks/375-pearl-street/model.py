"""375 Pearl Street. Glass offices inserted into a fluted switching tower."""
from art import glass, metal, warm, window, washed

PLACE = dict(name="375 Pearl Street", at=[-74.001197, 40.710884], angle=60.8,
             group="tower", view=[0, 0, 88, 16.95, 58, -32],
             replace=[[0, 0, 48, 32]], detail=64)

# Start at the bridge corner and walk counterclockwise. The two long
# projections rise beyond the cooling deck. The short ones stop at its edge.
PLAN = [(-36.85,-18.9), (-6.3,-18.9), (-6.3,-23.8), (18.8,-23.8),
        (18.8,-18.9), (30.75,-18.9), (30.75,0.5), (36.85,0.5),
        (36.85,18.9), (23.2,18.9), (23.2,27), (-12.6,27),
        (-12.6,18.9), (-30.75,18.9), (-30.75,-0.4), (-36.85,-0.4)]
STONE = "d4cbbc"
SLOT = glass("293947")
FRAME = metal("acc1c4")
DECK = "596069"
ROOF = 159.3


def office(w, side, detail):
    # The deep terminal floor has room for a mezzanine.
    span = w.length - .8
    bays = max(2, round(span / 3.1))
    pitch = span / bays
    for level in range(14):
        z = 85 + level * 4.6
        h = 6.8 if level == 13 else 4.6
        panes = bays if detail else 1
        for j in range(panes):
            key = (side * 7 + level * 11 + (j // 2) * 17) % 23
            tint = ("568299", "6994a5", "57859b")[key % 3]
            paint = window(tint) if key < 9 or level == 13 else glass(tint)
            w.panel(.4 + (j+.5)*span/panes, z, span/panes, h, paint, .14)
        w.panel(w.length/2, z, span, .58, "3a5462", .24)
        w.panel(w.length/2, z+.52, span, .16, FRAME, .31)
        if detail and side in (0, 4, 5, 8, 12, 13):
            # Alternating pairs of wind braces, set behind the mullions.
            count = max(1, round(span/12))
            for j in range(count):
                a = .4 + j*span/count
                b = a + span/count
                z1, z2 = z+.7, z+h-.07
                if level % 2:
                    z1, z2 = z2, z1
                for x in (a, b):
                    u, v = sorted((x, (a+b)/2))
                    lo, hi = (z1, z2) if x == a else (z2, z1)
                    w.model.quad(w.pt(u,lo,.2), w.pt(v,hi,.2),
                                 w.pt(v,hi+.22,.2), w.pt(u,lo+.22,.2), "9bb4ba")
    for j in range((2*bays if detail else bays)+1):
        s = .4 + j*pitch/(2 if detail else 1)
        w.panel(s, 85, .12 if detail else .22, 66.6, FRAME, .39)


def facade(m, side, w):
    mid = w.length/2
    if side in (1, 2, 3, 9, 11, 7, 15):
        if side in (7, 15):
            w.panel(mid, 140, w.length-1, 19, "30383d", .08)
            if m.detail:
                for j in range(24):
                    w.panel(mid, 140+j*.78, w.length-1, .12, DECK, .16)
        elif m.detail:
            for j in range(1, round(w.length/1.5)):
                w.panel(j*1.5, 0, .075, 170.5, "bcb4a9", .08)
        return

    n = round(w.length/3.1)
    for j in range(n):
        s = (j+.5)*w.length/n
        if side == 10:
            w.panel(s, 0, .96, 170.6, SLOT, .08)
        else:
            w.panel(s, 0, .88, 85, SLOT, .08)
            w.panel(s, 151.6, .88, 7.7, SLOT, .08)
        if m.detail:
            w.box(s-.54, 0, .22, .34, 170.6 if side == 10 else 85,
                  "e4daca", .13)
            for k in range(16):
                w.panel(s, 5+k*5, .85, .22, "50606a", .17)
    if side != 10:
        office(w, side, m.detail)

    if side in (0, 4, 12):
        w.box(mid, 0, w.length-.4, .6, 6.8, SLOT, .33)
        w.row(2*n, .3, 5.9, 1.28, warm("7996a0"), .4, .69)
        w.box(mid, 6.45, w.length, 2.9, .48, metal("515e62"), 1.27)
        w.panel(mid, 6.39, w.length-.5, .13, warm("ffd598"), 2.68)
        for s in (mid*.55, mid*1.45):
            m.light(*w.pt(s, 5.9, 2), 10, "ffc88a")


def plant(m):
    for x, y, width, depth, top in [(-27.15,-6.1,13.3,7.9,163.2),
                                    (27.3,7.7,12.8,7.5,164.3)]:
        m.box(x,y,ROOF,width,depth,top-ROOF,"a49f95",top=DECK)
        for dx in (-3, 3):
            m.box(x+dx,y,top,4,3,1.3,metal("9ba5a6"))
    for x, y, width, depth in [(6.25,-20.8,25.1,6), (5.3,19.7,35.8,14.6)]:
        m.box(x,y,ROOF,width,depth,11.3,STONE,top=DECK)
        for dy in (-1, 1):
            m.box(x,y+dy*(depth/2-.17),170.6,width,.34,.63,STONE)
        for dx in (-1, 1):
            m.box(x+dx*(width/2-.17),y,170.6,.34,depth-.68,.63,STONE)
            if m.detail:
                m.box(x+dx*width*.33,y,170.6,4,2,1.7,"a5afb3")
        if depth > 10:
            for j in range(4):
                m.light(x-13+j*8.5,12,163,7,"ffbd70",True)
            if m.detail:
                for j in range(6):
                    m.box(x-12.5+j*5,y,170.6,3.8,8,.95,metal("87979c"))
                    for k in range(5):
                        m.box(x-12.5+j*5,y-3+k*1.5,171.55,3.6,.32,.25,FRAME)

    # Cooling plant between the two high service cores.
    m.box(1,-2,ROOF,36,16,1.4,"8e9695")
    for j in range(6):
        x = -14 + j*6
        m.box(x,-2,160.7,5.7,13,5.1,"42484b",top="a3aaab")
        if m.detail:
            for y in (-8.6,4.6):
                for k in range(6):
                    m.box(x,y,161+k*.8,5.75,.18,.16,"b6ab94")
            for y in (-5.2,1.2):
                m.column(x,y,165.8,2.55,.72,FRAME,12,2.2,cap="353e43")
                m.column(x,y,166.52,.6,.24,"92a1a4",8)
                for k in range(3):
                    m.box(x,y,166.55,4.4,.13,.12,FRAME,k*1.047)
    for j in range(8):
        m.box(-23,1+j*1.55,ROOF,10,1.32,4.5,metal("b4bec0"))


def build(m):
    m.prism(PLAN, 0, ROOF, STONE, cap=DECK)
    for side, w in enumerate(m.walls(PLAN)):
        facade(m, side, w)
    plant(m)
