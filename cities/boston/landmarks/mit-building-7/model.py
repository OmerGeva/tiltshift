"""Building 7, the domed Massachusetts Avenue entrance of MIT, with its north wing.

Local +X runs from the avenue toward the courtyard, +Y along the north wing.
Heights are USGS lidar elevations less the 2.65 m map ground at the origin.
"""
from math import cos, sin, pi, tau
from art import ashlar, circle, glass, lit_stone, metal, rectangle, standing_seam, warm, window

PLACE=dict(name="MIT Building 7",at=[-71.09314165,42.35918010],angle=24.4,group="civic",
           view=[-4,7,9,18.15,56,88],anchor=[0,0,31.5],detail=90,
           # Clip only this section of the joined survey outline. The boxes
           # abut and stop at the corridor to the main group on the east.
           buildingCut=[[-2.95,0,34.1,30.6],[15.8,-12.2,3.4,6.2],
                        [15.8,12.03,3.4,6.55],[-1.25,32.8,37.5,35],[9.85,50.75,15.3,.9]],
           clear=[[-20.6,0,11,26.6]])

STONE=ashlar("ded5c1")
TRIM="eee6d5"
PLINTH=ashlar("c5bca9")
SHADE="b9af9c"
ROOF="565c62"
CURB="858a8b"
TILE=ashlar("d9cbb4")
RING="aaa69a"
BRONZE=metal("3c4744")
PANE=glass("334652")
GRILLE=glass("26343a")
SKY=glass("7fa3a8")
FRAME=metal("d5dcda")
LAMPLIGHT=warm("a08a64")
LOBBY=window("75664c")

LAND,CORNICE,WING,ATTIC=2.75,19.1,21.25,22.75
SPRING,ARCHITRAVE=2.75,15.55


def course(m,x0,x1,y0,y1,z,h,out,paint=TRIM):
    m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0+2*out,y1-y0+2*out,h,paint)


def block(m,x0,x1,y0,y1,z,top,paint=STONE,cap=ROOF):
    m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,top-z,paint,top=cap,bottom=False)


def grid(w,s,z,width,h,cols,rows,out=.13,t=.09):
    """Raised bronze glazing bars over a pane."""
    for i in range(1,cols):
        w.panel(s-width/2+width*i/cols,z,t,h,BRONZE,out)
    for j in range(1,rows):
        w.panel(s,z+h*j/rows-t/2,width,t,BRONZE,out)


def bay(m,w,s,width,key):
    """A two-storey studio window below a small upper window."""
    for z,h,cols,rows,k in ((3.2,8.0,4,6,0),(12.35,2.15,3,2,1)):
        if m.detail:
            w.panel(s,z-.17,width+.34,h+.34,SHADE,.05)
        w.panel(s,z,width,h,PANE,.09)
        # The same few rooms stay lit at both levels of detail.
        if (key*3+k*2)%5==1:
            w.panel(s-width/4 if key%2 else s+width/4,z+(h*.5 if h>4 else 0),
                    width/2,h/3 if h>4 else h,LAMPLIGHT,.11)
        if m.detail:
            grid(w,s,z,width,h,cols,rows)
            w.box(s,z-.42,width+.55,.36,.25,TRIM,.12)


def steps(m):
    """Nine lower risers, a broad intermediate landing and the main flight."""
    front,mid0,mid1,back=-25,-23.1,-22.15,-18.45
    low,mid=.12,1.03
    runs=[(front,mid0,low,mid,5),(mid1,back,mid,LAND,9)] if m.detail else \
         [(front,mid0,low,mid,2),(mid1,back,mid,LAND,3)]
    for a,b,z0,z1,n in runs:
        for i in range(n):
            x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            z=z0+(z1-z0)*(i+1)/n
            block(m,x0,mid1 if a==front and i==n-1 else x1,-10.4,10.4,-1,z,
                  STONE,"d3cab8" if i%2 else "e2dac9")
    for s in (-1,1):
        block(m,-22.45,-18.3,s*11.75-1.35,s*11.75+1.35,-1,LAND,PLINTH,TRIM)
    if m.detail:
        for y in (-10.1,-.1,10.1):
            p=[(-25,y,1.02),(-23.1,y,1.95),(-22.1,y,1.95),(-18.6,y,3.7)]
            m.rail(p,.045,BRONZE,4)
            for x,_,z in p:
                m.beam((x,y,z-.95),(x,y,z),.04,BRONZE,4)


