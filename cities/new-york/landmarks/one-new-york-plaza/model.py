"""Square recessed bays, a high open service belt and a lower southern bar."""
from art import curtain, glass, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="One New York Plaza", at=[-74.01201558, 40.70209316], angle=12.324,
             group="tower", order=127, detail=109, view=[0, 12, 109.1, 17.05, 55.0, -45],
             anchor=[0, 12, 202], replace=[[-0.02, 1.31, 9, 9]])

SITE = [(36.5, -9.3), (43.4, -9.3), (43.4, 34.0), (-43.4, 34.0), (-43.4, -9.3), (-36.6, -9.3),
        (-36.6, -34.0), (36.5, -34.0)]


ALLOY = metal("b3b4af")
RIM = metal("d1cfc6")


def grid(m,plan,z,top,n):
    pane = curtain("555f62")
    m.prism(plan,z,top,pane,"a7a69f")
    rise = (top-z)/n
    for w in m.walls(plan):
        count = round(w.length/3.92)
        step = w.length/count
        for j in range(count+1):
            u = .31+j*(w.length-.62)/count
            w.panel(u,z,.69,top-z,ALLOY,.28)
            if m.detail:
                w.panel(u-.16,z,.21,top-z,RIM,.36)
        for i in range(n):
            w.panel(w.length/2,z+rise*i,w.length,1.03,ALLOY,.15)
            if m.detail:
                w.panel(w.length/2,z+rise*i+.81,w.length,.23,RIM,.23)
                for j in range(count):
                    mid = step*(j+.5)
                    v = z+rise*i+1
                    m.quad(w.pt(mid-step*.42,v,.25),w.pt(mid+step*.42,v,.25),
                           w.pt(mid+step*.33,v+.38,.07),w.pt(mid-step*.33,v+.38,.07),RIM)


def build(m):
    arcade(m,SITE,8.4,metal("4f5352"),warm("4f4b44"),bay=5.51,margin=.15)
    grid(m,SITE,8.4,70.3,16)
    base = rectangle(0,12,86.1,42.6)
    grid(m,base,70.3,77.5,2)
    facade(m,base,77.5,86.8,glass("3e4c52"),RIM,bay=5.7,pier=.66,crown=ALLOY)
    grid(m,base,86.8,195.1,28)
    mechanical(m,-4.8,11,195.1,24,14.8,6.55,"9c9c96",vents=3)
    mechanical(m,0,-20.4,70.3,65,20,11.6,"8f928f",vents=5)
