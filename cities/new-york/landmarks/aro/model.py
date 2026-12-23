"""A pinched glass tower laced with pale, shifting balcony fronts."""
from art import curtain, glass, metal, rectangle, warm
from architecture import arcade, facade, outline, ribbon
from skyline import tower

PLACE = dict(name="ARO", at=[-73.98413231, 40.76351244], angle=-28.917,
             group="tower", order=163, detail=84, view=[0, 15, 122.0, 16.94, 51.0, -107],
             anchor=[0, 15, 225.9], replace=[[1.8, 8.24, 9, 9]])

SITE = [(34.4, 30.4), (-34.5, 30.4), (-34.5, -0.2), (-25.7, -0.2), (-25.8, -30.4), (-17.5, -30.4),
        (-17.5, -0.2), (22.4, -0.2), (22.4, -30.4), (34.5, -30.4)]


def deck(t):
    # The ends of the slab bow outward as the corners round off.
    w = 17.6+3.7*t
    d = 9.1+2.3*t
    cut = 2.5+3*t
    return [(x,15.3+y) for x,y in outline(rectangle(0,0,2*w,2*d),cut)]


def build(m):
    frame, white = metal("9dabb4"), metal("e4e7df")
    arcade(m, SITE, 7.3, "8d867d", warm("536a75"), bay=5)
    facade(m, SITE, 7.3, 23, curtain("55768b"), frame, bay=3, floors=4, belt=.78)
    lower, upper = deck(0), deck(1)
    tower(m,lower,upper,23,217.6,curtain("4d7182"),trim=frame,depth=.16)
    ribbon(m,lower,upper,23,216.6,57,white,.61,far=3)
    # Plate-relative coordinates keep both ends of the diagonal on the glass.
    for i in (1,3,5,7):
        for j in range(0,57,3):
            z = 23+193.6*j/57
            k = (j//3+i)%4
            a,b = [(0,.36),(.36,.89),(.89,.51),(.51,0)][k]
            def point(t,u):
                wall = m.walls(deck(t/57))[i]
                return wall.pt(wall.length*(.08+.84*u),23+193.6*t/57,.23)
            p,q = point(j,a),point(j+3,b)
            m.quad(p,q,(*q[:2],q[2]+.84),(*p[:2],z+.84),white)
            if m.detail:
                m.beam(p,q,.28,white,4)
    facade(m,outline(rectangle(0,15.3,36,18),3),217.6,225.9,glass("586e78"),frame,
           bay=2,floors=6,crown=white)
