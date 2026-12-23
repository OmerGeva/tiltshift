"""Kennedy Center colonnades and the three REACH pavilions."""
from art import rectangle, curtain, ashlar, washed, water, brass
from architecture import mechanical

PLACE = dict(
    name='John F. Kennedy Center for the Performing Arts',
    at=[-77.05559561, 38.8953717],
    angle=0,
    group='theater',
    order=40,
    detail=62,
    replace=[[-6.13, 32.82, 4, 4]],
    clear=[[-8, 60, 117, 216], [-4, -113, 74, 109]],
    view=[-7.0, 9.0, 10.0, 16.797, 66, 58],
)


marble = washed("f7eddd")
cap = "faf7ee"
base = ashlar("c9bca6")
bronze = brass("bc9e6e")
dark = curtain("435861")


def build(m):
    # The main terrace steps down toward the Potomac.
    m.box(-7,60,-11,110,296,13.47,base,top="ded6c2",bottom=False)
    m.box(-62,60,-10.6,31.51,212.26,10.65,base,top="d4ccbc",bottom=False)
    for s in (-1,1):
        m.box(50.16,60+89*s,-5.3,54.03,36,8.71,base,top="d3cfc3")
    for i in range(9):
        m.box(-60.21-i*1.35,60,.015,1.35,184,2.5-i*.27,"b7afa3",top=cap)
    m.box(-6.11,60,2.47,78.41,182.11,26.89,marble,top="dfd7c8")
    m.box(-6.11,60,29.36,91.44,192.02,1.48,marble,top="cfcac1")
    m.box(-6.11,60,30.84,92.36,193.02,.79,cap,top="b0aea9")
    for i,w in enumerate(m.walls(rectangle(-6.11,60,88.91,189.12))):
        n = 17 if i%2 else 8
        for j in range(n):
            s = j*w.length/n
            w.box(s,2.47,1.53,1.52,26.89,marble)
            if m.detail:
                w.box(s,3.2,1.83,1.78,.54,bronze)
                w.box(s,27.74,1.93,1.95,1.61,bronze)
            if j%2==1:
                m.light(*w.xy(s,1.51),4.1,9.61,"ffdb9a")
        w.box(w.length/2,28.33,w.length+.25,2.72,.91,bronze)
    for side,w in enumerate(m.walls(rectangle(-6.11,60,78.41,182.11))):
        if side%2:
            w.panel(w.length/2,3.15,176,7.51,dark,.143)
            for s in (w.length*.27,w.length*.72):
                w.box(s,3.06,13.3,1.38,23.87,dark,.33)
                if m.detail:
                    for j in range(6):
                        w.box(s+(j-2.5)*2.22,3,.21,.61,24.3,bronze,1.06)
        else:
            w.panel(w.length/2,4.17,51.4,19.74,dark,.11)
    for y,d in [(3.23,45),(60.42,48),(118.3,45)]:
        m.box(-5,y,31.63,66.2,d,2.42,"d1cabb",top="baafa1")
        mechanical(m,-9,y,34.05,31.82,d*.29,1.19,"c2bbac",vents=6)
    # The three independent REACH volumes emerge from a lower planted deck.
    lawn = [(-40,-117),(0,-205),(24,-192),(44,-149),(44,-81),(-40,-81)]
    m.prism(lawn,-10,.92,base,"a3c97c")
    for ring,h,shift in [
        ([(-23,-118),(-12,-146),(11,-138),(9,-107)],11.13,3.67),
        ([(14,-132),(27,-158),(44,-147),(44,-115)],13.48,-2.83),
        ([(-6,-186),(1,-204),(20,-195),(14,-172)],9.74,1.69)]:
        top = [(x+shift,y+3.54) for x,y in ring]
        m.prism(ring,.92,h,marble,cap,top)
        a,b = ring[:2]
        wall = m.wall(a,b)
        wall.panel(wall.length/2,1.37,wall.length*.89,5.33,dark,1.17)
        m.light(*wall.xy(wall.length/2,1.91),2.3,9.15,"ffe2b9")
    m.box(20,-96,.92,29.36,9.7,.29,base,top=water("6daba8"))
    for i in range(5):
        for x in (15,26,36):
            m.tree(x,-42-8.37*i,2.49,6.3+(i%3),"Prunus")
