"""Westin at 43rd and Eighth. Local north faces 43rd Street."""
from art import glass, lit, metal, rectangle, window

PLACE = dict(name="The Westin New York at Times Square", at=[-73.98900374, 40.75753856],
             angle=-29.1, group="tower", view=[-4, 0, 85, 17.38, 57, 68],
             anchor=[-8, 0, 162], detail=85, replace=[[0, 0, 12, 10]])

W, E, D = -21.9, 12.8, 15.65
BLUE = glass("608cb2")
BRONZE = glass("685563")
STEEL = metal("adc4cd")
DARK = metal("384756")


def seam(z):
    return -9.1 + 11.9*((z-62)/100)**2


def build(m):
    # Two street elevations share the curved joint but have different room lights.
    for side in (-1, 1):
        def strip(a, b, c, d, z, top, paint, offset=0):
            y = side*(D+offset)
            points = [(a,y,z), (b,y,z), (d,y,top), (c,y,top)]
            m.quad(*(points if side < 0 else points[::-1]), paint)

        for i in range(42):
            z, top = 6+i*3.4, 6+(i+1)*3.4
            a, b = seam(z), seam(top)
            strip(W, a, W, b, z, top, BLUE)
            if i < 39:
                strip(a, E, b, E, z, top, BRONZE)
            else:
                u = E+(seam(148.8)-E)*(i-39)/3
                v = E+(seam(148.8)-E)*(i-38)/3
                if i == 41:
                    pts = [(a,side*D,z),(u,side*D,z),(b,side*D,top)]
                    m.tri(*(pts if side<0 else pts[::-1]), BRONZE)
                else:
                    strip(a,u,b,v,z,top,BRONZE)
                strip(a-.55,a+.55,b-.55,b+.55,z,top,lit("ffe3ba"),.17)
                continue
            if i >= 7:
                strip(a-.66, a+.66, b-.66, b+.66, z, top, lit("ffe3ba"), .17)
            if i % 4 == 1:
                strip(max(a,b)+.7, E, max(a,b)+.7, E, z+.4, z+1.25,
                      glass("86a6b8" if i % 3 else "3d3446"), .05)
            for j in range(11):
                x = W+(j+.5)*3.15
                if abs(x-a)<1.9:
                    continue
                if (j*17+i*7+i*j*3+side*13+i*i+j*j)%31 < 5:
                    strip(x-1.05, x+1.05, x-1.05, x+1.05, z+.65, z+2.75,
                          window("83969b"), .11)
                elif m.detail and x<a:
                    tint = ("427ba7", "285582", "799ebb", "527793")[(j*3+i//9)%4]
                    strip(x-1.43, x-.15, x-1.43, x-.15, z, top, glass(tint), .045)
            if m.detail:
                strip(W, E, W, E, z, z+.16, DARK, .14)
        if m.detail:
            for j in range(1,22):
                x = W+j*3.15/2
                strip(x-.055, x+.055, x-.055, x+.055, 6, 138.6, STEEL, .13)
        # A V-shaped opening cuts into the two inclined parapets.
        joint = seam(148.8)
        strip(W, joint, W, 2.8, 148.8, 156, BLUE)
        y = side*D
        pts = [(W,y,156),(2.8,y,156),(2.8,y,161.8)]
        m.tri(*(pts if side<0 else pts[::-1]), BLUE)
        for j in range(13):
            x = W+.82+j*1.56
            h = 156+5.8*(x-W)/24.7
            if j%3 != 1:
                strip(x-.61,x+.61,x-.61,x+.61,138.6,h-.3,
                      glass(("32618c","6090b4","426f99","244d76")[j%4]),.06)
            if m.detail:
                strip(x-.77,x-.63,x-.77,x-.63,138.6,h-.22,STEEL,.13)
        strip(W,2.8,W,2.8,155.7,155.9,DARK,.14)

    # Roof deck and recessed mechanical court.
    m.cap(rectangle(-9.55,0,24.7,2*D),145,DARK)
    for x in (-14,-10,-6):
        m.box(x,0,145,3.4,12,2,metal("819299"))
    def span(x,z,u,h,tint):
        m.quad((x,-D,z),(u,-D,h),(u,D,h),(x,D,z),tint)

    joint = seam(148.8)
    span(joint,148.8,E,138.6,metal("887983"))
    span(2.8,156,joint,148.8,DARK)
    span(2.8,161.8,2.8,156,STEEL)
    # Sloped coping surrounds an open well, with deep inner walls.
    def roof(x):
        return 156+5.8*(x-W)/24.7

    for a,b,lo,hi in [(W,-16,-D,D),(-4.4,2.8,-D,D),(-16,-4.4,-D,-9.15),(-16,-4.4,9.15,D)]:
        m.quad((a,lo,roof(a)),(b,lo,roof(b)),(b,hi,roof(b)),(a,hi,roof(a)),metal("82929f"))
    well = rectangle(-10.2,0,11.6,18.3)[::-1]
    for (x,y),(u,v) in zip(well,well[1:]+well[:1]):
        m.quad((x,y,145),(u,v,145),(u,v,roof(u)),(x,y,roof(x)),DARK)
    for x, height, color, start, direction in ((W,156,BLUE,25.3,1),(E,138.6,BRONZE,37.6,-1)):
        wall = m.wall((x,direction*D),(x,-direction*D))
        wall.panel(D,start,2*D,height-start,color,0)
        for j in range(20):
            s = (j+.5)*D/10
            if direction>0:
                for k in range(3):
                    z = start+k*42
                    wall.panel(s,z,1.41,42,glass(("376591","719cbc","537ca5","244f75")[(j*7+k+j//3)%4]),.04)
            if m.detail:
                wall.panel(s-.75,start,.12,height-start,STEEL,.13)
        for i in range(44):
            z = 6+i*3.4
            if z<start or z+3>height:
                continue
            if direction<0 and i%4==1:
                wall.panel(D,z+.4,2*D,.85,glass("86a6b8" if i%3 else "3d3446"),.06)
            if m.detail:
                wall.panel(D,z,2*D,.17,DARK,.09)
            for j in range(10):
                if (j*11+i*17+i*j+direction*9+i*i+j*j)%37<6:
                    wall.panel((j+.5)*D/5,z+.6,2.18,2.15,window("7895a5"),.16)
    podium(m)


def podium(m):
    for x,w,h,paint in [(-24.15,4.5,25.3,metal("897e89")),(19.6,13.6,37.6,metal("987264"))]:
        ring = rectangle(x,0,w,2*D)
        m.prism(ring,0,h,paint,cap=metal("92979c"))
        for wall in m.walls(ring):
            if wall.length>20 and ((x<0) != (wall.a[0]<x)):
                continue
            n = round(wall.length/3.2)
            wall.panel(wall.length/2,.3,wall.length,5.4,glass("344d5a"),.06)
            for i in range(n):
                wall.panel((i+.5)*wall.length/n,0,.29,5.8,STEEL,.14)
            for i in range(7 if x>0 else 4):
                wall.row(n,7+i*4,2.15,1.6,lambda j: window("ab9990") if (j*7+i*3)%13<2 else glass("495667"))
            wall.box(wall.length/2,5.8,wall.length,.36,.42,STEEL)
    m.box(16.5,1,37.6,7.3,11.4,2.8,DARK)
    m.box(-4.55,0,-1,34.7,2*D,7,glass("304958"),top=False)
    lobby = m.wall((E,D),(W,D))
    for j in range(12):
        lobby.box((j+.5)*2.88,0,.32,.55,6,STEEL)
    lobby.box(24,4.4,15,4,.48,DARK,1.8)
    lobby.panel(24,4.45,14.9,.19,lit("ffd49a"),3.85)
    for s in (17,31):
        lobby.box(s,0,.3,.3,4.4,STEEL,3.4)
