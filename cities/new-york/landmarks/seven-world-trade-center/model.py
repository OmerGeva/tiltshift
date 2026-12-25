"""Glazed parallelogram over a woven steel podium, with a sunken roof deck."""
from math import hypot
from random import Random
from art import along,clear_glass,curtain,edges,glass,glow,metal,warm

PLACE=dict(name="7 World Trade Center",at=[-74.01207544,40.71341368],angle=-29.4,group="tower",order=33,
           replace=[[0,0,46,50]],view=[0,0,108,16.65,48,-45],detail=48)
# South (Vesey), east (Greenwich), north (Barclay), west (Washington).
RING=[(-16.22,-28.67),(35.91,-29.55),(16.25,28.66),(-35.9,29.55)]
PODIUM,SHAFT,TOP,DECK=24.4,218.7,226.7,222.6
STEEL,DARK=metal("a6acaa"),metal("626b6e")
LED=glow("5f97d0")


def inset(ring,d):
    """Move every side of a counterclockwise convex ring inward."""
    lines=[]
    for (x,y),(u,v) in edges(ring):
        n=hypot(u-x,v-y)
        lines.append((x-(v-y)*d/n,y+(u-x)*d/n,u-x,v-y))
    out=[]
    for (x,y,a,b),(u,v,c,e) in zip(lines[-1:]+lines[:-1],lines):
        t=((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t,y+b*t))
    return out


def screen(w,lo,hi,start,end,seed,rows):
    """Tall steel panels. Slight changes of tone stand in for the angled bars."""
    pick=Random(seed)
    n=round((end-start)/1.52)
    pitch,height=(end-start)/n,(hi-lo)/rows
    for j in range(rows):
        for i in range(n):
            tone=pick.choice(("99a19f","a5acaa","b0b6b3","bec3bf"))
            w.panel(start+(i+.5)*pitch,lo+j*height+.12,pitch-.24,height-.24,metal(tone),.09)


def lobby(m,w):
    """The Greenwich Street opening: doors, canopy, light box, two columns."""
    mid,half,high,deep=w.length*.48,16.8,15.2,-4.2
    a,b=mid-half,mid+half
    w.panel(a/2,0,a,PODIUM,STEEL,0)
    w.panel((b+w.length)/2,0,w.length-b,PODIUM,STEEL,0)
    w.panel(mid,high,2*half,PODIUM-high,STEEL,0)
    # Recess lining, with every face turned towards the street.
    m.quad(w.pt(a,0),w.pt(a,0,deep),w.pt(a,high,deep),w.pt(a,high),DARK)
    m.quad(w.pt(b,0,deep),w.pt(b,0),w.pt(b,high),w.pt(b,high,deep),DARK)
    m.quad(w.pt(a,high,deep),w.pt(b,high,deep),w.pt(b,high),w.pt(a,high),DARK)
    m.quad(w.pt(a,.06),w.pt(b,.06),w.pt(b,.06,deep),w.pt(a,.06,deep),"aeb2b2")
    w.panel(mid,0,2*half,high,DARK,deep)
    w.row(12,.5,5.1,2.1,lambda i:warm("9c8a70") if i not in (0,4,11) else glass("52646c"),1,deep+.1)
    w.box(mid,7.5,30.6,2.2,6.7,glow("f7f0dc"),deep+1.4)
    for s in (mid-9.6,mid+9.6):
        m.column(*w.xy(s,-1.1),0,.85,high,metal("a9b5b9"),12 if m.detail else 6,cap=False)
    w.box(mid,6.2,2*half+1.6,4.6,.28,"8d9ca2",2.35)
    if m.detail:
        w.panel(mid,6.5,2*half,high-6.5,clear_glass("b8d5dd"),-.12)
        for i in range(1,22):
            w.box(a+i*2*half/22,6.5,.07,.07,high-6.5,"87979e",-.05)
        for z in (8.7,10.9,13.1):
            w.box(mid,z,2*half,.07,.07,"87979e",-.05)
        for i in range(12):
            w.box(a+(i+.5)*2*half/12,6.48,.1,4.6,.16,"74838a",2.35)


