"""Soft folds of stainless steel over a low brick school on Spruce Street."""
from math import cos, sin
from art import along, brick, curtain, masonry, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="8 Spruce Street", at=[-74.00557662, 40.71089502], angle=38.710,
             group="tower", order=115, detail=102, view=[-7, 2, 155.0, 16.98, 54.0, -165],
             anchor=[-7, 2, 265.2], replace=[[-1.48, 2.94, 9, 9]])

SITE = [(27.4, -15.5), (27.5, 28.6), (-22.9, 30.5), (-22.9, 29.2), (-27.5, 29.2), (-27.5, -30.5)]


RIB = metal("d2d2c9")
SKIN = curtain("91a2aa")


def folds(m,plan,z,top,count):
    # Keep the sharp returns at each corner. The changing depth of each
    # vertical bay creates the ripples without a texture or moving normals.
    m.cap(plan,top,"a7adae")
    for k,wall in enumerate(m.walls(plan)):
        length = wall.length
        n = max(2,round(length/2.9))
        if k==0 or length<5:
            wall.panel(length/2,z,length,top-z,SKIN,0)
            continue
        def line(h):
            result = []
            for j in range(n+1):
                wave = .91*sin(1.74*j+h*.076+k)+.48*cos(2.43*j-h*.116)
                depth = (wave+1.3)*.64 if j not in (0,n) else 0
                result.append(wall.pt(j*length/n,h,depth))
            return result
        last = line(z)
        steps = count if m.detail else max(2,count//3)
        for i in range(1,steps+1):
            h = z+(top-z)*i/steps
            row = line(h)
            for j in range(n):
                a,b,c,d = last[j],last[j+1],row[j+1],row[j]
                m.quad(a,b,c,d,SKIN if j%4!=1 else curtain("748b98"))
                if m.detail:
                    shift = wall.xy(0,.067)
                    def rim(p):
                        return (p[0]+shift[0]-wall.a[0],p[1]+shift[1]-wall.a[1],p[2])
                    m.quad(rim(a),rim(along(a,b,.17)),rim(along(d,c,.17)),rim(d),RIB)
            last = row


def build(m):
    arcade(m,SITE,6,brick("a04936"),warm("5b4c42"),bay=4.7)
    facade(m,SITE,6,26,masonry("ba684b"),brick("a35036"),bay=3.33,pier=.56,
           floors=5,belt=.67,cap="b3b0a7")
    facade(m,rectangle(6.7,-10.7,18,10.6),26,38,masonry("a95843"),RIB,bay=3)
    plans = [
        (26,85,8,[(-21.7,-25.1),(-3.8,-24.7),(-3.8,-5.6),(20.2,-5.6),(20.2,12),
                  (-4.7,12),(-4.7,27.4),(-21.7,27.4)]),
        (85,139,8,[(-21.7,-19.2),(-3.8,-19.2),(-3.8,-5.6),(20.2,-5.6),(20.2,12),
                   (-4.7,12),(-4.7,27.4),(-21.7,27.4)]),
        (139,176,6,[(-20.8,-16.2),(-4.6,-16.2),(-4.6,-5.6),(18.9,-5.6),(18.9,11.8),
                    (-4.7,11.8),(-4.7,21.3),(-20.8,21.3)]),
        (176,257.3,12,[(-20.7,-12.1),(-5.3,-12.1),(-5.3,-5.1),(14,-4),(14,10.2),
                       (-4.8,10.2),(-4.8,21.1),(-20.7,21.1)])]
    for z,h,steps,plan in plans:
        folds(m,plan,z,h,steps)
    mechanical(m,-8.9,1.2,257.3,10,11.5,7.6,"97a1a3",vents=2)
