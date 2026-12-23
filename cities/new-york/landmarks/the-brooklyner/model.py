"""An earth-toned patchwork on a long, narrow slab above Lawrence Street."""
from art import curtain, masonry, metal, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="The Brooklyner", at=[-73.98595396, 40.69275266], angle=-1.599,
             group="tower", order=138, detail=84, view=[-2, 0, 86.2, 17.3, 58, -61],
             anchor=[-2, 0, 159.7], replace=[[0.14, -0.14, 9, 9]])

SITE = [(15.6, 22.8), (-15.6, 23.5), (-15.2, -23.5), (15.6, -23.5)]


def build(m):
    frame = metal("b7b3ac")
    arcade(m, SITE, 6, "a5907e", warm("685546"))
    facade(m, SITE, 6, 12.2, masonry("b18b76"), frame, floors=2, cap="bac4b7")
    m.box(-12.8, 0, 12.2, 4.4, 45, 8.4, masonry("957c68"), bottom=False)
    slab = rectangle(-2.4, -.3, 16.7, 45.7)
    facade(m, slab, 12.2, 148.4, curtain("586777"), frame, bay=2.5, pier=.33,
           floors=44, belt=.39, rail="78685f", crown="c9c2b8")
    colors = ["b76b42", "cc9068", "9f644a", "e3b388", "795850", "b69876"]
    for i, w in enumerate(m.walls(slab)):
        n = 13 if i%2 else 5
        for j in range(n):
            x = (j+.5)*w.length/n
            for k in range(11):
                tint = colors[(j*7+k*11+i+(k*j)%4)%len(colors)]
                width = 1.72 if (j+k)%4 else 2.6
                w.panel(x, 12.2+k*12.36, width, 12.36, tint, .21)
                if m.detail:
                    w.panel(x, 12.2+k*12.36+6, width, .15, frame, .27)
    mechanical(m, -4, -6, 148.4, 12, 18, 5.9, "988271", vents=0)
    mechanical(m, 1.4, -6, 154.3, 5.9, 7.4, 5.4, "786b63", vents=1)
