"""Austin Central Library · Austin, Texas."""
from art import ashlar, curtain, glass, lit_stone, metal, pavers, rectangle, turf
from architecture import arcade, facade
from bridges import girder

PLACE = {'name': 'Austin Central Library',
 'at': [-97.75175218, 30.26595391],
 'angle': -17.8,
 'group': 'building',
 'order': 10,
 'view': [-2, -1, 15, 18.408, 50, -14.2],
 'detail': 67,
 'replace': [[-4.43, 1.72, 3, 3]],
 'anchor': [3, 3, 37]}


def build(m):
    sandstone=ashlar("d1b684")
    chalk=lit_stone("eddfc2")
    grey=metal("737f86")
    screen=metal("a9b2b4")
    deep=metal("535b61")
    lime=curtain("62909a")
    copper=metal("b45839")
    base=[(-37.25,-35.5),(4,-30.5),(28.5,-32.5),(28.5,-11.6),(21.5,-11.6),
          (21.5,5.3),(29,4.7),(37.1,29.3),(16.3,36),(-37.25,36)]
    arcade(m,base,6.74,sandstone,glass("406069"),bay=6.86)
    plan=[(-36.9,-32.84),(4,-30.3),(21.5,-31.6),(21.5,9.4),(27.2,9.4),
          (33,28.4),(15.74,34.38),(-36.9,34.38)]
    facade(m,plan,6.74,28.88,lime,deep,bay=2.34,pier=.18,floors=5,belt=.49,cap="c6b499")
    # Carved limestone bookends and the long aluminum shade on West Avenue.
    for x,y,w,d,h in [(-33.1,-6.55,9.55,53.4,29.61),(-25,27.9,24.67,15.1,30.31),
                      (15.8,-24.4,13.55,15.22,27.64)]:
        m.box(x,y,6.74,w,d,h-6.74,sandstone,bottom=False,top="bab8af")
        for wall in m.walls(rectangle(x,y,w,d)):
            if wall.length>13:
                for z in (9.6,14.05,18.6,23.12):
                    wall.panel(wall.length/2,z,wall.length-3.12,1.4,glass("365563"),.084)
    for i in range(9):
        y=-24+i*4.7
        m.box(-38.18,y,8.1,.64,3.73,18.62,screen,bottom=False)
        if m.detail:
            for j in range(12):
                m.box(-38.66,y,9.4+j*1.39,.54,3.72,.24,grey)
    for i in range(5):
        z=6.74+i*4.38
        m.box(24.83,-22.17,z,7.45,20.61,.46,grey,top="cfb89b")
        m.box(25.2,-32.29,z+.47,7.64,.14,1.18,glass("598290"))
        m.box(28.42,-22.16,z+.47,.14,20.61,1.18,glass("598290"))
        if m.detail:
            for j in range(5):
                y=-6.21+j*3.06
                m.box(23.82,y,z,4.9,.38,3.96,screen,-.34)
    # Bright exterior circulation tower at the creek.
    for y in (-10.6,-1.9):
        for x in (22.7,27.6):
            m.box(x,y,.12,.37,.37,26.45,copper)
    if m.detail:
        for j in range(6):
            a,b=(-10.6,-1.9) if j%2==0 else (-1.9,-10.6)
            z=.33+4.36*j
            girder(m,(25.18,a,z),(25.18,b,z+4.36),3.52,.54,copper)
            for x in (23.47,26.88):
                m.wire((x,a,z+1.3),(x,b,z+5.66),.16,copper)
    # Offset, sheltering roof on slender outriggers above the reading garden.
    m.box(-4,24.5,29.72,71.6,25.47,1.34,grey,top="b9bebd")
    m.box(-32,-7.24,29.62,15.7,39,.97,grey,top="bac3c6")
    roof=rectangle(2.41,6.34,42,22.15)
    facade(m,roof,28.88,35.82,glass("84b1be"),chalk,bay=3.1,pier=.36,cap="cbd2d0")
    m.box(2.41,6.34,35.85,44.2,24.4,.77,deep,top=glass("6d959e"))
    for x in range(-18,24,3):
        m.box(x,6.34,36.63,.23,24.5,.23,screen)
    m.box(-4.8,-18.85,28.89,36,17.9,.18,pavers("b8a181"),top=turf("7a9a5c"),bottom=False)
    for j in range(5):
        m.tree(-17.1+6.8*j,-12.1,29.1,3.33+(j%2)*1.92,"oak")
    for i in range(8):
        x=-19+i*4.48
        m.box(x,-25,29.12,.31,.32,4.78,grey)
        m.box(x,-24.95,33.9,4.31,6.42,.24,metal("29445e"),top=glass("425f7d"))
        if m.detail:
            for y in (-26.6,-25,-23.4):
                m.box(x,y,34.141,4.31,.086,.087,screen)
    for x in (-24,-6,12):
        m.light(x,-31.2,5.6,12,"ffbd76")
