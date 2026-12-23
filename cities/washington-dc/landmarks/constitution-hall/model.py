"""Constitution Hall’s monumental west entrance."""
from art import rectangle, ashlar, warm, washed, metal, glass
from architecture import portico, bays
from details import hip, flag

PLACE = dict(
    name='DAR Constitution Hall',
    at=[-77.04112667, 38.89394801],
    angle=0,
    group='theater',
    order=73,
    detail=62,
    replace=[[-3.28, -0.01, 4, 4]],
    view=[-3.41, 0.0, 10.94, 18.343, 49, 62],
)


stone = ashlar("e4d5bc")
trim = washed("f5e8d2")
copper = metal("889489")
window = warm("3b4b58")


def build(m):
    hall = rectangle(-3.83,0,63.43,56.68)
    m.prism(hall,-3.41,17.86,stone,copper)
    for i,w in enumerate(m.walls(hall)):
        c = w.length/2
        for z in (2.31,14.93,17.26):
            w.box(c,z,w.length+.57,1.04,.75,trim,.24)
        count = round(w.length/6.27)
        for j in range(count):
            s = w.length*(j+.5)/count
            w.panel(s,3.31,5.05,10.81,"c8baa6",.06)
            w.panel(s,3.54,4.66,10.33,"e5d9c3",.13)
            if i==3 or j in (1,2,count-2,count-3):
                w.arch(s,2.44,3.77,8.23,window,.25)
                w.panel(s,2.44,.22,6.31,trim,.33)
            if m.detail:
                w.panel(s,1.01,3.7,.9,"847467",.05)
    west = m.walls(hall)[3]
    portico(west,28.34,2.45,34.21,4.11,12.57,8,stone,trim,run=5.94,drop=2.29,
            roof=copper,radius=.83)
    for sign in (-1,1):
        m.box(-3.57,28.99*sign,-3.21,28.02,3.36,17.66,stone,top=copper)
        m.light(-40.52,10.16*sign,5.34,9.73,"ffd79e")
    m.box(-3.83,0,17.86,51.16,43.34,1.39,stone,top=copper)
    hip(m,-3.83,0,19.25,51.49,43.68,3.08,copper)
    for j in (-1,0,1):
        m.box(-3.83+j*8.81,0,21.01,7.44,15.11,1.29,trim,top=glass("99afb7"))
    bays(m,(33.19,-2.74,10.72,11.65),1.42,11.78,stone,trim,window,floors=2,sides=[0,2])
    flag(m,-36.61,0,17.99,7.91,.83)
