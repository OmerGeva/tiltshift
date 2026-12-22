"""Faceted glass residential tower with the broadest plates above the neighbours."""
from art import curtain,metal,glass,scale,rectangle,along
PLACE=dict(name="Madison Square Park Tower",group="detail",
           at=[-73.9873569,40.7399563],angle=-29.15,view=[0,0,127,16.62,63,-172],
           replace=[[0,0,19,14]],detail=44)


def build(m):
    lower=[(-15.4,-2.7),(-10.4,-8.7),(14.1,-8.73),(14.11,8.86),(-10.6,8.86),(-15.4,4.45)]
    top=[(-18.42,-3.7),(-12.42,-9.12),(14.1,-9.11),(14.1,11.23),(-12.31,11.21),(-18.46,4.62)]
    m.prism(lower,0,18,"a49380")
    m.prism(lower,18,131.7,curtain("7a9aab"),roof=top)
    m.prism(top,131.7,233.65,curtain("7c9aaa"))
    m.prism(top,233.65,237.15,glass("668391"),cap="8896a2")
    if m.detail:
        for a,b in zip(lower,top):
            m.beam((*a,18),(*b,131.7),.12,"abd0e1",4)
            m.column(*b,131.7,.12,105.4,"abd0e1",4)
