"""Faceted blue glass with a raking crown and a luminous spire at Bryant Park."""
from math import cos, sin, tau
from art import curtain, edges, glass, lit, metal, rectangle, warm, washed
from architecture import arcade, facade, fins, mechanical, ribbon
from skyline import crown

PLACE = dict(name="Bank of America Tower", at=[-73.98471128, 40.7555661], angle=-29.348,
             group="tower", order=84, detail=72, view=[28, 0, 180.0, 16.37, 53.0, -72],
             anchor=[28, 0, 366], replace=[[0.29, 0.14, 9, 9]])

SITE = [(-65.0, -27.0), (-54.0, -27.0), (-54.0, -30.6), (64.9, -30.6), (65.0, 30.6), (-65.0, 30.6)]


def build(m):
    frame, light = metal("bdcbd2"), washed("b2e7ff")
    arcade(m, SITE, 10, "8a9396", warm("506473"), bay=6.7)
    facade(m, SITE, 10, 30, curtain("657c8c"), frame, floors=4, bay=3.6)
    facade(m, rectangle(-28,0,58,50), 30, 46, curtain("7c94a4"), frame, floors=3)
    mechanical(m, -29,-9,46,21,18,2,"8495a0")
    a = [(-7,-22),(7,-28),(50,-28),(62,-14),(62,21),(51,28),(-4,26)]
    b = [(-7,-22),(3,-28),(45,-28),(62,-11),(62,16),(50,27),(-4,26)]
    c = [(2,-13),(17,-25),(39,-25),(52,-10),(48,13),(45,22),(2,22)]
    for lo,hi,z,top,n in [(a,b,30,105,17),(b,c,105,241.8,32)]:
        for i,((p,q),(u,v)) in enumerate(zip(edges(lo),edges(hi))):
            m.quad((*p,z),(*q,z),(*v,top),(*u,top),
                   curtain(("608ca6","497797","6397af","76a8bc","6790ac","547991","4d7292")[i]))
        fins(m,lo,hi,z,top,frame,.27,4.3)
        ribbon(m,lo,hi,z,top,n,"87adbd",.35,.1)
    # Separate high and low tips of the crown against the sky.
    crown(m,c,241.8,[256,272,287,265,251,269,259],frame,glass("82b5c9"),step=4.7)
    for x,y,r,z,h in [(39,-11,1.3,241.8,366),(16,8,1.1,241.8,295)]:
        m.column(x,y,z,r,h-z,light,10,.26)
        m.column(x,y,h-.48,.32,.48,lit("ff9983"),8)
        m.light(x,y,h,4,"ff9e80",True)
        if m.detail:
            for j in range(4):
                t = tau*j/4
                m.beam((x+3*cos(t),y+3*sin(t),z),(x,y,h-10),.12,frame,4)