def ionic(m,x,y):
    n=20 if m.detail else 8
    z=LAND
    m.box(x,y,z,1.98,1.98,.28,TRIM)
    if m.detail:
        m.lathe(x,y,[(.98,z+.28),(.98,z+.45),(.83,z+.56),(.9,z+.7),(.78,z+.82)],TRIM,n)
    # Entasis in two gentle stages. Alternating strips suggest the flutes.
    top=ARCHITRAVE-.72
    levels=[(z+.8,.77),(z+5.0,.745),(top,.64)]
    if not m.detail:
        m.lathe(x,y,[(r,h) for h,r in levels],STONE,n)
    else:
        for (h0,r0),(h1,r1) in zip(levels,levels[1:]):
            for i in range(n*2):
                a,b=tau*i/(2*n),tau*(i+1)/(2*n)
                m.quad((x+r0*cos(a),y+r0*sin(a),h0),(x+r0*cos(b),y+r0*sin(b),h0),
                       (x+r1*cos(b),y+r1*sin(b),h1),(x+r1*cos(a),y+r1*sin(a),h1),
                       "cbc1ad" if i%2 else "e9e0cd")
    m.box(x,y,top,1.42,1.5,.36,TRIM)
    m.box(x,y,ARCHITRAVE-.32,1.6,1.85,.32,TRIM)
    for s in (-1,1):
        m.beam((x-.76,y+s*.77,top+.12),(x+.76,y+s*.77,top+.12),.33,TRIM,10 if m.detail else 5)
        if m.detail:
            for r,q,p in ((.34,.775,TRIM),(.22,.79,SHADE),(.11,.805,TRIM)):
                ring=[(x-q,y+s*.77-r*cos(tau*i/10),top+.12+r*sin(tau*i/10)) for i in range(10)]
                for i in range(1,9):
                    m.tri(ring[0],ring[i+1],ring[i],p)


def portico(m):
    # Floor and deep entablature leave real depth behind the four columns.
    block(m,-18.45,-14.7,-13.1,13.1,-3,LAND,PLINTH,"cfc6b4")
    for s in (-1,1):
        m.box(-16.3,s*11.95,LAND,4.1,2.3,ARCHITRAVE-LAND,STONE,top=False)
        m.box(-16.3,s*11.95,LAND,4.4,2.6,.55,TRIM)
        m.box(-16.3,s*11.95,ARCHITRAVE-.7,4.35,2.55,.38,TRIM)
        for y in (2.27,6.8):
            ionic(m,-17.35,s*y)
    m.box(-16.2,0,ARCHITRAVE,4.4,26.2,2.75,STONE)
    m.box(-16.2,0,ARCHITRAVE+.95,4.52,26.32,.16,TRIM)
    m.box(-16.2,0,18.2,4.95,26.75,.32,SHADE)
    m.box(-16.2,0,18.52,5.75,27.5,.58,TRIM)
    m.box(-15.9,0,CORNICE,3.8,26.2,ATTIC-CORNICE,STONE,top=ROOF)
    m.box(-17.72,0,ATTIC-.02,.42,26.45,.33,TRIM)
    w=m.wall((-14.7,13.1),(-14.7,-13.1))
    for i,y in enumerate((-4.53,0,4.53)):
        s=13.1-y
        w.panel(s,LAND,3.35,11.9,BRONZE,.05)
        w.panel(s,LAND+3.3,3.05,8.4,GRILLE,.09)
        # The lobby behind shows through doors and a lower band of its grille.
        w.panel(s,LAND+.12,2.3,2.45,LOBBY,.10)
        w.panel(s,LAND+3.55,1.25,3.6,LAMPLIGHT if i==1 else GRILLE,.11)
        if m.detail:
            grid(w,s,LAND+3.3,3.05,8.4,4,8,.15,.10)
            for j in range(8):
                z=LAND+3.3+j*1.05
                for a,b in ((-1,1),(1,-1)):
                    m.beam(w.pt(s+a*.7,z,.16),w.pt(s+b*.7,z+1.05,.16),.035,BRONZE,3)
            for u in (-1.15,0,1.15):
                w.panel(s+u,LAND+.1,.12,2.5,BRONZE,.14)
            w.box(s,LAND+2.65,3.5,.45,.3,BRONZE,.2)
    for y in (-9.0,9.0):
        s=13.1-y
        w.panel(s,LAND+.3,2.25,8.0,GRILLE,.07)
        w.panel(s,12.55,1.75,1.75,PANE,.07)
        if m.detail:
            grid(w,s,LAND+.3,2.25,8.0,4,8)
            grid(w,s,12.55,1.75,1.75,3,2)
            w.box(s,LAND+8.35,2.75,.4,.26,TRIM,.1)
            w.box(s,12.2,2.3,.35,.22,TRIM,.1)
            # A plain swag panel, simplified to a low relief without ornament.
            w.panel(s,LAND+8.85,1.9,.42,SHADE,.06)
    if m.detail:
        for i in range(43):
            m.box(-18.78,(i-21)*.63,18.24,.28,.32,.26,TRIM,bottom=False)
        for y in (-9.1,0,9.1):
            m.box(-15.4,y,ATTIC,2.2,3.2,.4,CURB)
            m.box(-15.4,y,ATTIC+.4,1.9,2.9,.12,SKY)
            for u in (-.75,0,.75):
                m.box(-15.4,y+u,ATTIC+.52,1.95,.08,.05,FRAME)
    for y in (-9,0,9):
        m.light(-16,y,8.5,13,"ffc581")


