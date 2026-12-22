"""A cube of translucent veined marble above a dark plinth and broad steps."""
from art import rectangle,alabaster,glass,warm,lit
PLACE=dict(name="Perelman Performing Arts Center",group="landmark",order=35,
           at=[-74.01227194,40.71263396],angle=-13.44,view=[0,0,20,18.4,58,42],
           replace=[[0,0,43,43]],detail=46)


def build(m):
    m.box(0,4.13,0,50.74,40.6,10.48,"423e39")
    m.box(0,0,10.26,51.12,48.93,32.34,alabaster("f7ddb6"),top="cecabe")
    m.box(0,-14.37,7.64,49.54,4.82,2.67,warm("876b57"))
    m.box(0,-20.32,10.11,50.97,8.13,.23,lit("ffcc83"))
    if not m.detail:
        return
    for i in range(34):
        m.box(-5.17,-31.29+i*.427,0,25.8,.45,.21*(i+1),"635d57",top="8f877d")
    for x in (-18,-10.42,-2.26,7.59):
        m.beam((x,-31.61,.9),(x,-16.93,8.14),.088,"9f8d71")
    for x in (-15,0,15):m.light(x,-21.1,8.5,20.3,"ffb95f")
    m.box(0,1,42.58,26.7,18,.96,"b7b0a3")
