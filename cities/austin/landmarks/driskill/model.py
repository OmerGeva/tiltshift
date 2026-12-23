"""The Driskill · Austin, Texas."""
from art import ashlar, brass, brick, lit_stone, masonry, metal, rectangle, window
from details import pediment, roundel
from architecture import arcade, mechanical
from skyline import tower

PLACE = {'name': 'The Driskill',
 'at': [-97.74165861, 30.26824782],
 'angle': -17.86,
 'group': 'building',
 'order': 5,
 'view': [0, -3, 17, 18.3, 38, -10.14],
 'detail': 67,
 'replace': [[-0.91, 1.82, 3, 3]],
 'anchor': [-16, 26, 51]}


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


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def build(m):
    red=brick("b25a42")
    rust=masonry("994635")
    light=lit_stone("efc89f")
    brown=ashlar("bc825f")
    pane=window("353f47")
    roof="9e8b7f"
    # Chamfered street corners and a deep ground-floor arcade.
    plan=[(-20,-40.1),(20,-40.1),(24,-36.1),(24,6.6),(-24.6,6.6),(-24.6,-35.5)]
    arcade(m,plan,5.92,brown,pane,bay=4.98,margin=.23,arch=True)
    m.prism(plan,5.92,22.2,red,roof)
    for j,w in enumerate(m.walls(plan)):
        n=round(w.length/5)
        for h in (5.92,10.4,14.48,18.2,21.29):
            w.panel(w.length/2,h,w.length,.32 if h<20 else .54,light,.19)
        for i in range(n):
            pitch=w.length/n
            u=(i+.5)*pitch
            for z,wd,h in [(6.33,2.45,3.58),(10.79,2.06,3.26),(14.9,1.92,2.73)]:
                w.arch(u,z,wd,h,pane,.08,6 if m.detail else 3)
                if m.detail:
                    w.panel(u,z,.11,h-.32,light,.15)
                    w.panel(u,z-.1,wd+.43,.21,light,.17)
            for side in (-1,1):
                if m.detail:
                    w.arch(u+side*.87,18.61,1.23,2.25,pane,.093,5)
            if m.detail and i:
                w.box(i*pitch,5.94,.46,.39,15.8,rust,.13)
                w.box(i*pitch,21.72,.93,.8,1.08,brown,.1)
        w.box(w.length/2,22,w.length+.35,.7,.37,light,.14)
    # Projecting vestibule and a pair of smaller pedimented fronts.
    for j in (0,2,4):
        w=m.walls(plan)[j]
        u=w.length/2 if not j else (23 if j==2 else 19)
        deep=3.55 if not j else 1.17
        w.box(u,0,10.72,deep,23.6,red,deep/2)
        for z,h in ((.3,5.1),(6.02,4.1),(10.6,3.62),(14.7,3.1),(18.6,3.21)):
            for dx in (-2.22,0,2.22):
                w.arch(u+dx,z,1.84 if z>7 else 2.05,h,pane,deep+.076,7)
            w.box(u,z+h+.05,11.15,.97,.38,light,deep+.12)
        for dx in (-4.57,4.57):
            w.box(u+dx,0,1.17,.91,24.6,brown,deep+.12)
            w.box(u+dx,24.6,1.51,1.36,.67,light,deep+.12)
        pediment(w,u,23.52,11.8,4.26,rust,light,deep+.35)
        if m.detail:
            roundel(w,u,24.95,1.01,brass("aa7c54"),light,deep+.55)
            canopy(m,w,u,5.11,8,deep+3.44,metal("4e4137"),"836653")
    m.box(0,-13.4,22.2,45.7,11.7,3.4,rust,top=roof,bottom=False)
    m.box(0,-25.1,22.2,11.4,22.2,3.2,red,top=roof,bottom=False)
    for x in (-21.5,21.5):
        m.column(x,-13.4,25.6,2.76,3.26,brown,8,.98)
    m.box(-.43,25,-3.7,49.4,36.8,14.6,"d7b78f",top="c7b499",bottom=False)
    arcade(m,rectangle(-.4,39,49.7,9.1),5.85,brown,pane,bay=4.9,arch=True,sides=[1,2,3])
    fenestration(m,rectangle(-.43,25,49.4,36.8),5.98,10.9,1,3.3,pane,light,sides=[1,2,3])
    m.box(7.55,15.4,10.9,29.4,17.22,10.78,red,top="bbb0a1",bottom=False)
    fenestration(m,rectangle(7.55,15.4,29.4,17.22),10.9,21.68,3,3.42,pane,light,sides=[0,1,2])
    # The high hotel rooms run along the western edge of the lot.
    tower=rectangle(-16.96,26.14,16.17,32.1)
    m.prism(tower,10.9,46,brick("d5ad88"),"aa9e91")
    fenestration(m,tower,10.95,46,10,3.19,pane,light,arch=[9],width=.49,lintel=True)
    for z in [11,41.83,45.1]:
        fascia(m,tower,z,.53,light,.18)
    for y in (15,37.4):
        m.box(-17.63,y,46,14.2,8.7,3.5,brown,bottom=False,top="b4aa9b")
        if m.detail:
            mechanical(m,-19,y,49.5,9.2,4.75,2.9,metal("8c8981"))
    for x in [-17,17]:
        m.light(x,-41,5.8,10.6,"ffbd71",True)
