"""Manhattan-bound car. All heights use the station survey datum."""
from ropeway import cabin, elevation, travel

A,B=(-360.98,59.40),(0,90.53)
SAG,START,SPEED=6.2,-140,6
GROUND=.512
Z=elevation(A,B,SAG,START)-GROUND
PLACE=dict(name="Roosevelt Island Tram",group="transit",order=28,
           at=[-73.95739856,40.75862880],angle=63.1005,offset=-GROUND,
           view=[0,0,Z-7.12,20.53,67,-162],anchor=[0,0,Z],frame=452,detail=186,
           motion=travel(A,B,SAG,START,SPEED,range(-12,15)))


def build(m):
    cabin(m,A,B,SAG,START)
