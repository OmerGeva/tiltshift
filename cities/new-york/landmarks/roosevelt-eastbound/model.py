"""Island-bound car. All heights use the station survey datum."""
from ropeway import cabin, elevation, travel

A,B=(0,90.53),(318.83,69.27)
SAG,START,SPEED=7.5,175,-6
GROUND=14.467
Z=elevation(A,B,SAG,START)-GROUND
PLACE=dict(name="Eastbound tram",group="detail",order=86,
           at=[-73.96077657,40.75983385],angle=63.1005,offset=-GROUND,
           view=[0,0,Z-7.12,20.53,67,-162],anchor=[0,0,Z],frame=452,detail=186,
           motion=travel(A,B,SAG,START,SPEED,range(-12,15)))


def build(m):
    cabin(m,A,B,SAG,START)
