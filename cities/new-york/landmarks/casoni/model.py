"""Casoni. Avenue-facing bowed glass, paired scallops at the corner."""
from math import sin, pi, hypot
from art import glass, metal, window, lit

PLACE = dict(name="Casoni", at=[-73.9868371, 40.7516162], angle=-28.8,
             group="building", view=[0, 0, 124, 17.12, 61, -87],
             detail=90, replace=[[3, 10, 9, 8]])

alloy = metal("b6c6ce")
seam = metal("395267")
stone = metal("a5a8a8")
soffit = metal("d6c8b0")
sky = glass("5786ac")
shadow = glass("28465f")


def build(m):
    # The canopy and the glass above it flare toward Sixth.
    def skirt(edge):
        return [(-18.3,-12.2), (edge-2,-12.2)] + [
            (edge-2+2*sin(pi*i/8), -12.2+1.85*i) for i in range(1,17)
        ] + [(-5.9,17.4), (-5.9,6), (-15.6,6), (-15.6,2.8), (-18.3,2.8)]

    m.prism(skirt(9), 0, 5.7, shadow, cap=False)
    m.prism(skirt(12.4), 5.7, 6.1, soffit, bottom=True)
    m.prism(skirt(10.6), 6.1, 29, glass("377587"), metal("727e83"), roof=skirt(12))
    if m.detail:
        for i in range(1,6):
            h = 6.1 + i*22.9/6
            m.sides(skirt(10.7+1.4*i/6), h, skirt(10.7+1.4*i/6), h+.22, seam)
        for x,y in skirt(9.2)[1:19:2]:
            m.column(x,y,0,.19,5.7,alloy,8)
        for i in range(8):
            m.box(-5+i*1.92,17.46,0,.15,.16,28.9,alloy)
        m.box(1.6,18,4.3,8,2.2,.24,soffit)
        m.box(1.6,19.1,4.3,7,.09,.1,lit("ffd294"))

    # Rear service spine continues above both of the apartment setbacks.
    m.box(-12.85,-3.1,29,10.5,17.8,203,stone,top=False)
    for x in (-17.6,-14.9,-10.8,-8):
        m.box(x,-3.1,29,.24,18.06,203,alloy)
    for y in (-10,-6.5,1,4.3):
        m.box(-18.16,y,29,.2,1.36,203,seam)
    m.box(-12.85,-3.1,232,10.9,18.1,7.25,seam,top=alloy)
    for i in range(6):
        m.box(-12.85,-3.1,232.4+i*1.22,11.1,18.32,.36,
              lit("ffe0aa") if i in (2,5) else alloy, bottom=False,top=False)

    def panel(a,b,z,h,paint,offset=.09,margin=.1):
        dx,dy = b[0]-a[0],b[1]-a[1]
        k = offset/hypot(dx,dy)
        def point(t):
            return (a[0]+t*dx+dy*k,a[1]+t*dy-dx*k)
        p,q = point(margin),point(1-margin)
        m.quad((*p,z),(*q,z),(*q,z+h),(*p,z+h),paint)

    # Occupied lobby and podium panels follow the flare.
    for f in range(6):
        h = 6.1+f*22.9/6
        wall = skirt(10.79+1.4*f/6)
        for j in range(1,17):
            a,b = wall[j:j+2]
            if (j*11+f*7+j*f)%23 < 4:
                panel(a,b,h+.5,2.6,window("719ba1"),.19,.16)
            if m.detail:
                x,y = a
                m.quad((x,y,h),(x,y+.09,h),(x+.23,y+.09,h+3.82),(x+.23,y,h+3.82),alloy)
    for i in range(3):
        m.box(1.6+i*1.6,17.56,.25,1.32,.1,3.8,window("8a958a"))
    if m.detail:
        for f in range(57):
            z = 30+3.5*f
            for y in (-6.5,1):
                m.box(-18.28,y,z,.12,1.39,.32,stone,top=False,bottom=False)
            panel((-18.1,4.85),(-18.1,-10.6),z,.075,metal("818d99"),.04,0)

    def tier(z,top,front,radius,levels,seed):
        # A shallow arc of individual facets catches different sky reflections.
        south,north = -3.1-radius,-3.1+radius
        arc = [(front+2.15*sin(pi*i/10),south+2*radius*i/10) for i in range(11)]
        ring = [(-7.6,south)] + arc + [(-7.6,north)]
        for a,b in zip(ring,ring[1:]):
            panel(a,b,z,top-z,sky,0,0)
        m.cap(ring,top,soffit)
        pitch = (top-z)/levels
        bays = []
        for i,(a,b) in enumerate(zip(ring,ring[1:])):
            n = 8 if i in (0,11) else 1
            for j in range(n):
                def at(t):
                    return tuple(u+(v-u)*t/n for u,v in zip(a,b))
                p,q = at(j),at(j+1)
                bays.append((p,q))
                if m.detail:
                    panel(p,q,z,top-z,(glass("456e93"),glass("6596b8"),sky)[len(bays)%3],.08,.045)
                    m.box(*p,z,.14,.14,top-z,alloy,top=False,bottom=False)
        for i in ((2,6,10,13,18,21,25) if m.detail else (6,13,21)):
            m.box(*bays[i][0],z,.34,.34,top-z,alloy,bottom=False)
        for f in range(levels):
            base = z+pitch*f
            for j,(a,b) in enumerate(bays):
                v = (f*37+j*23+f*j*7+seed+j*j*3+f*f*5)%101
                if v < 19:
                    panel(a,b,base+.52,pitch*.67,window("94aec1" if v<11 else "bdb39b"),.17,.14)
            if m.detail:
                for a,b in zip(ring,ring[1:]):
                    panel(a,b,base+.07,.19,seam,.13,0)
            # Recessed side galleries with projecting beveled slab noses.
            for sign,y in ((1,north),(-1,south)):
                x = front-2.5
                rim = [(x-2,y),(x+2,y),(x+2,y+sign*1.15),
                       (x+1.4,y+sign*1.8),(x-2,y+sign*1.8)]
                if sign<0:
                    rim.reverse()
                if m.detail:
                    m.prism(rim,base,base+.22,soffit,bottom=True)
                    rail = rim[1:] + rim[:1] if sign > 0 else rim
                    for a,b in zip(rail,rail[1:]):
                        panel(a,b,base+.22,.93,glass("457086"),.01,0)
                else:
                    m.box(x,y+sign*.83,base,4,1.66,.29,alloy,bottom=False,top=False)
        for a,b in zip(ring,ring[1:]):
            panel(a,b,top-.38,.4,alloy,.16,0)

    tier(29,78,7.8,8.6,14,11)
    m.box(-.6,-3.1,78,14,13,3.8,shadow)
    tier(81.8,185,8.6,8.95,31,32)
    m.box(-1,-3.1,185,13,12,3,shadow)
    tier(188,226,5.5,7.7,11,68)
    m.box(-2.7,-3.1,226,9.6,13,5,seam)
    for i in range(4):
        m.box(-2.7,-3.1,226.6+i*1.15,9.9,13.3,.25,alloy)
