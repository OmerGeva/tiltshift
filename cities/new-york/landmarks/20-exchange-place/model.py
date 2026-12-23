"""A clipped limestone tower springing from a wedge of the old banking district."""
from art import ashlar, glass, masonry, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="20 Exchange Place", at=[-74.00954671, 40.70552853], angle=8.732,
             group="tower", order=109, detail=84, view=[-8, -4, 122.0, 17.08, 52.0, -95],
             anchor=[-8, -4, 225.9], replace=[[-2.72, -5.88, 9, 9]])

SITE = [(32.9, -23.4), (34.5, -7.6), (-15.3, 23.4), (-21.5, 20.3), (-34.5, -14.1), (-32.4, -23.4)]


STONE = ashlar("e0d5c6")
RIM = washed("f6e1bb")


def build(m):
    arcade(m,SITE,14,STONE,warm("584c46"),bay=5.3,arch=True)
    lower = [(-32,-15),(-30,-21),(31.6,-21),(32,-8.8),(-15.5,20),(-19.4,18)]
    middle = [(-27,-11.2),(-25.9,-13.6),(-1.1,-20.9),(6.3,-16.4),(27.3,-17.6),
              (27.8,-11.5),(9.7,-.7),(9.6,3.4),(-15.2,14),(-17.7,13.1)]
    shoulder = [(-16.1,10.6),(-23.4,-12.4),(-1.5,-20),(1.6,-14.5),(21,-14.5),
                (21.6,-10),(6.5,-1.3),(4.9,4.1)]
    for plan,z,top in [(SITE,14,62),(lower,62,72.3),(middle,72.3,94.2),
                       (shoulder,94.2,105.6)]:
        facade(m,plan,z,top,masonry("cfbfaa"),STONE,bay=2.81,pier=.48,
               floors=round((top-z)/3.8),belt=.23,crown=RIM)
    # The tower turns away from the street grid of the main facade.
    shaft = [(-12.3,9.4),(-16.3,7.6),(-21.7,-7),(-20.2,-11.3),(-6,-17.8),
             (-1.6,-16.7),(5.7,-.9),(4,3.3)]
    facade(m,shaft,105.6,217.1,masonry("dad1c1"),STONE,bay=2.48,pier=.58,
           floors=30,belt=.18,crown=RIM)
    for w in m.walls(shaft):
        if w.length<9:
            w.panel(w.length/2,106,w.length,110.9,STONE,.3)
        else:
            for i in range(5):
                u = w.length*(i+1)/6
                w.panel(u,205.8,1.65,8.7,glass("635c54"),.25)
                if m.detail:
                    w.panel(u,209.5,1.7,.39,STONE,.34)
    for x,y in shaft:
        m.column(x,y,211.3,.57,7.7,RIM,6,.42)
    facade(m,scale(shaft,.81,-8,-4),217.1,222.3,STONE,RIM,bay=3.1,pier=.55)
    mechanical(m,-8,-4,222.3,10,9,3.3,"aba89e")
