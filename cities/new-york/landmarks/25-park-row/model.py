"""Deep window reveals, terraces and a notched crown overlooking City Hall Park."""
from art import ashlar, curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="25 Park Row", at=[-74.00736939, 40.711292], angle=18.905,
             group="tower", order=125, detail=84, view=[-2, 8, 110.0, 17.21, 55.0, -165],
             anchor=[-2, 8, 202.9], replace=[[-1.78, 3.45, 9, 9]])

SITE = [(-15.2, -21.3), (-15.2, -17.7), (-6.9, -17.7), (-6.9, -14.2), (0.8, -14.2), (22.3, -4.9),
        (22.3, 21.3), (-22.3, 21.3), (-22.3, -21.3)]


def build(m):
    stone = ashlar("deccb7")
    edge = washed("fee7c2")
    bronze = metal("9a8470")
    wall = curtain("646c6e")
    arcade(m,SITE,7.9,stone,warm("695948"),bay=4.55)
    facade(m,SITE,7.9,37.3,wall,stone,bay=3.54,pier=.67,floors=8,belt=.65,crown=edge)
    for z,h,w,d,x,y,n in [(37.3,67.2,39.2,25.4,-1,7.7,8),(67.2,133,35,24,-2.2,8.1,17),
                           (133,158,30,21.8,-3,8,6),(158,180,24,19,-2,8,5),
                           (180,193,19,17,-2,8,3)]:
        plan = rectangle(x,y,w,d)
        facade(m,plan,z,h,wall,stone,bay=3.4,pier=.58,floors=n,belt=.61,crown=edge)
        front = m.walls(plan)[2]
        for j in range(n):
            level = z+j*(h-z)/n
            for u in (3,w-3):
                front.box(u,level,6.1,1.8,.39,stone,.86)
                if m.detail:
                    front.box(u,level+.39,6.05,.11,1.03,glass("7c9398"),1.72)
                    front.box(u,level+1.42,6.05,.16,.13,bronze,1.73)
    facade(m,rectangle(-2,8,14.3,15),193,202.9,metal("66605c"),stone,bay=2,
           pier=.42,crown=edge)
