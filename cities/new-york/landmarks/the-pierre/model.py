"""The Pierre. Across the block is local X, uptown is local Y."""
from math import cos, sin, tau
from art import ashlar, brick, glass, metal, rectangle, standing_seam, window

PLACE = dict(name="The Pierre", at=[-73.97166559, 40.76508749], angle=-29,
             group="building", view=[0,-6,78,17.38,60,156], detail=90,
             replace=[[0,0,76,26]])

stone = ashlar("ddceb6")
buff = brick("d8c6a9")
trim = "f4e4c9"
shade = "aa9279"
pane = glass("394957")
copper = metal("669589")
gold = metal("d7ad68")


def build(m):
    def rooms(w, bays, z, count, step, seed):
        for i in range(count):
            for j, s in enumerate(bays):
                y = z + step*i
                occupied = (i*17+j*31+i*j*7+seed*13+i*i) % 37 < 7
                w.panel(s, y, 1.22, 1.95, window("536070") if occupied else pane, .09)
                if m.detail:
                    w.panel(s, y-.18, 1.54, .18, trim, .11)
                    w.panel(s, y+1.25, 1.23, .09, "b2a492", .12)

    def belt(x, y, w, d, z, h=.45, lip=.38, tint=trim):
        m.box(x,y,z,w+2*lip,d+2*lip,h,tint)

    # Rusticated podium with high salon windows and a canopy on 61st.
    base = rectangle(0,0,82.4,30.3)
    m.prism(base,-.5,16.3,stone)
    for k,w in enumerate(m.walls(base)):
        n = (19,7,19,7)[k]
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s,.35,2.75,4.1,pane,.08)
            w.arch(s,6,2.45,5,window("655d54") if (i+k)%4==1 else pane,.08,6 if m.detail else 2)
            w.panel(s,12.6,1.65,1.94,pane,.08)
            if m.detail:
                w.panel(s,6,.14,4.95,trim,.15)
                w.panel(s,9.64,2.5,.16,trim,.15)
                w.box(s,5.65,2.95,.48,.33,shade)
    for z in (4.9,11.6,15.85):
        belt(0,0,82.4,30.3,z)
    m.box(0,17,4.15,10,4,.55,metal("263e42"))
    m.box(0,17,4,10.1,4.1,.15,gold)
    for x in (-4.6,4.6):
        m.column(x,18.6,0,.14,4,gold,8)
        m.light(x,17,3.7,5,"ffd298")

    # Terraces stepping up either side of the central shaft.
    def wing(x,y,b,d,lo,hi,rows,skip):
        ring = rectangle(x,y,b,d)
        m.prism(ring,lo,hi-.55,buff)
        belt(x,y,b,d,hi-.55,.55)
        if m.detail and b > 20:
            for offset in (-5, 5):
                m.box(x+offset,y,hi,4,3,1.1,metal("88877d"))
                m.box(x+offset,y,hi+1.1,3.6,2.6,.18,"656865")
        for k,w in enumerate(m.walls(ring)):
            if k in skip:
                continue
            n = round(w.length/3.1)
            rooms(w,[(i+.5)*w.length/n for i in range(n)],lo+1,rows,(hi-lo-.6)/rows,k+rows)
        if m.detail:
            belt(x,y,b,d,hi-1.4,.24,.17,shade)

    wing(-29,0,24,18.8,16.3,48.6,9,[1])
    wing(29,0,24,18,16.3,48.6,9,[3])
    wing(-17.4,12,17.2,5,16.3,48.6,9,[0])
    wing(17.4,12,17.2,5.2,16.3,33.6,5,[0])
    wing(-21.5,0,9,18.8,48.6,69.9,6,[1])
    wing(21.5,-3.3,9,12,48.6,69.3,6,[3])
    wing(0,6,34,6.6,16.3,69.9,15,[0,1,3])
    wing(21.5,5.8,9,6.18,48.6,59,3,[3])

    cy = -6.2
    shaft = rectangle(0,cy,34,17.8)
    m.prism(shaft,16.3,140.4,buff)
    for k,w in enumerate(m.walls(shaft)):
        wide = k%2 == 0
        bays = [3,7,27,31] if wide else [2.4,4,8.1,9.7,13.8,15.4]
        start = (0,15,15,15)[k]
        rooms(w,bays,17.2+start*3.5,31-start,3.5,k)
        for s in (.69,w.length-.69):
            w.panel(s,16.3,1.3,123,stone,.06)
            if m.detail:
                for i in range(80):
                    w.panel(s,17+i*1.52,1.32,.13,shade,.14)
        if wide:
            for s in ((5,9,14.3,19.7,25,29) if m.detail else ()):
                w.box(s,70 if k else 16.3,.35,.34,55 if k else 108.7,stone)
        # Paired giant pilasters surrounding the upper suites.
        centers = [3,7,12,17,22,27,31] if wide else [3.2,8.9,14.6]
        for s in centers:
            w.panel(s,125.6,2,2,stone,.1)
            w.panel(s,129.7,2.1,6.8,pane,.09)
            w.panel(s,132.8,2.2,.47,shade,.14)
            w.panel(s,137.3,1.6,1.65,pane,.1)
            if m.detail:
                w.panel(s,129.7,.15,6.8,trim,.16)
                for t in (s-1.45,s+1.45):
                    w.box(t,129,.54,.58,8.2,stone)
                    w.box(t,136.8,.8,.81,.53,trim)
    for z,h,p,c in [(124.6,.45,.3,trim),(128,.5,.48,shade),(128.5,.45,.65,trim),
                    (139,.7,.38,shade),(139.7,.7,.74,trim)]:
        belt(0,cy,34,17.8,z,h,p,c)

    def octagon(a,b,u,v):
        return [(x,cy+y) for x,y in [(-u,-b),(u,-b),(a,-v),(a,v),
                                       (u,b),(-u,b),(-a,v),(-a,-v)]]

    gallery = octagon(16,8.4,9,4)
    eave = octagon(16.55,8.95,9.2,4.25)
    ridge = octagon(11.8,3.8,7.8,1.4)
    m.prism(gallery,140.4,147,stone,cap=False)
    m.prism(eave,147,147.7,trim,bottom=True)
    m.sides(eave,147.7,ridge,159,standing_seam("48786f"))
    m.prism(ridge,158.85,159.35,copper)
    for k,w in enumerate(m.walls(gallery)):
        n = 3 if k%4==0 else 1
        for i in range(n):
            s = (i+.5)*w.length/n
            w.arch(s,141.1,3.25,5.45,trim,.1,8 if m.detail else 3)
            w.arch(s,141.4,2.66,4.8,pane,.2,8 if m.detail else 3)
            w.panel(s,141.4,.13,4.8,gold,.24)
            w.panel(s,144.7,2.7,.14,gold,.24)
            if m.detail:
                # Circular dormers sit proud of the inclined copper.
                for radius,out,tint in [(1.13,-.31,copper),(.77,-.18,pane)]:
                    center = w.pt(s,150.6,out)
                    def rim(j):
                        a = tau*j/12
                        return w.pt(s+radius*cos(a),150.6+radius*sin(a),out-.44*radius*sin(a))
                    for j in range(12):
                        m.tri(center,rim(j),rim(j+1),tint)
                w.box(s,149.25,2.46,1.3,.36,copper,-1)
        for s in ((.62,w.length-.62) if m.detail else ()):
            w.box(s,140.4,.78,.72,6.6,trim)
            w.box(s,146.35,1.13,1,.65,shade)
        x,y = gallery[k]
        m.column(x,y,147.7,.49,1.1,shade,4,.28)
        m.column(x,y,148.8,.38,.81,gold,4,.04)
        if m.detail:
            m.beam((*eave[k],147.7),(*ridge[k],159),.16,copper,5)
