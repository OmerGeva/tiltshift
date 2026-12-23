"""A long bowed river facade meets two shorter rectilinear glass wings."""
from art import curtain, glass, metal, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="200 West Street", at=[-74.01448133, 40.71472004], angle=-11.852,
             group="tower", order=129, detail=84, view=[5, 17, 122.0, 16.98, 54.0, 75],
             anchor=[5, 17, 228.3], replace=[[4.0, 3.73, 9, 9]])

SITE = [(31.3, 31.6), (27.4, 31.4), (31.3, 42.8), (31.3, 62.1), (-24.8, 62.1), (-23.3, -17.0),
        (-32.4, -40.7), (32.4, -62.1)]


def build(m):
    glasswall = curtain("698e99")
    steel = metal("bbcac8")
    arcade(m,SITE,10.8,steel,warm("476970"),bay=5.9)
    facade(m,SITE,10.8,44.2,curtain("698b92"),steel,bay=3.15,pier=.17,
           floors=7,belt=.85)
    plinth = [(-23.1,-17.2),(9,-28.4),(30.5,-19.1),(30.5,41),
              (-10,56.4),(-23.8,61)]
    facade(m,plinth,44.2,73.4,curtain("759296"),steel,bay=3.14,pier=.15,
           floors=6,belt=.81)
    east = [(9,-28.4),(31.4,-23.8),(31.4,27.9),(26,32),(30.6,42.2),
            (30.6,60.9),(-4,60.9),(-4,44.7)]
    facade(m,east,44.2,202.2,curtain("7696a3"),steel,bay=3.06,pier=.15,
           floors=31,belt=.78)
    # A single quadratic arc joins the measured northern and southern tips.
    n = 18 if m.detail else 9
    def west(t):
        return (9*(1-t)**2-63*t*(1-t)-10*t*t,-28.4+84.8*t)
    bow = [west(i/n) for i in range(n+1)]
    plan = bow[::-1]+[(31.1,43.2)]
    m.prism(plan,73.4,217.2,glasswall,"90a4a7")
    for w in m.walls(plan):
        if m.detail:
            bays = max(1,round(w.length/3.05))
            for i in range(bays):
                w.panel(i*w.length/bays,73.4,.14,143.8,steel,.13)
        for j in range(1,30 if m.detail else 10):
            z = 73.4+j*(4.79 if m.detail else 14.37)
            w.panel(w.length/2,z,w.length,.74,steel,.088)
    m.sides(plan,217.2,plan,228.3,glass("809ea5"))
    m.edge(plan,228,.29,washed("d8e9e3"),4)
    mechanical(m,6,33,217.2,16,20,7.7,"879496",vents=3)
