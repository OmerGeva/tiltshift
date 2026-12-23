"""Laguna Gloria – Driscoll Villa · Austin, Texas."""
from art import ashlar, clay, lit_stone, pavers, rectangle, warm
from details import hip, planter, roundel, sash
from lofts import canvas

PLACE = {'name': 'Laguna Gloria – Driscoll Villa',
 'at': [-97.77437153, 30.31216266],
 'angle': 1,
 'group': 'attraction',
 'order': 43,
 'view': [0, -0.6, 5.53, 19.818, 46, 40],
 'detail': 67,
 'replace': [[1.09, 0.78, 3, 3]],
 'anchor': [-4, 0.3, 13.6],
 'clear': [[0, 0.1, 32, 34]]}


def awning(m, face, s, z, w, depth, fall, canvas, stripe=None, count=12):
    """Sloped fabric roof with a short valance."""
    n=count if stripe and m.detail else 1
    for j in range(n):
        a,b=s+w*(j/n-.5),s+w*((j+1)/n-.5)
        paint=canvas if j%2==0 else stripe
        u,v=face.pt(a,z-fall,depth),face.pt(b,z-fall,depth)
        m.quad(u,v,face.pt(b,z),face.pt(a,z),paint)
        m.quad(face.pt(a,z-fall-.28,depth),face.pt(b,z-fall-.28,depth),v,u,paint)
    for x in (s-w*.5,s+w*.5):
        m.tri(face.pt(x,z),face.pt(x,z-fall,depth),face.pt(x,z-fall),canvas)


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True,end=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    # End shared runs with a single post at the junction.
    for j in range(max(n,1)+int(end)):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    plaster=lit_stone("f3e4c7")
    ivory="fff1d6"
    buff=ashlar("be9969")
    tile=clay("bd5e39")
    glasswork=warm("486063")
    rail="4b5147"
    # Raised terraces on the lower side of the lawn.
    m.box(-.8,-.38,-2.65,24.46,26.61,3.03,buff,top=pavers("ddb98c"))
    m.box(-9.4,-2.03,.38,6.87,18.12,.46,plaster,top=ivory)
    for k in range(6):
        m.box(-13-k*.39,-1.23,-1.48,1.07,5.61,2.26-.19*k,plaster,top=ivory)
    m.box(.82,4.44,.37,13.48,12.44,8.68,plaster)
    m.box(.82,4.44,8.93,13.82,12.72,.24,ivory)
    hip(m,.82,4.44,9.17,14.01,13,1.02,tile,4.37)
    m.box(2.49,-6.21,.36,10.14,8.92,6.13,plaster)
    m.box(2.49,-6.22,6.48,10.51,9.29,.27,ivory,top="d09766")
    # Studio with a square, red-tiled belvedere roof.
    m.box(-5.02,.39,.36,5.37,5.34,10.74,plaster)
    for z in (4.7,8.14,11.09):
        m.box(-5.02,.39,z,5.74,5.72,.22,ivory)
    hip(m,-5.02,.39,11.31,6.14,6.17,1.39,tile)
    m.box(-5,9.52,8.82,1.43,1.67,3.16,plaster,top=ivory)
    m.box(2.76,3.15,9.33,1.09,1.17,3.42,plaster)
    m.box(2.76,3.15,12.73,1.38,1.48,.23,tile)
    for w in m.walls(rectangle(-5.02,.39,5.37,5.34)):
        for j in (1.41,2.67,3.93):
            sash(w,j,8.61,.92,1.97,glasswork,ivory,arched=True)
    for w in (m.wall((-7.71,3.05),(-7.71,-2.28)),m.wall((-7.7,-2.29),(-2.4,-2.29))):
        for s in (1.57,3.78):
            sash(w,s,1.33,1.34,2.53,glasswork,ivory)
            sash(w,s,5.26,1.24,1.95,glasswork,ivory,arched=False)
        w.box(2.67,4.57,4.17,.95,.17,ivory,.43)
        if m.detail:
            w.box(2.67,5.61,4.02,.076,.083,rail,.89)
            for i in range(17):
                w.box(.69+.248*i,4.69,.048,.044,.94,rail,.89)
    # Lake-side windows run down to the terrace.
    west=m.wall((-5.94,10.59),(-5.94,3.04))
    for s in (1.36,3.75,6.14):
        sash(west,s,1.11,1.54,3.23,glasswork,ivory)
        sash(west,s,5.84,1.32,1.84,glasswork,ivory,arched=False)
        awning(m,west,s,7.92,1.71,1,.41,"4c8268",ivory,8)
    north=m.wall((7.56,10.68),(-5.91,10.68))
    east=m.wall((7.58,-10.66),(7.58,10.62))
    for f,count in [(east,9),(north,6)]:
        for j in range(count):
            s=f.length*(j+.5)/count
            for k in range(2 if f==east and j<4 else 3):
                sash(f,s,1.1+k*2.71,1.15,1.84,glasswork,ivory,arched=k==0)
    south=m.wall((-2.6,-10.69),(7.59,-10.69))
    for j in range(4):
        sash(south,1.31+2.53*j,1,1.79,3.34,glasswork,ivory)
    roundel(south,5.08,5.36,.73,glasswork,ivory)
    awning(m,south,5.07,4.56,9.68,1.58,.57,"527d63",ivory,36)
    for w in m.walls(rectangle(2.49,-6.21,10.21,8.94)):
        pickets(m,w,6.75,.78,rail,.4,end=False)
    m.wall((-2.31,-1.8),(7.55,-1.8)).row(4,6.78,1.73,1.1,glasswork)
    for x,y in [(10,8),(10,-8),(-11,-9),(-10,8),(1,-12)]:
        m.light(x,y,2.17,5.37,"ffcf82")
        if m.detail:
            planter(m,x,y,.85 if x<0 and y<7 else .38,.68,"ae653f","589756","e18e69")
    with m.drape():
        for x,y,h in [(-12,-14,10),(-10,14,7.7),(9,14.5,8.9),(13,-7,7.26),(10,-16,6.69)]:
            m.tree(x,y,.18,h,"palm" if x<10 else "oak")
