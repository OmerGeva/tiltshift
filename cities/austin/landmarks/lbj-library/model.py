"""LBJ Presidential Library · Austin, Texas."""
from math import pi
from art import ashlar, lit_stone, metal, pavers, rectangle, turf, window
from details import bench
from architecture import facade, mechanical

PLACE = {'name': 'LBJ Presidential Library',
 'at': [-97.7292228, 30.28589782],
 'angle': -14.86,
 'group': 'building',
 'order': 16,
 'view': [-4, 0, 11.5, 18.414, 59, 127.86],
 'detail': 67,
 'replace': [[-0.0, 0.0, 3, 3]],
 'anchor': [0, 0, 27]}


def build(m):
    stone=ashlar("ebe3cd")
    thin="cfc6af"
    white=lit_stone("fff5db")
    dark=metal("282b2e")
    glasswall=window("253443")
    # Broad platform carried across the fall in grade.
    m.box(-3.5,0,-10,71.13,83,10.28,thin,bottom=False,top=pavers("dbd4be"))
    for j in range(15):
        m.box(-50.5+j*.78,0,-11,.84,37.81,6.53+j*.33,thin,top="e5dcc7",bottom=False)
    for sign in (-1,1):
        m.box(-43.8,sign*26,-9.41,10.8,14.06,9.67,stone,top=turf("69834c"),bottom=False)
        m.box(-43.8,sign*18.94,-9.56,11.6,1.17,10.61,white,bottom=False)
        m.box(-28,sign*26.67,.29,11.4,13.33,.47,white,top=turf("829b58"),bottom=False)
        for j in range(3):
            m.tree(-29.16+2.34*j,sign*(23+j*3.6),.79,5.75+j*.68,"oak")
    # A narrow entrance below the tower's restrained travertine casing.
    facade(m,rectangle(0,0,29.46,58.4),.28,5.62,glasswall,dark,bay=2.36,pier=.13)
    for y in (-21.3,21.3):
        m.box(.76,y,.28,35.79,19.05,5.34,stone,bottom=False,top=False)
    main=rectangle(0,0,37.3,62.59)
    m.prism(main,5.62,20.84,stone,bottom=True)
    for j,w in enumerate(m.walls(main)):
        if m.detail:
            for k in range(1,round(w.length/3.11)):
                w.panel(3.11*k,5.72,.045,14.99,thin,.052)
            for z in (9.43,13.28,17.06):
                w.panel(w.length/2,z,w.length,.044,thin,.048)
        if j%2:
            for sign in (-1,1):
                w.box(w.length/2+27.82*sign,20.84,6.96,2.57,4.35,stone,-1.285)
        else:
            w.box(w.length/2,20.84,w.length,2.64,4.35,stone,-1.32)
    facade(m,rectangle(0,0,32.32,56.58),20.84,25.19,glasswall,dark,bay=2.55,pier=.13,cap=False)
    m.prism(main,25.19,26.62,white,"c9c5b8",bottom=True)
    m.box(-2.64,0,26.62,18.58,39,1.07,thin,bottom=False,top="bab7ab")
    mechanical(m,-5.68,4.4,27.69,7.74,11.14,1.46,metal("8f928f"))
    for y in (-25,-15,-5,5,15,25):
        m.light(-19.22,y,1.04,10.5,"ffdb9b")
        m.light(19.22,y,1.04,10.5,"ffdb9b")
    if m.detail:
        for y in (-12,12):
            for x in (-30,-25):
                bench(m,x,y,.3,3.8,pi/2)
