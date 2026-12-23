"""A deep trading podium, silver bands and a screened rooftop spine."""
from art import curtain, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="4 MetroTech Center", at=[-73.98383325, 40.69284927], angle=-2.226,
             group="tower", order=152, detail=84, view=[0, -18, 71.2, 17.32, 52.0, 165],
             anchor=[0, -18, 131.8], replace=[[-1.34, -4.17, 9, 9]])

SITE = [(-30.3, -72.3), (30.3, -72.3), (30.3, 25.0), (12.7, 65.4), (1.2, 65.4), (1.2, 72.3),
        (-25.9, 72.3), (-25.9, 65.7), (-30.3, 65.7)]


def build(m):
    trim = metal("afa9a5")
    glasswork = curtain("485a68")
    arcade(m, SITE, 6.5, "ad826f", warm("635656"), bay=5)
    facade(m, SITE, 6.5, 29.6, glasswork, trim, floors=5, belt=2.1, rail="b08272")
    base = [(-24,-66),(24,-66),(24,23),(5,64),(-24,64)]
    facade(m, base, 29.6, 42.9, glasswork, trim, floors=3, belt=2, rail="bd9582")
    plan = rectangle(-.3,-18.6,37.6,67)
    facade(m, plan, 42.9, 109.7, glasswork, trim, bay=4.7, pier=.22,
           floors=16, belt=1.7, rail="b18577", crown="d3b49c")
    mechanical(m, 0, -15, 109.7, 24, 46, 7.3, metal("7e8488"), vents=5)
    mechanical(m, 0, -8.6, 117, 9.2, 37.4, 9.8, "80878a", vents=0)
    for x in (-6.7,6.7):
        for y in (-50,-29,-7,14):
            m.column(x,y,109.7,.34,21.6,trim,6)
        m.beam((x,-51,131.3),(x,16,131.3),.5,trim,4)
