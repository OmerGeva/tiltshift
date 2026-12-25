"""Methunion Manor, 399-415 Columbus Avenue. A flat brick apartment bar with an
off-centre lift shaft rising from the avenue face.

Local X runs northeast along Columbus Avenue, Y northwest to the rear court.
Zero is the front sidewalk. The rear court is about a metre lower.
"""
from art import brick, glass, metal, window, leaf

PLACE=dict(name="Methunion Manor, 405 Columbus Avenue",at=[-71.0770507,42.3446567],angle=47.4,
           group="building",view=[0,0,9,18.75,57,-68],detail=52,replace=[[0,0,24,8]])

WALL=brick("8f6c60")
SHAFT=brick("856257")
ROOF="59616a"
COPING="85898b"
FRAME="cfccc2"
SILL="b9ac9c"
STEEL=metal("b9c0c2")
PALE="c3c5c1"
PANES=[glass("3d4f5e"),glass("465a67"),glass("38495a")]
LAMPS=[window("6d685f"),window("66635d"),window("746d61")]
FENCE="8a7058"
SHRUB=leaf("59704a")
AWNING="8c3f37"

W,SOUTH,NORTH,DECK=30.21,-5.23,5.28,16.72
FLOOR,PITCH,FLOORS=1.25,2.7,6     # first sill, storey, storeys

# Offset from the middle, width, sill above the storey datum, height. Mirrored.
AVENUE=[(4.95,1.4,.2,1.3),(7.15,1.4,.2,1.3),(10.5,1.15,.5,1.0),(12.8,1.25,.5,1.0),
        (15.95,2.55,.15,1.35),(19.6,1.25,.5,1.0),(23.3,2.55,.15,1.35),(28.2,1.4,.3,1.2)]
COURT=[(4.95,2.1,.1,1.35),(7.8,1.15,.1,1.35),(10.3,1.15,.1,1.35),(16.4,1.2,.1,1.35),
       (20.0,2.3,.1,1.35),(24.4,1.2,.1,1.35),(27.9,1.2,.1,1.35)]


def facade(m,wall,bays,side):
    for floor in range(FLOORS):
        for k,(offset,wide,rise,high) in enumerate(bays):
            for hand in (-1,1):
                s=wall.length/2+hand*offset
                z=FLOOR+floor*PITCH+rise
                key=(floor*37+k*23+(hand+1)*29+side*17+floor*k*11)%31
                pane=LAMPS[key%3] if key<7 else PANES[key%3]
                if not m.detail:
                    wall.panel(s,z,wide,high,pane,.04)
                    continue
                wall.panel(s,z-.07,wide+.14,high+.14,FRAME,.03)
                # Occupied rooms light one sash. The other stays dark.
                half=wide/2-.035
                for j,x in enumerate((-wide/4-.0175,wide/4+.0175)):
                    dim=key<7 and wide<2 and j!=key%2
                    wall.panel(s+x,z,half,high,PANES[1] if dim else pane,.055)
                wall.box(s,z-.17,wide+.24,.16,.1,SILL,.06)


def rooftop(m):
    # Lift shaft, its taller southwest bay and the louvred unit on top.
    m.prism([(-2.7,-5.4),(-1.39,-5.4),(-1.39,-2.2),(-2.7,-2.2)],-.3,22.6,SHAFT,cap=ROOF)
    m.prism([(-1.39,-5.4),(.62,-5.4),(.62,-.73),(-1.9,-.73),(-1.9,-2.2),(-1.39,-2.2)],
            -.3,21.4,SHAFT,cap=ROOF)
    m.box(-2.1,-4.0,22.6,.95,1.5,.8,PALE)
    m.box(-1.0,-.36,DECK,1.65,.74,1.95,STEEL)
    m.box(-.95,1.1,DECK,1.75,1.55,.84,"b3a387")
    # Two vent curbs and one low conduit on posts, visible in the aerial view.
    for x in (-22.5,22.6):
        m.box(x,.2,DECK,1.0,1.0,.3,PALE)
        m.column(x,.35,DECK+.3,.17,1.08,STEEL,8 if m.detail else 5)
    run=[(-4.3,3.05,17.77),(-1.9,3.6,17.77),(-.1,3.7,17.77),(1.7,3.1,17.77)]
    m.rail(run,.09,PALE,5 if m.detail else 3)
    for x,y,z in run:
        m.box(x,y,DECK,.13,.13,z-DECK,STEEL)
        if m.detail:m.box(x,y,z-.1,.34,.34,.24,PALE)
    if m.detail:
        m.column(-28.4,3.3,DECK,.1,.42,PALE,6)
        m.box(-.35,-.72,DECK+.05,.05,.05,4.7,STEEL)
        for z in (22.72,22.92,23.12):
            m.box(-2.1,-4.0,z,1.0,1.55,.05,"8e9697")


def street(m):
    # Sloping entrance awning beside the shaft, with a dark recessed door.
    a,b,c,d=(.75,-5.3,4.0),(.75,-6.8,3.05),(3.65,-6.8,3.05),(3.65,-5.3,4.0)
    m.quad(a,b,c,d,AWNING)
    m.quad(d,c,b,a,AWNING)
    m.box(2.2,-6.79,2.82,2.9,.06,.25,AWNING)
    door=m.wall((-W,SOUTH),(W,SOUTH))
    door.panel(W+2.2,.05,2.3,2.65,PANES[2],.06)
    door.panel(W+1.68,.25,.75,2.05,LAMPS[1],.08)
    # Shallow access ramp and its rail lead southwest to the entrance.
    m.prism([(3.7,-6.6),(13.4,-6.6),(13.4,-5.3),(3.7,-5.3)],-.4,.22,"b9b3a6")
    m.rail([(3.8,-6.55,1.12),(13.3,-6.55,1.0)],.045,STEEL,4 if m.detail else 3)
    if m.detail:
        for i in range(7):
            m.box(3.8+i*9.5/6,-6.55,.2,.06,.06,.88,STEEL)
        for x in (1.02,2.2,3.38):
            door.panel(W+x,.05,.07,2.65,FRAME,.1)
    # Planting beds against the avenue wall.
    for x,w in ((-24.5,9.5),(-12.6,11.2),(19.4,8.8)):
        m.box(x,-6.15,-.3,w,1.0,.95,SHRUB)
    # Low fences enclose the ground floor yards on the lower rear court.
    m.box(-7.75,8.75,-1.6,38.5,.09,2.15,FENCE)
    for i in range(8):
        m.box(-27+i*5.5,7.0,-1.6,.09,3.45,2.15,FENCE)
    if m.detail:
        for x,r in ((-18.9,1.0),(-13.3,1.15),(-7.9,1.2),(-2.3,1.1)):
            m.ellipsoid(x,7.35,-.2,r,.95,1.35,SHRUB,8,5)


def build(m):
    ring=[(-W,SOUTH),(W,SOUTH),(W,NORTH),(-W,NORTH)]
    m.prism(ring,-1.7,DECK,WALL,cap=ROOF)
    front,_,rear,_=m.walls(ring)
    facade(m,front,AVENUE,0)
    facade(m,rear,COURT,1)
    for wall in m.walls(ring):
        wall.box(wall.length/2,DECK,wall.length+.12,.26,.12,COPING,-.07)
    rooftop(m)
    street(m)
