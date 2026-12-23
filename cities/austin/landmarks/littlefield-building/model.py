"""Littlefield Building · Austin, Texas."""
from art import ashlar, brass, brick, curtain, lit_stone, metal, rectangle, warm
from details import roundel
from architecture import facade, mechanical

PLACE = {'name': 'Littlefield Building',
 'at': [-97.74220925, 30.26842629],
 'angle': -18.46,
 'group': 'building',
 'order': 71,
 'view': [-2, -28.31, 17.69, 19.23, 46, 67.46],
 'detail': 67,
 'replace': [[-1.0, -0.53, 3, 3]],
 'anchor': [-1, -27.26, 46.24]}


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
    stone=ashlar("e1d5bc")
    trim=lit_stone("f3e5c9")
    bone="f9edcf"
    beige=brick("b6a387")
    glasswork=warm("414c52")
    bronze=metal("6f593f")
    # Preserve the low row and much taller rear slab in this continuous record.
    m.box(-5.21,1.48,-2.54,39.11,33.19,12.16,brick("ad7a5e"),top="9d9a91")
    for j in range(4):
        f=m.wall((-24.79,17.91-j*8.22),(-24.79,9.72-j*8.22))
        storefront(m,f,4.09,.48,7.39,4.38,4,bronze,glasswork,entry=(2,))
        f.row(3,5.83,2.57,1.66,glasswork)
        f.box(4.08,9.34,8.1,.39,.56,trim)
    m.box(-18.51,29.03,-1.55,12.63,22.45,14.52,stone,top="989487")
    fenestration(m,rectangle(-18.51,29.03,12.63,22.45),1.62,12.97,3,2.26,glasswork,trim,sides=(2,3))
    facade(m,rectangle(6.38,29.44,36.57,21.66),-2,100.69,curtain("758593"),"b39c89",bay=3.24,pier=.55,floors=26,belt=1.15,crown="c2b6a3",cap="a09f96")
    mechanical(m,4.43,29.03,100.69,15.2,9.16,1.62,"bdb3a4")
    # Chamfered bank portal facing the intersection.
    plan=[(-20.17,-40.86),(24.39,-40.86),(24.39,-15.07),(-24.55,-15.07),(-24.55,-36.41)]
    m.prism(plan,-2.08,8.26,stone)
    m.prism(plan,8.26,29.41,beige)
    m.prism(plan,29.41,38.47,stone,cap="aaa79e")
    for k,f in enumerate(m.walls(plan)):
        n=(9,5,10,4,1)[k]
        span=f.length/n
        for j in range(n):
            s=(j+.5)*span
            if k==4:
                f.arch(s,.61,4.94,7.12,trim,.14)
                f.arch(s,.61,4.28,6.47,glasswork,.24)
                f.panel(s,.64,3.42,4.55,bronze,.33)
                f.panel(s,.64,.14,4.56,bone,.39)
                f.box(s,5.19,5.47,1.34,.21,bronze,.61)
                m.light(*f.pt(s,4.87,1.13),6.45,"ffdba4")
            elif k in (0,3):
                f.arch(s,.81,span*.72,6.51,glasswork,.09)
                f.box(s,4.94,span*.76,.35,.22,trim,.17)
                f.box(s,.82,.12,.22,4.18,bronze,.16)
                if j%3==0:
                    m.light(*f.pt(s,2.41,1.4),4.91,"ffdca4")
            else:
                f.panel(s,1.12,span*.63,5.49,glasswork)
            for t in range(5):
                z=8.97+t*4.11
                for sign in (-1,1):
                    a=s+sign*span*.167
                    f.panel(a,z,span*.279,2.68,glasswork,.094)
                    if m.detail:
                        f.panel(a,z+1.48,span*.279,.104,trim,.154)
                if m.detail:
                    f.box(s,z-.22,span*.73,.33,.25,trim,.14)
            for z in (30.62,34.34):
                for sign in (-1,1):
                    f.panel(s+sign*span*.166,z,span*.258,2.59,glasswork,.094)
            f.box(j*span+.09,8.47,.87,.66,20.15,stone,.26)
            for z,height,w in [(8.69,.7,1.27),(27.37,.29,1.18),(27.77,.65,1.46)]:
                f.box(j*span+.09,z,w,.98,height,trim,.29)
            if m.detail and k in (0,3,4):
                for a in (-.47,0,.47):
                    roundel(f,j*span+.09+a,28.09,.214,beige,trim,.81,.084,8)
        for z,h,d in [(7.22,.85,.81),(8.19,.34,1.37),(28.62,.59,1.14),(29.33,.82,2.26),(33.6,.39,.5),(37.48,.42,.97),(38.03,.58,1.42)]:
            f.box(f.length/2,z,f.length+d*.79,d,h,trim)
        if m.detail:
            for j in range(n*4):
                f.box((j+.5)*span/4,29.94,.41,1.78,.63,bone,.17)
    mechanical(m,9.41,-22.49,38.47,25.66,11.49,4.28,"b4a797","ddd2bc",vents=3)
    mechanical(m,-17.96,-28.86,38.47,7.46,15.76,2.19,"ad9b84")
    m.box(2.39,-32.37,38.47,7.34,6.01,1.94,"b2a387",top="7f7971")
