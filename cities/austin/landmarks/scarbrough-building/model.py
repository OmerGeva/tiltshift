"""Scarbrough Building · Austin, Texas."""
from art import ashlar, brass, curtain, glass, lit_stone, metal, rectangle, warm
from architecture import mechanical

PLACE = {'name': 'Scarbrough Building',
 'at': [-97.74338905, 30.26772132],
 'angle': -16.59,
 'group': 'building',
 'order': 70,
 'view': [0.16, 29.27, 15.12, 19.23, 40, -111.41],
 'detail': 67,
 'replace': [[-0.8, -0.03, 3, 3]],
 'anchor': [-2, 29.81, 41.67]}


def fenestration(m, plan, z, top, floors, pitch, pane, trim, *, arch=False, sides=None,
                 width=.55, height=.61, lintel=False, cornice=True):
    """Regular punched openings, keeping sills and recessed lights at street scale."""
    rise=(top-z)/floors
    for index,wall in enumerate(m.walls(plan)):
        if sides is not None and index not in sides:
            continue
        n=max(1,round(wall.length/pitch))
        step=wall.length/n
        w=min(width*step,1.73*height*rise if arch else step-.1)
        for i in range(floors):
            level=z+(i+.45*(1-height))*rise
            for j in range(n):
                u=(j+.5)*step
                if m.detail and (arch is True or (arch and i in arch)):
                    wall.arch(u,level,w,rise*height,pane,.078,6)
                else:
                    wall.panel(u,level,w,rise*height,pane,.078)
                if m.detail and lintel:
                    wall.panel(u,level-.12,w+.36,.16,trim,.14)
                    wall.panel(u,level+.044,.092,height*rise-.16,trim,.17)
        if cornice:
            wall.box(wall.length/2,top-.45,wall.length+.62,.53,.45,trim,.16)


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def build(m):
    cream=ashlar("dfcbb0")
    white=lit_stone("f1debc")
    black=metal("302e31")
    gold=brass("be9254")
    pane=warm("415968")
    mullion="796855"
    # Three receding roof levels behind the tower.
    for x,y,w,d,top in [(-.73,7.49,47.81,32.11,15.73),(-8.26,-15.19,33.32,13.88,13.39),
                        (-1.18,-32.32,46.63,21.77,9.9),(16.72,-15.41,16.34,14.54,9.64)]:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-2.51,top,"bb997c" if y<0 else cream,cap="ada69b")
        if m.detail:
            fenestration(m,plan,.1,top,3 if top>13 else 2,3.68,curtain("4b5b66"),"ead9c8",width=.67)
        else:
            fascia(m,plan,top-.31,.38,white)
    for x,y,z,w,d in [(-2.57,.86,15.73,7.4,22.53),(-15.77,10.27,15.73,5.56,8.1),
                       (-3.1,-28.16,9.9,6.89,6.98)]:
        mechanical(m,x,y,z,w,d,2.41,"a89b88","e1dbcd")
    block=rectangle(-.72,32.82,47.14,20.18)
    m.prism(block,-1.92,8.79,black)
    m.prism(block,8.79,33.63,cream,cap="928f84")
    for k,f in enumerate(m.walls(block)):
        n=3 if k%2 else 7
        pitch=f.length/n
        for j in range(n):
            s=(j+.5)*pitch
            if k in (1,2):
                storefront(m,f,s,.84,pitch-.94,5.23,4,gold,glass("365161"),entry=(1,2) if j==n//2 else ())
                f.box(s,6.32,pitch-.74,.23,1.3,black,.14)
                for v in (-1,1):
                    f.panel(s+v*(pitch/2-.53),1.04,.16,6.84,gold,.29)
                if m.detail:
                    for j0 in range(4):
                        a=s+(j0-1.5)*(pitch-.86)/4
                        f.panel(a,6.43,1.17,.98,warm("987954"),.33)
                        f.panel(a,6.56,.79,.69,"574537",.39)
                        f.panel(a,6.68,.33,.48,gold,.42)
                    if j%2:
                        m.light(*f.pt(s,3.87,1.4),4.21,"ffce8e")
            for i in range(6):
                z=9.38+i*3.95
                for a in (-1,0,1):
                    u=s+1.76*a
                    f.panel(u,z,1.48,2.76,pane,.11)
                    if m.detail:
                        f.panel(u,z+1.28,1.54,.094,mullion,.15)
                        f.panel(u,z-.15,1.67,.17,white,.2)
            f.box(j*pitch+.34,8.79,.68,.49,23.32,white,.09)
            if m.detail:
                for a in (-1,1):
                    f.box(j*pitch+.33+.24*a,8.95,.118,.18,22.8,cream,.34)
        for z,h,d,paint in [(7.78,.2,.43,gold),(8.06,.69,.62,white),(8.77,.23,.79,white),
                            (28.52,.27,.47,white),(32.23,.58,.73,white),(32.98,.64,.59,cream),
                            (33.62,.34,.81,white)]:
            f.box(f.length/2,z,f.length+d,d,h,paint)
    mechanical(m,-17.91,33.27,33.63,7.28,13.91,4.39,"b29879","f3d7b8")
    mechanical(m,1.02,30.92,33.63,9.92,10.25,2.43,"b7a894")
    m.box(-21.98,27.68,33.64,2.38,2.48,6.84,cream,top=white)
    for i in range(3):
        m.box(9.17+i*3.87,27.46,33.63,2.98,4.13,1.21,"afa69a",top="757c7c")
