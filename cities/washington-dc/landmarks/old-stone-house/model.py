"""Georgetown fieldstone house and rear addition."""
from art import rectangle, masonry, shingle, warm, washed, brick
from architecture import steps
from details import sash, hip, shrub

PLACE = dict(
    name='Old Stone House',
    at=[-77.0603653, 38.90540126],
    angle=-0.49,
    group='landmark',
    order=54,
    detail=62,
    replace=[[-0.63, -0.56, 4, 4]],
    view=[-0.3, -1.4, 3.4, 20.858, 49, 36.49],
)


fieldstone = masonry("928675")
trim = washed("f4ead5")
slate = shingle("5b6064")
window = warm("474846")


def build(m):
    front = rectangle(0,-3.36,9.51,6.62)
    m.prism(front,-1.72,5.71,fieldstone)
    hip(m,0,-3.36,5.71,9.86,7.1,2.95,slate,ridge=9.86)
    m.box(-1.23,3.24,-1.7,7.01,6.8,6.44,fieldstone)
    hip(m,-1.23,3.24,4.74,7.11,7.14,2.37,slate,ridge=7.14)
    for i,w in enumerate(m.walls(front)):
        if i==2:
            continue
        c = w.length/2
        w.box(c,5.58,w.length+.3,.28,.19,trim,.11)
        if i:
            m.tri(w.pt(0,5.71),w.pt(w.length,5.71),w.pt(c,8.6),fieldstone)
            for s in [1.24,5.21]:
                sash(w,s,3.23,.84,1.53,window,trim,arched=False)
            continue
        for j in [-3,0,3]:
            sash(w,c+j,3.14,1.09,1.69,window,trim,arched=False)
        for s in (1.69,7.86):
            sash(w,s,.68,1.17,1.83,window,trim,arched=False)
            for sign in (-1,1):
                w.box(s+sign*.98,.74,.51,.13,1.82,trim,.12)
        w.box(c,.14,1.63,.25,2.34,trim,.06)
        w.panel(c,.15,1.19,2.11,"805531",.21)
        if m.detail:
            for j in (-1,1):
                for z in (.36,1.33):
                    w.panel(c+j*.28,z,.46,.74,"9e734f",.236)
        steps(w,c,.19,1.94,.96,.65,"aa9b8c",count=3)
        m.light(*w.xy(c,1.29),1.89,3.04,"ffbb69")
    for x in (-2.36,2.36):
        m.box(x,-5.53,6.01,1.5,1.73,1.47,trim)
        sash(m.walls(rectangle(x,-5.53,1.5,1.73))[0],.75,6.26,.97,1.13,window,trim,arched=False)
        hip(m,x,-5.53,7.48,1.67,1.92,.78,slate,ridge=1.92)
    for x,y,z in [(3.84,-3.31,9.51),(-3.62,4.28,7.27)]:
        m.box(x,y,4.54,.93,1.07,z-4.54,brick("925d50"))
        m.box(x,y,z,1.09,1.19,.19,fieldstone)
    rear = m.walls(rectangle(-1.23,3.24,7.01,6.8))[2]
    for s in (1.42,4.97):
        sash(rear,s,2.79,1.04,1.31,window,trim,arched=False)
    rear.box(3.52,.58,1.21,.23,1.97,"735845")
    for j in (-3.6,-1.51,1.48):
        shrub(m,j,7.44,.49,.58)
