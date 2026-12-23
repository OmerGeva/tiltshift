"""A subtly trapezoidal wall of dark bronze glass above a recessed lobby."""
from art import curtain, metal, scale, warm
from architecture import mechanical

PLACE = dict(name="140 Broadway", at=[-74.01003503, 40.70862994], angle=-36.870,
             group="tower", order=124, detail=84, view=[0, 0, 113.2, 17.02, 56.0, -165],
             anchor=[0, 0, 209.7], replace=[[1.53, -0.09, 9, 9]])

SITE = [(31.8, 17.5), (-31.8, 12.9), (-31.8, -13.3), (31.8, -17.5)]


def build(m):
    matte = metal("383439")
    trim = metal("655957")
    m.prism(scale(SITE,.87),-3.4,9.15,warm("594a40"))
    m.prism(SITE,9.15,205.8,curtain("4a4140"),"8d8b84",bottom=True)
    for w in m.walls(SITE):
        count = round(w.length/5.14)
        for i in range(count+1):
            u = .33+(w.length-.66)*i/count
            w.box(u,-3,.58,.61,12.12,matte,-.44)
            w.panel(u,9.15,.52,196.65,matte,.18)
        if m.detail:
            for i in range(count*3):
                w.panel((i+.5)*w.length/(count*3),9.15,.12,196.65,trim,.06)
            for i in range(50):
                w.panel(w.length*.5,9.15+i*3.85,w.length,.98,matte,.11)
        w.panel(w.length/2,201.8,w.length,4,matte,.23)
    mechanical(m,-.9,0,205.8,21,13,3.5,"625f5d",vents=3)
