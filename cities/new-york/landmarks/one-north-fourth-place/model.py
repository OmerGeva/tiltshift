"""1 North Fourth Place. Offset bays of glass between silver fins."""
from art import glass, metal, warm, pavers, rectangle, water, washed

PLACE = dict(name="1 North Fourth Place", at=[-73.96485218,40.71976468], angle=-39,
             group="building", order=18, anchor=[0,-1,137],
             view=[-2,-2,66,17.46,62,96], replace=[[0,0,32,27]], detail=84)
CLOUD = ("d8ddd9","e9e7e2","ece9de","c6d0d2","d9d5cc","edf1ec")
GLASS = glass("7794a5")
STEEL = metal("abbcc5")
FADE = metal("738593")
SLATE = "52636f"
ROOM = warm("7392a6")


def facade(m, ring, top, levels, base=4.93):
    m.prism(ring,-.84,top,GLASS,cap=pavers("c3c5c0"))
    for side,w in enumerate(m.walls(ring)):
        # Horizontal glazing joints run behind the deeper silver fins.
        bays = max(1,round(w.length/2.87))
        dx = w.length/bays
        dz = (top-base)/levels
        for i in range(bays):
            s = (i+.5)*dx
            silver = CLOUD[(i*7+i//3+side*13)%len(CLOUD)]
            width = dx*(.49 if (i+side)%3 else .36)
            if m.detail:
                w.box(s,base,width,.29,top-base,silver,.11)
                w.panel(i*dx,base,.084,top-base,SLATE,.125)
            else:
                w.panel(s,base,width,top-base,silver,.19)
            for j in range(levels):
                if (i*19+j*41+i*j*7+side*17)%53 < 11:
                    xpos = i*dx+dx*.23
                    w.panel(xpos,base+j*dz+.43,.43*dx,dz-.55,ROOM,.071)
            if m.detail:
                w.box(s,-.48,.6,.42,base+.48,STEEL,.19)
                w.panel(i*dx+dx*.2,.38,.45*dx,3.93,ROOM,.085)
        for j in range(levels):
            z = base+j*dz
            w.panel(w.length/2,z,w.length,.41,SLATE,.087)
            if m.detail:
                w.panel(w.length/2,z+.37,w.length,.105,FADE,.154)
        w.box(w.length/2,top-.66,w.length+.23,.35,.66,STEEL,.116)


def build(m):
    # The top four storeys step in at opposite corners.
    tower = [(-21.3,-12.2),(8,-12.2),(8,-5.9),(13.9,-5.9),
             (13.9,10.5),(-14,10.5),(-14,4.2),(-21.3,4.2)]
    facade(m,tower,123.3,40)
    facade(m,[(8,-12.2),(22.4,-12.2),(22.4,3.2),(13.9,3.2),
              (13.9,-5.9),(8,-5.9)],110.27,36)
    facade(m,[(-25.2,-3.6),(-21.3,-3.6),(-21.3,4.2),(-14,4.2),
              (-14,10.5),(-25.2,10.84)],110.7,36)
    # Split mechanical penthouse behind a low parapet.
    m.box(-13.26,-3.84,123.3,12.68,12.93,3.66,STEEL,top="afb6b2",bottom=False)
    for x,z in ((-5.58,130.21),(5.35,129.91)):
        m.box(x,-1.75,123.3,6.13,6.71,z-123.3,FADE,top="cdd1c7",bottom=False)
        for w in m.walls(rectangle(x,-1.75,6.13,6.71)):
            if m.detail:
                for i in range(7):
                    w.panel(w.length/2,z-1.97+i*.23,w.length*.84,.113,SLATE,.072)
        m.column(x,-1.75,z,.17,.3,washed("ff6447"),6)
    # The podium follows the lot edge, including the small southern wedge.
    facade(m,[(-6.7,-19.6),(70.1,-19.92),(70.1,-10.5),(22.4,-10.5),
              (22.4,-12.2),(-6.7,-12.2)],12.64,2,4.18)
    m.box(28.86,-14.27,12.64,12.92,7.46,5.93,FADE,top="c6c7c1",bottom=False)
    wedge = [(-32.3,-6.4),(-20.6,-30.2),(-15.6,-30.8),(-13.8,-12.2),
             (-21.3,-12.2),(-21.3,-6.4)]
    m.prism(wedge,-.72,6.58,GLASS,cap=pavers("cbc6b9"))
    for w in m.walls(wedge):
        count = max(1,round(w.length/2.49))
        for i in range(count):
            w.box(i*w.length/count,-.5,.29,.36,7.23,"d4d4cf",.14)
        w.box(w.length/2,6.28,w.length,.45,.42,STEEL,.13)
    pool_deck = [(-35.1,-3.6),(-25.2,-3.6),(-25.2,10.84),(-14,10.5),
                 (10.4,10.5),(8.9,28.1),(-37,24.4)]
    m.prism(pool_deck,-1,8.17,GLASS,cap=pavers("d4cab5"))
    m.edge(pool_deck,8.24,.164,"f3f0dd",4)
    m.box(-13.7,18,8.18,22.6,5.68,.14,"f6f1e4",top=water("55bcca"))
    if m.detail:
        for i in range(7):
            m.tree(-32.3,1.8+3.22*i,8.17,3.16+i%3*.39,"oak")
            m.box(-23+i*3.1,22.35,8.19,1.15,2.12,.26,"f7f3ee")
        for i in range(4):
            m.tree(4.32,12.61+3.91*i,8.17,3.78,"oak")
        for w in m.walls(pool_deck):
            for j in range(round(w.length/3.2)):
                w.box(j*3.2,-.4,.42,.47,8.75,"dbdedb",.12)
    for x,y in ((-29,-13),(-36,15),(-5,26),(30,-20),(56,-20)):
        m.light(x,y,4.15,8.5,"ffd69d")
