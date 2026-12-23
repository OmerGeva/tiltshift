"""MiMA, looking along West 42nd from the northeast."""
from math import cos, sin, pi
from art import silvered, glass, metal, lit, rectangle, turf, window

PLACE = dict(name="MiMA", at=[-73.99466209, 40.75890345], angle=-28.9,
             group="tower", detail=92, anchor=[0, 0, 195.4],
             replace=[[-30.6, .4, 6, 6]], view=[-12, 0, 96, 17.06, 55, -120])

# Local north faces 42nd Street. Keep the notch over the low southern neighbor.
SITE = [(-84,-29.5), (-28,-29.5), (-28,-9.7), (37.4,-9.7),
        (37.4,22), (-84,22)]
HOTEL = [(-73,-25.7), (-61,-25.7), (-61,.5), (-28,.5), (-28,11.4), (-73,11.4)]
SHAFT = [(-28,-9.7), (32.4,-9.7), (32.4,9.2), (-28,9.2)]
steel = metal("849ba5")
dark = metal("334954")
stone = "cbb99f"


def skin(m, ring, base, top, tint, floors):
    m.prism(ring, base, top, silvered(tint), cap=metal("89979b"))
    for side, w in enumerate(m.walls(ring)):
        span = w.length
        w.panel(span/2, top-.52, span, .52, steel, .09)
        bays = round(span/3)
        # Fixed occupancy survives the switch to the smaller mesh.
        pitch = (top-base)/floors
        seed = int(top*10+side*181+span*37)
        for floor in range(floors):
            z = base + floor*pitch
            for bay in range(bays):
                seed = (1664525*seed + 1013904223) & 0xffffffff
                light = seed >> 24
                if light < 48:
                    tint_room = ("648294", "849a9e", "547388")[light % 3]
                    w.panel((bay+.5)*span/bays, z+.47, .75*span/bays,
                            pitch-.96, window(tint_room), .1)
        for i in range(bays+1):
            if m.detail or i % 4 == 0:
                w.panel(i*span/bays, base, .13, top-base, dark, .14)
        if m.detail:
            for i in range(bays):
                w.panel((i+.5)*span/bays, base, .075, top-base, steel, .16)
            for i in range(1, floors):
                w.panel(span/2, base+i*(top-base)/floors, span, .16, steel, .07)


def build(m):
    m.prism(SITE, 0, 15.4, stone, cap="8b9090")
    for w in m.walls(SITE):
        s = w.length/2
        w.panel(s, .25, w.length, 5.4, glass("364f60"), .08)
        w.panel(s, 9, w.length, 2.9, glass("426076"), .08)
        n = round(w.length/3.6)
        for i in range(n):
            if (i*17+n)%7 < 2:
                w.panel((i+.5)*w.length/n, .55, 2.45, 4.4, window("68818e"), .14)
            if m.detail:
                w.panel(i*w.length/n, 0, .27, 5.8, dark, .2)
                w.panel(i*w.length/n, 9, .16, 2.9, steel, .16)
        if m.detail:
            for z in (6, 7.5, 12, 13.6, 15.1):
                w.panel(s, z, w.length, .1, metal("978675"), .06)

    # Raised hotel base and the stepped street-facing parapet.
    m.prism([(-84,-29.5),(-55,-29.5),(-55,-9.7),(-28,-9.7),
             (-28,11.4),(-84,11.4)], 15.4, 24.6, dark, cap="989fa1")
    for a,b,z in [(-84,-73,21.9),(-73,-49,19.1),(-49,-28,21.9)]:
        m.box((a+b)/2,16.7,15.4,b-a,10.6,z-15.4,stone,top="979fa1",bottom=False)
        m.wall((b,22),(a,22)).panel((b-a)/2,16,b-a,2.3,glass("394f60"),.08)

    # A folded violet light screen returns around the Tenth Avenue corner.
    for w in [m.wall((-84,22),(-84,-12)), m.wall((-62,22),(-84,22))]:
        w.panel(w.length/2, 5.8, w.length, 8.2, metal("927ab2"), .3)
        for j in range(3):
            for i in range(int((w.length-1)/2.9)):
                x, z = 1.5+2.9*i+1.45*(j%2), 7.4+2.48*j
                def point(k, radius):
                    a = (k+.5)*pi/3
                    return w.pt(x+radius*cos(a), z+radius*sin(a), .42)
                for k in range(6):
                    m.quad(point(k,1.37),point(k+1,1.37),point(k+1,1.16),
                           point(k,1.16),lit("bb95ff") if k<3 else metal("dad2e6"))

    skin(m, HOTEL, 24.6, 84, "507186", 19)
    skin(m, SHAFT, 15.4, 187, "42677c", 54)
    skin(m, rectangle(-8.5,10.3,39,2.2),15.4,84,"6a93a3",22)
    # The lighter projecting plane on the river-facing side.
    skin(m, rectangle(31,1,3.8,14),15.4,125,"6995a8",35)
    for x in (-18,14):
        m.box(x,23,5.5,12,3.4,.44,dark,top=steel)
        for dx in (-5.6,5.6):
            m.box(x+dx,23.9,0,.28,.28,5.5,steel)
    for x in (-20,-7,6,19,32):
        m.box(x,18.8,15.4,9,2,.7,"afa698",top=turf("688356"))
        if m.detail:
            m.tree(x,18.8,16.1,3.8)

    # Split service crown with recessed western roof and louver blades.
    for x,y,z,width,depth,h in [(-59.5,0,84,13,11,3.8),(-10.9,.5,187,17.4,9.8,8.4),
                                (6.55,.5,187,17.5,9.8,7.1)]:
        ring = rectangle(x,y,width,depth)
        m.prism(ring,z,z+h,steel,cap="acb6b8")
        if z == 187 and x < 0:
            m.box(x,y,z+h,.94*width,depth-1,.09,dark,bottom=False)
        if m.detail:
            for w in m.walls(ring):
                for i in range(1,int(h/.55)):
                    w.panel(w.length/2,z+i*.55,w.length,.23,dark,.08)
            for dx in (-3,3):
                m.column(x+dx,y,z+h+.1,1.6,.28,dark,12,cap=steel)
