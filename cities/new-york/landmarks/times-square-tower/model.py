"""Two folded planes and a triangular rooftop screen at the bottom of Times Square."""
from art import curtain, display, glass, metal, warm, washed
from architecture import arcade, facade

PLACE = dict(name="Times Square Tower", at=[-73.9868353, 40.7555205], angle=-28.861,
             group="tower", order=172, detail=84, view=[-4, 0, 119.7, 17.04, 51.0, -79],
             anchor=[-4, 0, 221.6], replace=[[-3.59, -2.23, 9, 9]])

SITE = [(-20.9, -29.2), (20.9, -29.2), (5.3, 29.2), (-20.9, 29.2)]


def build(m):
    gray, steel = metal("6f8589"), metal("afc1c2")
    arcade(m,SITE,8.3,"525961",warm("5b6b68"),bay=5.1)
    facade(m,SITE,8.3,26,glass("4e5f6b"),gray,bay=5.1,pier=.53,floors=4)
    for j in (1,2):
        w = m.walls(SITE)[j]
        w.panel(w.length/2,10,w.length-2,13.7,display("37738a" if j==1 else "cb6759"),.36)
    facade(m,SITE,26,205.3,curtain("447483"),gray,bay=2.9,pier=.21,
           floors=42,belt=.45,crown=steel)
    for j,w in enumerate(m.walls(SITE)):
        for k in range(3):
            z = 26+k*59.6
            u,v = (0,w.length) if (j+k)%2 else (w.length,0)
            m.beam(w.pt(u,z,.23),w.pt(v,z+59.6,.23),.22,steel,4)
    a,b,c,d = SITE
    # Build the top from the local corners so its ridge stays on the diagonal.
    screen = [a,b,c]
    m.prism(screen,205.3,210,glass("65858f"),"798890")
    facade(m,screen,210,221.6,metal("99afb8"),steel,bay=2.1,
           floors=8,belt=.26,cap="aebabe",crown=washed("bbd5df"))
