"""15 Broad. Local plans dimensioned from the Exchange Place corner."""
from art import ashlar, brick, glass, metal, window, turf

PLACE = dict(name="Downtown by Starck", at=[-74.01059, 40.706531], angle=-24.64,
             group="building", view=[2,-6,84,17.62,43,69], detail=90,
             replace=[[1.7,-1,6,6]])

stone = ashlar("d9ccba")
shaft = brick("c8c1b6")
trim = "e5dac7"
shadow = "9e9182"
roof = "878783"
dark = glass("495b65")
light = window("64747a")


def plan(points):
    return [(x-21.23, y-38.84) for x,y in points]


# The low bank and landscaped deck share the same survey command.
base = [(0,0),(46,-1.4),(46,29),(40,29.5),(40,34),(43,33.5),
        (48,50),(49,49.7),(53.6,65),(40,69),(40.3,70),(7.3,81),(0,75.4)]
lower = base[:8] + [(53.6,65),(46.4,67.2),(40,46),(22,46),(10,48.5),(0,48.5)]
middle = [(3.3,3.8),(46,2.4)] + base[2:8] + [(52,59),(44.7,61.2),(40,46),
          (22,46),(10,48.5),(5.6,48.5),(5.6,45),(3.3,45)]
upper = [(8.8,8.2),(46,7.4),(46,28.6),(39.8,28.6),(40,35),
         (43,35),(46,44.8),(40,44.8),(40,46),(10,46),(10,41),(8.8,41)]


def clipped(x,y,w,d,c):
    return [(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+d-c),
            (x+w-c,y+d),(x+c,y+d),(x,y+d-c),(x,y+c)]


def build(m):
    def tier(points, z, top, count, paint, seed):
        ring = plan(points)
        m.prism(ring,z,top,paint,cap=roof)
        step = (top-z-1.2)/count
        for side,w in enumerate(m.walls(ring)):
            length = w.length
            if length < 3:
                continue
            n = max(1,round((length-1.4)/3.12))
            pitch = (length-1.4)/n
            if m.detail:
                w.box(length/2,top-.95,length+.32,.92,.7,trim)
                w.panel(length/2,top-1.28,length,.33,shadow,.08)
            for i in range(n):
                s = .7+(i+.5)*pitch
                # Group shafts between slightly proud masonry ribs.
                if m.detail and n >= 5 and i%2 == 0:
                    w.box(s-pitch/2,z,pitch*.22,.74,top-z-1,stone)
                for j in range(count):
                    h = z + step*(j+.19)
                    occupied = (seed*29+side*31+i*47+j*17+i*j*5+i*i*11+j*j)%101 < 16
                    if m.detail:
                        w.panel(s,h,pitch*.59,step*.57,light if occupied else dark,.09)
                        if j in (0,count-1):
                            w.panel(s,h-.18,pitch*.74,.18,trim,.12)
                    elif occupied:
                        w.panel(s,h,pitch*.59,step*.57,light,.12)
                if not m.detail:
                    w.panel(s,z+.5,pitch*.54,top-z-2.6,glass("898b89"),.06)

    ring = plan(base)
    m.prism(ring,-1,28.7,stone,cap="b4aa97")
    for k,w in enumerate(m.walls(ring)):
        L = w.length
        if L < 4:
            continue
        bank = k in (10,11,12)
        corner = k == 11
        n = 1 if corner else max(1,round(L/(5.8 if bank else 4.4)))
        for i in range(n):
            s = (i+.5)*L/n
            entry = corner or (k==12 and i==11)
            w.panel(s,0 if entry else 2.4,3.7 if entry else 2.7,
                    10 if entry else 7.6,glass("364047"),.09)
            if entry:
                w.box(s,10.1,5.3,1.5,.65,trim)
                for sign in (-1,1):
                    w.box(s+sign*2.26,0,.7,.6,10.1,trim)
            for offset in (-.87,.87):
                w.panel(s+offset,13,1.25,2.9,dark,.09)
            if not bank or (k == 12 and s > 27):
                for j in range(3):
                    w.panel(s,18.7+j*3.35,2.1,2.1,light if (i+3*j+k)%6==0 else dark,.09)
        for z in (11,17,21.6 if bank else 27.5):
            w.box(L/2,z,L+.35,.88,.72,trim)
            if m.detail:
                w.box(L/2,z-.42,L,.57,.42,shadow)
    m.box(-5,23,28.7,25,17,.22,turf("788d59"))
    m.column(-6,23.5,28.95,5.6,.48,metal("ada596"),20,cap=glass("779093"))
    for i in range(6):
        m.tree(-15+i*4,30-i*.55,28.93,4+i%3)
    tier(lower,28.7,85.2,15,shaft,4)
    tier(middle,85.2,106.4,5,shaft,18)
    tier(upper,106.4,132.3,6,shaft,8)
    tier(clipped(13,12,25.8,24.4,2.2),132.3,149.8,4,stone,14)
    m.prism(plan(clipped(14.2,13.5,23.1,21.5,2)),149.8,152.8,trim,cap=roof)
    crown = plan(clipped(17.1,15.8,17.2,16.5,1.7))
    m.prism(crown,152.8,168.8,metal("55595c"),cap="797b7b")
    for w in m.walls(crown):
        if m.detail:
            w.row(round(w.length/1.35),153.1,15.3,.28,metal("93918a"),out=.13)
        w.panel(w.length/2,168.2,w.length,.55,trim,.07)
