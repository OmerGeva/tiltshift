"""Barton Springs Pool · Austin, Texas."""
from math import cos, sin
from art import (
    ashlar, curtain, glass, lit_stone, metal, pavers, rectangle, standing_seam, water,
    window,
)
from details import bench, boulder, lamp
from bridges import girder

PLACE = {'name': 'Barton Springs Pool',
 'at': [-97.77085498, 30.26378956],
 'angle': 10.17,
 'group': 'attraction',
 'order': 4,
 'view': [0, 10, 6, 17.482, 43, -32.17],
 'detail': 175,
 'replace': [[-39.8, 39.43, 3, 3]],
 'anchor': [1, -2, 8.4],
 'clear': [[-114, -4, 65, 22],
           [-66, -9, 66, 22],
           [-15, -6, 40, 22],
           [30, -3, 55, 28],
           [79, -2, 54, 33],
           [124, 0, 48, 42],
           [-38, 39, 82, 18]],
 'pierCut': [[-8, -20, 34, 23]]}


def build(m):
    stone=ashlar("d3c4a5")
    chalk=lit_stone("ece3ca")
    trim=metal("438579")
    glassy=window("517e82")
    tile=pavers("e3dac2")
    z=2.43
    # Pool banks follow different lines, with a natural shelf at the upper dam.
    south=[(-147,-11),(-133,-13),(-119,-16.8),(-104,-19.2),(-92,-19.9),(-80,-18.7),
           (-66,-22.1),(-52,-21.2),(-34,-19.65),(-19,-21.77),(-10,-20.6),
           (1,-15.4),(6,-15.05),(66,-18.95),(139,-22.13),(144.3,-22.22)]
    north=[(-143.1,11.38),(-121,7.24),(-93,3.13),(-92,1.9),(-46,1.06),
           (-44.75,-.7),(-1.8,7.98),(8.75,7.41),(17.7,9.77),(145.93,21.99)]
    ring=south+north[::-1]
    m.prism(ring,-3,z,stone,water("339b9a"))
    # Broad shallows meet the limestone bank next to the upstream dam.
    m.cap([(-146.92,-10.8),(-133,-12.9),(-119,-16.7),(-104,-19.1),
           (-95,-18.6),(-110,-12),(-122,-9),(-127,-1),(-132,2),(-133,8),(-142.86,11.27)],
          z+.038,water("76cfbb"))
    def walk(path,w,h,side):
        # Shallow retaining face, with the surveyed edge kept against the water.
        outside=[(x,y+w*side) for x,y in path]
        m.prism(path+outside[::-1],-2.1,h,stone,tile)
        if m.detail:
            for a,b in zip(path,path[1:]):
                girder(m,(*a,h+.019),(*b,h+.019),.27,.104,chalk)
    walk(north,4.48,z+.35,1)
    walk(south[10:],3.36,z+.45,-1)
    for x,y,d,a in [(-145.27,0,23.83,-.186),(145.3,-.1,45.41,-.045)]:
        m.box(x,y,-1.2,2.16,d,4.21,stone,a,top=chalk)
        for s in (-1,1):
            m.box(x-s*sin(a)*d*.49,y+s*cos(a)*d*.49,-.8,3.2,2.45,4.2,stone,a,top=chalk)
        if m.detail:
            for j in (-.37,0,.37):
                m.box(x-sin(a)*d*j,y+cos(a)*d*j,3.02,1.66,.67,.51,chalk,a)
    # A rounded entry between staggered changing wings on higher ground.
    for x,y,w,d,level in [(-62,43.82,45.5,18.52,8.81),(-10.31,33.18,30.4,19.07,8.74)]:
        a=.099
        plan=rectangle(x,y,w,d,a)
        m.prism(plan,.1,level,stone,"adb3a3")
        m.box(x,y,level,w+1.5,d+1.29,.37,chalk,a,top=standing_seam("76a399"))
        for wall in m.walls(plan):
            if wall.length>20:
                wall.row(round(wall.length/2.46),7.16,1.18,2.02,glassy)
                wall.box(wall.length/2,6.88,wall.length,.45,.27,trim)
    m.box(-32.3,35.91,.23,15.89,25.49,10.56,stone,.099,top="bdb6a4")
    m.column(-32.88,45.31,4.11,7.96,6.73,stone,26)
    m.column(-32.88,45.31,10.79,8.47,.42,chalk,26,cap=trim)
    m.column(-32.88,45.31,11.21,5.19,1.06,glass("72a6a2"),22)
    m.column(-32.88,45.31,12.27,5.53,.54,trim,22,upper=2.29)
    m.box(-33.3,23.29,5.1,8.62,1.7,4.87,curtain("598583"),.099)
    m.box(-33.7,21.88,9,13.8,4.11,.33,chalk,.099,top=trim)
    for x in (-39.16,-28.2):
        m.column(x,20.55,5.38,.34,3.65,stone,9)
    for j in range(13):
        m.box(-34.13,6.57+j*1.19,.17,13.83,1.24,2.91+.196*j,stone,.098,top=tile)
    for s in (-1,1):
        girder(m,(-34+6.7*s,6.2,3.42),(-34+6.7*s,21.6,5.84),.41,.48,chalk)
    # Cantilevered springboard, platform and aluminum rails on the south bank.
    m.prism([(-4.42,-19.3),(7.8,-15.2),(5.41,-10.88),(.71,-9.89)],-.2,3.24,stone,tile)
    m.box(2.7,-11.92,3.24,2.45,1.72,.77,trim)
    m.box(2.82,-10.17,4,1.23,5.47,.2,"d1ece4",-.12)
    for x in (1.6,3.8):
        m.rail([(x,-14.2,3.24),(x,-13.1,4.87),(x,-10.8,4.87),(x,-10.8,4.05)],.07,"e8f3e9",5)
    for x,y in [(-84,3),(-22,4.7),(21,11),(84,17.1),(59,-20.14),(115,-22.54)]:
        m.box(x,y,2.8,1.72,1.76,1.97,trim)
        m.box(x,y,4.72,1.91,1.78,.19,chalk)
        m.column(x+.12,y,4.88,.07,1.34,"eeeee1",6)
        m.column(x+.12,y,6.22,1.61,.57,"efeee3",10,.14,cap="dd5d3b")
        m.light(x,y,4.6,7.2,"ffd98e")
    if m.detail:
        for x in (-97,-66,-44,-15,18,51,106,127):
            y=1.15 if x< -44 else .67+.202*(x+43) if x<0 else 8.12+x*.094
            for u in (x-.45,x+.45):
                m.rail([(u,y+1,2.73),(u,y+.6,3.71),(u,y-.38,3.6),(u,y-.68,2.25)],.062,"dae3e4",5)
        for j in range(15):
            boulder(m,-130+j*5.21,-16.57-4.8*sin(j*.21),2.25,2.6,1.53,.76,j,"b8ab8c","cfbc9c")
        for x,y in ((-64,18),(-17,13),(19,19),(39,24),(110,24),(135,26)):
            with m.drape():
                bench(m,x,y,.21,3.24,.13)
                lamp(m,x+2.74,y,.25,3.9,"426959")
    for x in (-66,-40,-26,-11):
        m.light(x,24.37,7.6,9,"ffe3ac",True)
    for x in (-97,-56,-18,21,65,108):
        m.light(x,-5.5,2.98,13,"7ecfda")