def rotunda(m):
    # Main block. The south party wall rises above the adjoining Building 5.
    block(m,-14.7,14.2,-15.35,15.45,-3,ATTIC-.25)
    for y0,y1 in ((-15.35,-13.1),(13.1,15.45)):
        course(m,-14.7,-14.2,y0,y1,18.52,.58,.45)
    # Low parapet, open roof well and square dome base.
    for x,y,w,d in ((-14.55,0,.3,30.8),(14.05,0,.3,30.8),(-.25,-15.2,28.3,.3),(-.25,15.3,28.3,.3)):
        m.box(x,y,ATTIC-.25,w,d,.55,TRIM)
    m.box(14.32,0,18.52,.4,31.0,.58,TRIM)
    x=-.6
    m.box(x,0,ATTIC-.25,24.6,24.6,1.05,STONE,top=ROOF)
    m.box(x,0,ATTIC+.68,24.9,24.9,.2,TRIM,top=ROOF)
    n=64 if m.detail else 28
    # Three shallow weathered steps ease the square base into the tiled bowl.
    z=ATTIC+.86
    profile=[(10.95,z),(10.95,z+.95),(10.45,z+.95),(10.45,z+1.65),
             (10.0,z+1.65),(10.0,z+2.25),(9.55,z+2.25),(9.55,z+2.7)]
    m.lathe(x,0,profile,RING,n)
    base=z+2.7
    # Spherical cap, 9.4 m radius and 4.5 m rise, stopping at the oculus curb.
    rim,rise=9.4,4.5
    sphere=(rim*rim+rise*rise)/(2*rise)
    def height(r): return base+rise-sphere+(sphere*sphere-r*r)**.5
    k=7 if m.detail else 4
    radii=[rim+(2.35-rim)*i/k for i in range(k+1)]
    m.lathe(x,0,[(9.55,base),(rim,base)]+[(r,height(r)) for r in radii],TILE,n)
    top=height(2.35)
    m.column(x,0,top-.12,2.45,.47,RING,n//2)
    m.dome(x,0,top+.35,2.15,.42,glass("67958d"),n//2,3 if m.detail else 2)
    if m.detail:
        for a in (0,pi/2):
            u,v=cos(a),sin(a)
            for q in (-.7,.7):
                c=(2.15**2-q*q)**.5
                p=[(x+t*c*u-q*v,t*c*v+q*u,top+.4+.42*max(0,1-(t*t*c*c+q*q)/2.15**2)**.5)
                   for t in (-1,-.5,0,.5,1)]
                m.rail(p,.055,FRAME,4)
        for i in range(24):
            a=tau*i/24
            m.box(x+10.2*cos(a),10.2*sin(a),z+1.65,.2,.2,.3,CURB,a)
        for r in (4.6,7.1):
            m.edge(circle(x,0,r+.02,n),height(r)-.005,.035,"c0b29b",3)
    # Doors and windows on the courtyard side, beyond the corridor.
    w=m.wall((14.2,-15.35),(14.2,15.45))
    for i,s in enumerate((2.7,28.0)):
        bay(m,w,s,2.1,i+2)


def wing(m):
    x0,x1,y0,y1=-14.3,14.8,15.45,50.6
    block(m,x0,x1,y0,y1,-3,WING-.25)
    # West facade: seven tall studio bays between shallow pilasters.
    w=m.wall((x0,y1),(x0,y0))
    n=7
    pitch=(w.length-1.5)/n
    for i in range(n):
        bay(m,w,.75+(i+.5)*pitch,2.95,i)
    for i in range(n+1):
        s=.75+i*pitch
        w.box(s,2.4,1.32,.72,ARCHITRAVE-2.4,STONE,.18)
        if m.detail:
            w.box(s,2.4,1.55,.9,.5,TRIM,.2)
            w.box(s,ARCHITRAVE-.55,1.52,.86,.5,TRIM,.2)
    # North return, partly behind the existing link to the neighboring building.
    w=m.wall((x1,y1),(x0,y1))
    for i,s in enumerate((3.8,8.2,24.8)):
        bay(m,w,s,2.6,i+9)
    # Plinth, entablature and projecting cornice wrap the masonry sides.
    for z,h,d,p in ((-1,3.4,.36,PLINTH),(ARCHITRAVE,2.75,.3,STONE),(18.2,.32,.55,SHADE),(18.52,.58,.95,TRIM)):
        m.box(x0-d/2,(y0+y1)/2,z,d,y1-y0,h,p)
        m.box((x0+x1)/2-d/2,y1+d/2-.1,z,x1-x0+d,d+.2,h,p)
    for x,y,wd,d in ((x0+.18,(y0+y1)/2,.36,y1-y0),(x1-.18,(y0+y1)/2,.36,y1-y0),((x0+x1)/2,y1-.18,x1-x0-.72,.36)):
        m.box(x,y,WING-.25,wd,d,.3,TRIM)
    if m.detail:
        for i in range(55):
            m.box(x0-.68,y0+.45+i*.635,18.24,.26,.32,.26,TRIM,bottom=False)
    courtyard(m,x1,y0,y1)
    roofscape(m)


RIBS=[15.95+i*4.55 for i in range(8)]


def courtyard(m,x,y0,y1):
    """The later library side is a glazed wall with a fine exposed frame."""
    w=m.wall((x,y0),(x,y1))
    s0,s1=1.1,w.length-1.2
    w.panel((s0+s1)/2,1.4,s1-s0,17.2,glass("56727b"),.06)
    for i in range(7):
        s=RIBS[i]-y0+2.275
        for j in range(5):
            if (i*3+j*5)%8==2:
                w.panel(s,1.75+j*3.44,3.7,2.5,LAMPLIGHT,.10)
        w.panel(s+2.275,1.4,.22,17.2,FRAME,.14)
    for j in range(6):
        w.panel((s0+s1)/2,1.3+j*3.44,s1-s0,.28,FRAME,.13)
    if m.detail:
        for i in range(28):
            w.panel(s0+(s1-s0)*(i+.5)/28,1.4,.07,17.2,FRAME,.12)
        for y in RIBS[1:]:
            m.beam((x+1.45,y,.2),(x+1.45,y,20.9),.09,FRAME,5)
            for j in range(6):
                z=1.4+j*3.44
                m.beam((x+.1,y,z),(x+1.45,y,z),.05,FRAME,4)
                if j<5:
                    m.beam((x+.1,y,z),(x+1.45,y,z+3.44),.035,FRAME,3)


def roofscape(m):
    z=WING-.25
    # Long raised light monitor beside the cross ribs, with two taller sections.
    m.box(6.6,32.4,z,2.5,30.6,1.7,CURB,top="70777a")
    for y,d in ((18.4,4.6),(34.4,12.0)):
        m.box(8.95,y,z,2.1,d,1.7,CURB,top="70777a")
        k=round(d/2.2)
        if m.detail:
            for i in range(k):
                v=y-d/2+(i+.5)*d/k
                m.box(8.95,v,z+1.7,1.55,1.5,.1,SKY)
                m.box(8.95,v,z+1.8,.07,1.5,.05,FRAME)
                m.box(8.95,v,z+1.8,1.55,.07,.05,FRAME)
    for y in RIBS:
        m.box(12.2,y+.15,z,5.0 if m.detail else 5.2,1.55,.88,CURB,top="70777a")
    # Plant enclosure measured at two heights.
    m.box(3.75,35.7,z,2.2,4.2,1.85,"a5aaa9")
    m.box(3.75,41,z,2.2,6.0,2.3,"b9bdba")
    m.box(-2.9,18.8,z,1.9,3.0,1.8,"a5aaa9")
    if m.detail:
        for i in range(5):
            m.box(4.9,38.7+i*1.1,z+.5,.12,.7,1.3,BRONZE)
        for x,y in [(-11.2,22.6+i*4.6) for i in range(6)]+[(-8.0,21.8+i*4.6) for i in range(4)]+[(-.2,26.9+i*4.5) for i in range(4)]:
            m.box(x,y,z,1.6,1.9,.45,CURB)
            m.box(x,y,z+.45,1.3,1.6,.1,SKY)
            m.box(x,y,z+.55,.08,1.6,.04,FRAME)
            m.box(x,y,z+.55,1.3,.08,.04,FRAME)
        for x,y in ((-5,28),(1,20.5),(-5.4,46.2)):
            m.column(x,y,z,.22,.9,metal("9ca5a5"),8)


def build(m):
    steps(m)
    portico(m)
    rotunda(m)
    wing(m)
