"""262 Fifth Avenue, looking along the cross street toward the service spine."""
from math import cos, sin, tau, pi
from art import glass, metal, window, floodlit, water, clear_glass

PLACE = dict(name="262 Fifth Avenue", at=[-73.9872461, 40.7453143],
             angle=-29, group="building", view=[0, 0, 133, 16.85, 62, -6],
             detail=78, replace=[[-3, -1.5, 8, 5]])

silver = metal("c6cbd0")
edge = metal("ebede8")
slate = metal("303949")
blue = glass("527590")
gold = floodlit("cf882d")


def build(m):
    # Front and back sheets, with local y centred one metre south of PLUTO.
    def panel(sign, x, y, z, width, height, paint):
        a, b = x + sign*width/2, x - sign*width/2
        m.quad((a,y,z), (b,y,z), (b,y,z+height), (a,y,z+height), paint)

    def east(x, y, z, width, height, paint):
        a, b = y-width/2, y+width/2
        m.quad((x,a,z), (x,b,z), (x,b,z+height), (x,a,z+height), paint)

    # Set-back connector and black photovoltaic core.
    m.box(-12.1,-1,0,7.2,13.8,240,slate,top=silver)
    m.box(-7.15,-1,0,2.7,10,234,glass("223948"))
    for sign in (-1,1):
        panel(sign,-9.2,-1+sign*6.96,1,1.1,237,glass("1c2934"))
    for i in range(50):
        z = 4.7*i
        p = window("95afbd") if i % 9 == 3 else blue
        m.quad((-15.78,0,z+.35),(-15.78,-2,z+.35),
               (-15.78,-2,z+4.55),(-15.78,0,z+4.55),p)
        if m.detail:
            for sign in (-1,1):
                panel(sign,-12.1,-1+sign*6.94,z,7.2,.12,metal("576171"))
    if m.detail:
        for y in [-6,-4,2,4]:
            east(-15.76,y,0,-.09,239,metal("566170"))

    # Glass slabs separated by a pass-through terrace.
    for lo, hi, count in [(0,143,31), (156,233,16)]:
        m.box(4.2,-1,lo,20,14.8,hi-lo,silver,top=slate)
        step = (hi-lo)/count
        for sign in (-1,1):
            y = -1 + sign*7.4
            panel(sign,4.2,y+sign*.06,lo,19.2,hi-lo,blue)
            for i in range(count):
                z = lo+i*step
                panel(sign,4.2,y+sign*.15,z,19.3,.77,silver)
                for j in range(6):
                    x = -3.8+3.2*j
                    k = (17*i+7*j+sign*5+i*j+lo) % 29
                    if k < 4 or (m.detail and k < 16):
                        tint = window("90afbc") if k < 4 else glass("62849b")
                        panel(sign,x,y+sign*.12,z+.81,3.09,step-.88,tint)
                if m.detail:
                    panel(sign,4.2,y+sign*.19,z+.62,19.3,.14,edge)
            if m.detail:
                for j in range(1,6):
                    panel(sign,-5.4+j*3.2,y+sign*.21,lo,.085,hi-lo,slate)

        # Circular lights with a turned metal lip along Fifth.
        for i in range(count):
            z = lo+(i+.55)*step
            if z < 10:
                continue
            n = 16 if m.detail else 8
            def point(j, x, r):
                return (x,-1+r*cos(tau*j/n),z+r*sin(tau*j/n))
            tint = window("8eacba") if i%7 == 4 else glass("203e53")
            for j in range(n):
                a,b = point(j,14.31,1.09),point(j+1,14.31,1.09)
                m.tri((14.31,-1,z),a,b,tint)
                if m.detail:
                    m.quad(a,point(j,14.42,1.26),point(j+1,14.42,1.26),b,slate)
            if m.detail:
                east(14.24,-1,lo+i*step,14.8,.09,metal("929da8"))
        if m.detail:
            for y in (-7,-5,-3,1,3,5):
                east(14.26,y,lo,.07,hi-lo,edge)

    # Pierce the eastern cheek of the loggia all the way through.
    m.box(-5.1,-1,143,1.4,14.8,13,silver,top=False,bottom=False)
    n = 40 if m.detail else 16
    def rim(j, x, outer=False):
        t = pi/4+tau*j/n
        u,v = cos(t),sin(t)
        if outer:
            return (x,-1+7.4*u/max(abs(u),abs(v)),149.5+6.5*v/max(abs(u),abs(v)))
        return (x,-1+4.65*u,149.5+4.65*v)
    for j in range(n):
        for x,k in [(14.2,j),(12.8,j+1)]:
            l = 2*j+1-k
            m.quad(rim(k,x),rim(k,x,True),rim(l,x,True),rim(l,x),silver)
        m.quad(rim(j,14.2),rim(j+1,14.2),rim(j+1,12.8),rim(j,12.8),slate)
        m.quad(rim(j,12.8,True),rim(j+1,12.8,True),
               rim(j+1,14.2,True),rim(j,14.2,True),edge)

    # Open golden room over the ribbed mechanical band.
    m.box(4.2,-1,233,20,14.8,7,silver,bottom=False)
    for sign in (-1,1):
        m.box(4.2+sign*9.42,-1,240,1.16,14.8,21,silver,top=False,bottom=False)
        east(4.2+sign*8.78,-1,240,-sign*14.8,21,gold)
        if m.detail:
            for j in range(32):
                panel(sign,-5.4+j*.62,-1+sign*7.48,233,.2,7,metal("838e9a"))
            panel(sign,4.2,-1+sign*7.32,240,17.6,1.3,clear_glass("a6cdd7"))
            panel(sign,4.2,-1+sign*7.32,143,17.2,1.3,clear_glass("a6cdd7"))
    m.box(4.2,-1,261,20,14.8,1,edge,bottom=False)
    m.quad((-4.64,-8.4,261),(-4.64,6.4,261),(13.04,6.4,261),(13.04,-8.4,261),gold)
    m.box(4.2,-6,240,15,4,.23,slate,top=water("49a9b8"),bottom=False)
    if m.detail:
        m.box(4.2,-1,143,9,1.6,.5,metal("b59b7c"),bottom=False)
        m.column(4,6.4,0,1.65,3.5,glass("314956"),20)
        m.column(4,6.4,3.5,3.2,.35,metal("937751"),24)
