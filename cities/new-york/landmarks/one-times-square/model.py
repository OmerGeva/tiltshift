"""A prow of abstract LED panels, a wraparound observation deck and a ball mast."""
from art import curtain, display, lit, metal, scale, warm, washed
from architecture import arcade, facade

PLACE = dict(name="One Times Square", at=[-73.98649629, 40.75622258], angle=-29.542,
             group="landmark", order=87, detail=52, view=[-1, -6, 70.0, 18.29, 43.0, -109],
             anchor=[-1, -6, 145], replace=[[-2.23, -3.54, 9, 9]])

SITE = [(-2.0, 21.3), (-8.7, 21.3), (-9.5, -21.3), (9.5, -21.3)]


def screen(w, z, h, shades):
    width = w.length-.42
    w.box(w.length*.5,z,width,.63,h,metal("253246"),.52)
    for k, shade in enumerate(shades):
        x = (k+.5)*width/len(shades)+.21
        w.panel(x,z+.2,width/len(shades)-.02,h-.4,display(shade),.88)
        if w.model.detail:
            # A field of colored bars. No type, marks or advertising.
            w.panel(x,z+h*(.19+.49*(k%4)/4),width/len(shades)-.15,h*.13,
                    display("fff0cc"),.95)


def build(m):
    navy = metal("273045")
    cap = metal("8495a3")
    arcade(m,SITE,7,navy,warm("627397"),bay=3)
    facade(m,SITE,7,68,curtain("364960"),cap,floors=16)
    back = [(-9,-21),(9,-21),(5.25,-4.5),(-8.2,-4.5)]
    facade(m,back,68,102.7,curtain("476078"),cap,floors=9,bay=2.5)
    for i,w in enumerate(m.walls(SITE)):
        if w.length>28:
            for j,c in enumerate([("437cb5","439eaa","64bec3"),("df6448","e79050","e3b359"),
                                  ("344983","5460ba","8563bc")]):
                screen(w,7+16*j,15.7,c+c[::-1])
        elif w.a[1]>19 and w.b[1]>19:
            for j,c in enumerate([("ff7750","ef525a"),("78c9fa","3a68d6"),("ffbc54","ff616a")]):
                screen(w,7+19*j,18.75,c)
    m.prism(scale(SITE,1.09),66.8,68,washed("d6e9ff"),"869ba4")
    screen(m.walls(back)[2],68.4,34,("3860b3","b165bf","df6c8c","f8ae85"))
    m.column(-1,-9.7,102.7,.26,42.3,cap,10)
    m.ellipsoid(-1,-9.7,141.3,1.91,1.91,1.91,lit("d7f6ff"),14,9)
    m.light(-1,-9.7,141.3,8,"8bd5ff")
