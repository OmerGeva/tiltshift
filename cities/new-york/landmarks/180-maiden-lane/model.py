"""180 Maiden Lane, faceted curtain wall above four flared glass skirts."""
from math import atan2
from art import along, curtain, edges, glass, metal, silvered, warm

PLACE = dict(name="180 Maiden Lane", at=[-74.00546903, 40.70525321],
             angle=0, group="tower", detail=92, view=[0, 0, 89, 17.1, 57, -67],
             anchor=[0, -3, 182], replace=[[0, 0, 8, 8]])

# Each long facade leads into a chamfer with a dogleg at either end.
PLAN = [
    (15.5,22.9), (-13.1,24.2), (-14.1,23.4), (-15.6,23.4), (-23.4,15.9), (-23.5,14.6),
    (-24.5,13.8), (-25.7,-14.7), (-24.7,-15.8), (-24.8,-17.4), (-17.4,-24.9), (-15.8,-24.9),
    (-14.8,-26), (13.2,-27.1), (14.2,-26.2), (15.9,-26.1), (23.6,-19.1), (23.5,-17.8),
    (24.4,-16.8), (25.6,11.9), (25.2,12.4), (25.2,14), (17.7,22.1), (16.2,22)]
PORTALS = [((6.9,34.1),(-3.6,34.4),6.2), ((-35.8,5.3),(-35.7,-6.2),4.4),
           ((-7.7,-33.6),(5.8,-34.6),12.3), ((36,-7.9),(36,2.4),11.3)]
PLANT = [(6.6,11),(-5.9,11.4),(-9.2,8.3),(-9.9,-13.7),(-7.1,-16.7),
         (5.8,-17.1),(8.8,-14.4),(9.9,7.4)]
WELL = [(-11.2,4.1),(-21.1,4.4),(-21.6,-12.4),(-11.7,-12.7)]
VENT = [(15.2,-6.3),(12,-6.2),(11.6,-16),(14.6,-16.1)]
FRAME = metal("233d48")


def panel(m, a, b, z, top, paint):
    m.quad((*a,z), (*b,z), (*b,top), (*a,top), paint)


def entrance(m, a, b, left, right, height):
    # Low portal and a gridded skylight rising to the shadow under the slab.
    z = 4
    for p,q in [(a,left),(left,right),(right,b)]:
        panel(m,p,q,-.6,z,silvered("497f89"))
    m.quad((*left,z), (*right,z), (*b,height), (*a,height), glass("60959f"))
    for p,q in [(a,left),(right,b)]:
        peak = a if p == a else b
        m.tri((*p,z), (*q,z), (*peak,height), glass("376773"))
    panel(m,a,b,height,16.2,glass("152f3d"))
    angle = atan2(right[1]-left[1],right[0]-left[0])
    x,y = along(left,right,.5)
    m.box(x,y,3.64,9,1.8,.42,FRAME,angle)
    for t in (.28,.72):
        x,y = along(left,right,t)
        m.box(x,y,0,2.1,.55,3.6,warm("92b6b3"),angle)
    for t in (.32,.68):
        x,y = along(a,b,t)
        m.box(x,y,height,1.4,.9,16.2-height,glass("427584"),angle)
    if m.detail:
        for i in range(9):
            p,q = along(left,right,i/8),along(a,b,i/8)
            m.beam((*p,z),(*q,height),.13,metal("57818a"),4)
            m.beam((*p,0),(*p,z),.095,FRAME,4)
        for i in range(1,6):
            t = i/6
            h = z+(height-z)*t
            m.beam((*along(left,a,t),h),(*along(right,b,t),h),.13,metal("57818a"),4)


def build(m):
    blue = curtain("276277")
    green = curtain("387884")
    for i,(a,b) in enumerate(edges(PLAN)):
        side = i%6
        if side == 0:
            entrance(m,a,b,*PORTALS[i//6])
            panel(m,a,b,16.2,166.9,blue)
        elif side == 3:
            panel(m,a,b,-.6,16.2,silvered("397989"))
            panel(m,a,b,16.2,166.9,green)
        else:
            panel(m,a,b,-.6,142.3,glass("326b79"))
            panel(m,a,b,142.3,166.9,glass("132e3d"))

    m.cap(PLAN,166.9,"839297",[WELL,PLANT,VENT])
    m.cap(WELL,160.5,"43555a")
    m.sides(WELL[::-1],160.5,WELL[::-1],166.9,"536369")
    # Broad grille above the plant enclosure, divided by pale metal uprights.
    m.prism(PLANT,166.9,175,"828988",cap=False)
    m.sides(PLANT,175,PLANT,179.5,glass("485961"))
    m.prism(PLANT,179.5,182,"929999",cap="bec3bd")
    m.prism(VENT,166.9,172.5,FRAME,cap="acb7b9")
    if m.detail:
        for x in (-3.8,3.8):
            for y in (-10,-3,4):
                m.column(x,y,182,2.55,.32,FRAME,12)
                m.column(x,y,182.32,2.12,.08,"3c484d",12)
        for y in (-11,-5,1):
            m.box(-16.4,y,160.5,7,4,3,"78878a",-.036)
        for a,b in edges(PLANT):
            for t in (0,.5):
                x,y = along(a,b,t)
                m.box(x,y,175,.52,.52,4.5,"99a6aa")
