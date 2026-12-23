"""Moody Center · Austin, Texas."""
from math import hypot
from art import along, edges, metal, mirror, scale, washed, window
from architecture import arcade, fins, mechanical
from skyline import tower

PLACE = {'name': 'Moody Center',
 'at': [-97.73063194, 30.28098318],
 'angle': -32.43,
 'group': 'attraction',
 'order': 21,
 'view': [0, 0, 11, 18.16, 57, 61.43],
 'detail': 67,
 'replace': [[-0.79, 0.07, 3, 3]],
 'anchor': [0, 0, 28],
 'clear': [[0, 0, 133, 99]]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


def build(m):
    copper=metal("b46638")
    wood=washed("bd7844")
    dark=metal("394550")
    mullion=metal("94a8a8")
    glasswall=mirror("47718b")
    base=corners(-2,0,132.34,98.61,21.61)
    arcade(m,base,7.73,"ccbd9d",window("2d4b58"),bay=6.8,base=-8.3)
    m.prism(scale(base,1.06),7.73,8.54,copper,"ccb796",bottom=True)
    top=scale(base,1.054)
    tower(m,base,top,8.54,18.32,glasswall,trim=dark,levels=2)
    fins(m,base,top,8.54,18.32,mullion,.153,3.67)
    # Slender clear-span canopy. The western entrance flares above its supports.
    roof=[(-79,-20),(-67,-48),(-17,-59),(26,-67),(59,-55),(77,-45),
          (74,-13),(68,47),(35,56),(-20,68),(-55,59),(-79,47),(-75,4)]
    ring=scale(roof,.79)
    def point(p):
        x,y=p
        return x,y,20.1+3.67*(x<0)*(-x/80)+2.62*(y/68)**2
    for i,(a,b) in enumerate(edges(roof)):
        p,q=point(a),point(b)
        u,v=ring[i],ring[(i+1)%len(ring)]
        s,t=(*u,26.27),(*v,26.27)
        low=(*a,p[2]-1.86)
        high=(*b,q[2]-1.86)
        m.quad(low,high,q,p,dark)
        m.quad(p,q,t,s,metal("a1acb6"))
        m.quad(low,high,(*v,18.32),(*u,18.32),wood)
        m.wire(low,high,.29,copper)
        if m.detail:
            n=max(2,round(hypot(a[0]-b[0],a[1]-b[1])/2.17))
            for j in range(n):
                m.wire(along(low,high,j/n),(*along(u,v,j/n),18.21),.101,copper)
                if j%3==0:
                    m.wire(along(p,q,j/n),along(s,t,j/n),.08,mullion)
        if i%2==1:
            m.light(*along(a,u,.32),18,19.21,"ffba70")
    m.cap(ring,26.27,metal("adb6c0"))
    for j in range(-5,6):
        m.box(j*8.71,-j*1.29,26.32,.24,65,.16,mullion)
    for side in (-1,1):
        mechanical(m,side*41.41,side*20,26.3,17,8.57,.97,dark,vents=3)
    for x in (-47,-26,-5,16,37):
        m.box(x,-50.54,1.62,.81,1.05,16.78,dark)
        m.light(x,-50.54,7.9,10.5,"ffdc8d")
