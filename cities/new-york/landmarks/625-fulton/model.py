"""Alternating waves of white spandrels on two residential wings."""
from math import pi, sin, tau
from art import curtain, glass, masonry, metal, pavers, rectangle, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="625 Fulton Street", at=[-73.97983492, 40.68891628], angle=6.224,
             group="tower", order=142, detail=133, view=[11, 6, 75.5, 17.21, 58, 65],
             anchor=[11, 6, 139.9], replace=[[1.59, 6.75, 9, 9]])

SITE = [(24.2, -52.0), (30.2, -48.9), (30.6, 26.0), (26.8, 26.0), (26.9, 52.0), (-30.6, 51.7),
        (-30.6, -16.8)]


def wing(m, x, y, length, high, phase):
    plan = rectangle(x, y, 23.2, length)
    ice = metal("dee2db")
    facade(m, plan, 18, high, curtain("587987"), metal("81969e"), bay=2, pier=.15)
    for side,w in enumerate(m.walls(plan)):
        n = 36 if high>130 else 32
        for j in range(n):
            z = 18+(high-18)*j/n
            if not side%2:
                if m.detail or not j%3:
                    w.box(11.6, z, 16.8, 1.65, .45, ice, .82)
                    w.panel(11.6, z+.45, 16.8, .92, glass("8ea6ab"), 1.58)
                continue
            # Fold each band around the wall instead of bending the whole floor.
            groups = 18 if m.detail else 8
            if not m.detail and j%3:
                continue
            def p(k, dz):
                s = k/groups
                depth = .21+.62*(1+sin(s*3*tau+j*.46+phase))
                return w.pt(s*length, z+dz, depth)
            for k in range(groups):
                m.quad(p(k,0), p(k+1,0), p(k+1,.62), p(k,.62), ice)
                if m.detail:
                    m.quad(p(k,.62), p(k+1,.62), w.pt((k+1)*length/groups,z+.62),
                           w.pt(k*length/groups,z+.62), "b4c3c6")
    mechanical(m, x, y+2, high, 16, 22, 5.9, "788994", vents=3)


def build(m):
    arcade(m, SITE, 7.2, "ded7c8", warm("4e6372"), bay=5)
    facade(m, SITE, 7.2, 18, masonry("ccbeaf"), "c1a992", floors=3, cap=pavers("cdc6b8"))
    wing(m, -16, 19, 60, 122, 0)
    wing(m, 15.6, 2, 77, 134, pi)
    m.prism(rectangle(0, 40, 9, 15), 18, 40, curtain("607689"))
    for j in range(9):
        m.tree(-1.4, j*5-15, 18, 3.1+j%3*.51, "oak")