def crown(m):
    inner=inset(RING,.95)
    well=[(4.2,-25.3),(31.6,-25.3),(28.4,-15.4),(7.8,-15.4)]
    m.prism(RING,SHAFT,TOP,glass("8ea6b3"),cap=False)
    m.cap(RING,TOP,"d9e0e1",[inner[::-1]])
    for a,b in edges(inner):
        m.quad((*b,DECK),(*a,DECK),(*a,TOP),(*b,TOP),"98a6ad")
    m.cap(inner,DECK,"dfe0da",[well[::-1]])
    floor=DECK-3.4
    for a,b in edges(well):
        m.quad((*b,floor),(*a,floor),(*a,DECK),(*b,DECK),"66747b")
    m.cap(well,floor,"4d5960")
    # The city's cooling record supplies this rectangle.
    m.box(16.55,-20.5,floor,21.5,6.5,2.9,"aab4b7",-.01,bottom=False)
    # Stair and lift bulkhead stays below the parapet.
    m.box(-7.6,13,DECK,10.4,8.2,3.3,"c6cbc8",.34,bottom=False)
    m.edge(RING,219.35,.3,glow("dbd3bb"))
    for w in m.walls(RING):
        n=round(w.length/3.05)
        if m.detail:
            w.row(n,221.9,2.35,2.35,"c9dbe2",.5,.06)
        else:
            w.panel(w.length/2,221.9,w.length-1,2.35,"b9ccd5",.06)
    if not m.detail:
        return
    for i in range(5):
        x=16.55+(i-2)*4.2
        m.column(x,-20.5,floor+2.9,1.85,.45,"8b979c",14,cap="46525a")
        m.column(x,-20.5,floor+3.35,.45,.12,"b8c1c3",8)
        for k in range(2):
            m.box(x,-20.5,floor+3.37,3.4,.34,.05,"9ba7ab",.6+k*1.571,bottom=False)
    m.box(-7.2,12.2,DECK+3.3,3.2,2.6,.7,"aeb7b8",.34,bottom=False)
    # Open struts tie the perimeter frame to the roof edge.
    shelf=inset(RING,2.9)
    m.edge(shelf,DECK+.35,.2,"9aa7ad",4)
    for (a,b),(c,d) in zip(edges(inner),edges(shelf)):
        for i in range(1,7):
            m.beam((*along(a,b,i/7),TOP-.3),(*along(c,d,i/7),DECK+.4),.13,"c4cdcf",4)
    # Window-washing track: west, north and east sides, stopping at the well.
    for d in (4.5,5.9):
        s,e,n,w=inset(RING,d)
        path=[along(s,w,.08),along(w,s,.09),along(w,n,.09),along(n,w,.09),along(n,e,.09),along(n,e,.62)]
        m.rail([(*p,DECK+.25) for p in path],.13,"6f7c82",4)


def build(m):
    m.prism(RING,PODIUM,SHAFT,curtain("8badbf"),cap=False)
    south,east,north,west=m.walls(RING)
    # The LED-backed screens face Vesey and Barclay streets.
    for w,paint in ((south,LED),(north,LED),(west,DARK)):
        w.panel(w.length/2,0,w.length,PODIUM,paint if m.detail else STEEL,0)
    lobby(m,east)
    crown(m)
    if m.detail:
        for i,w in enumerate((south,north,west)):
            screen(w,.3,PODIUM,0,w.length,71+i,5)
        a,b=east.length*.48-16.8,east.length*.48+16.8
        screen(east,.3,15.2,0,a,81,3)
        screen(east,.3,15.2,b,east.length,82,3)
        screen(east,15.2,PODIUM,0,east.length,83,2)
