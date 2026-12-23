"""Eleven Times Square. Local west is Eighth Avenue."""
from math import dist
from art import along, curtain, edges, glass, lit, metal, rectangle

PLACE = dict(name="Eleven Times Square", at=[-73.98956995, 40.75662924],
             group="tower", angle=-28.82, detail=80, replace=[[0, 0, 8, 8]],
             view=[0, 0, 91, 17.14, 55, 129], anchor=[3, -7, 183.5])

silver = metal("cad9dc")
rail = metal("7896a5")
ink = metal("31495c")
deck = "85959c"


def build(m):
    # Each elevation is a ruled surface. Follow the rake with the glazing bars.
    def face(a, b, lo, hi, paint, end=None, shade=False):
        c, d = end or (a, b)
        m.quad((*a, lo), (*b, lo), (*d, hi), (*c, hi), paint)
        length = dist(a, b)
        if length < 3:
            return
        nx, ny = (b[1]-a[1])/length, (a[0]-b[0])/length

        def point(u, z, offset):
            x, y = along(along(a, b, u), along(c, d, u), (z-lo)/(hi-lo))
            return x+nx*offset, y+ny*offset, z

        bays = round(length/1.55)
        for i in range(bays+1):
            if not m.detail and i % 5 and i != bays:
                continue
            u = i/bays
            w = (.10 if i % 5 else .18)/length
            l, r = max(0, u-w/2), min(1, u+w/2)
            m.quad(point(l, lo, .09), point(r, lo, .09),
                   point(r, hi, .09), point(l, hi, .09), rail if i % 5 else silver)
        for i in range(1, 35):
            z = 28.5+i*4.22
            if not lo+.6 < z < hi-.5:
                continue
            accent = i % 2 == 0
            if m.detail or accent:
                h = .4 if accent else .18
                m.quad(point(0, z-h, .16), point(1, z-h, .16),
                       point(1, z, .16), point(0, z, .16), ink if accent else rail)
            if shade and accent:
                m.quad(point(0, z, 0), point(0, z, .86),
                       point(1, z, .86), point(1, z, 0), silver)
                m.quad(point(0, z-.22, .86), point(1, z-.22, .86),
                       point(1, z, .86), point(0, z, .86), silver)

    base = [(-27,-21.5), (-13.5,-21.5), (-13.5,-24.6), (41,-24.6),
            (41,4), (5.2,4), (5.2,28.4), (-5,28.4), (-5,34.4),
            (-25,34.4), (-28,33.8), (-30.4,32.3), (-31.8,29.7),
            (-31.8,18.6), (-28.5,-3), (-27,-3)]
    m.prism(base, -.5, 28.5, curtain("345368"), deck)
    # Continuous ribbons wrap around the arc at 42nd Street.
    for i, (a, b) in enumerate(edges(base)):
        if i < 8:
            continue
        for j in range(12):
            z = 6.6+j*1.92
            material = lit("afeaff") if j in (4, 10) else silver
            m.beam((*a,z), (*b,z), .41, material, 4)
        if m.detail:
            count = round(dist(a,b)/2.4)
            for j in range(count):
                x,y = along(a,b,j/count)
                m.column(x,y,0,.18,6.5,silver,6)
    m.box(-15,35,5.1,17,2,.36,silver)
    for x in (-22,-18,-14,-10):
        m.box(x,34.55,0,.32,.45,5.1,ink)
    for z, col in [(8,"45b8d7"), (17,"cc636e")]:
        m.box(-32.1,23,z,.95,9,8,ink)
        m.box(-32.64,23,z+.45,.16,8.3,7.1,lit(col))
    m.prism([(-13.5,-24.6),(41,-24.6),(41,-12),(28.4,-12),
             (28.4,-19.2),(-13.5,-19.2)],28.5,37,metal("598198"),deck)

    # Spine with a recessed mechanical well and a high translucent-looking rim.
    spine = [(-14.6,-19.2),(28.4,-19.2),(28.4,4),(5.2,4),(5.2,5),(-14.6,5)]
    for i,(a,b) in enumerate(edges(spine)):
        start = [37,28.5,28.5,172.3,172.3,154.6][i]
        face(a,b,start,175.5,curtain("7299ac"),shade=i==0)
    face((-14.6,-16),(-14.6,-19.2),141.6,154.6,curtain("7299ac"))
    m.cap(spine,175.5,deck)
    inner = rectangle(6.9,-7.6,41,21.2)
    for a,b in edges(spine):
        face(a,b,175.5,183.5,glass("a0bfcc"))
    m.sides(inner[::-1],175.5,inner[::-1],183.5,rail)
    m.cap(spine,183.5,silver,[inner])
    m.box(13.5,-4.3,175.5,13.5,7.8,4.2,rail,top=silver,bottom=False)
    if m.detail:
        for x in (-9,-4,1,6,11,16,21):
            m.box(x,-13,175.5,4,5,1.6,ink,bottom=False)
            m.column(x,-13,177.1,1.74,.28,rail,12)
            m.column(x,-13,177.38,1.39,.14,ink,12)

    # Two successively shorter shoulders facing the avenue.
    for ring, top in [
        ([(-27,-21.5),(8,-21.5),(8,-19.2),(-14.6,-19.2),
          (-14.6,-16),(-23.8,-16),(-23.8,-4.6),(-27,-5)],141.6),
        ([(-23.8,-16),(-14.6,-16),(-14.6,-3.5),(-23.8,-4.6)],154.6)]:
        m.cap(ring,top,deck)
        for i,(a,b) in enumerate(edges(ring)):
            # Omit shared walls inside the neighbouring masses.
            if top == 141.6 and i in (2,3,4,5,6):
                continue
            if top == 154.6 and i in (1,2):
                continue
            start = 141.6 if top == 154.6 else 28.5
            face(a,b,start,top,curtain("61869b"),shade=b[0]>a[0] or b[1]<a[1])

    # North crystal projects farther over the podium on each successive floor.
    foot = [(-28.5,-3),(-27,-3),(-27,-5),(-14.6,-3.5),(-14.6,5),
            (5.2,5),(5.2,21),(-30.5,17)]
    roof = foot[:-2]+[(5.2,28.4),(-31.8,25.8)]
    for i,(a,b) in enumerate(edges(foot)):
        if i in (2,3,4):
            continue
        face(a,b,28.5,172.3,curtain("477790"),(roof[i],roof[(i+1)%len(roof)]))
    face((-27,-5),(-23.8,-4.6),141.6,172.3,curtain("477790"))
    face((-23.8,-4.6),(-14.6,-3.5),154.6,172.3,curtain("477790"))
    m.cap(roof,172.3,deck)
    heights = [174,174,174,174,175,175,181,183.28]
    for i,(a,b) in enumerate(edges(roof)):
        h,k = heights[i], heights[(i+1)%len(roof)]
        m.quad((*a,172.3),(*b,172.3),(*b,k),(*a,h),glass("81afc2"))
        m.beam((*a,h),(*b,k),.21,silver,4)
        if m.detail:
            n = round(dist(a,b)/1.6)
            for j in range(n):
                p = along(a,b,j/n)
                m.beam((*p,172.3),(*p,h+(k-h)*j/n),.09,rail,4)
