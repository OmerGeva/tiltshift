"""The former city post office facing Columbus Circle."""
from art import ashlar, warm, metal, washed, glass
from architecture import bays, pillar, steps, mechanical
from details import flag

PLACE = dict(
    name='National Postal Museum',
    at=[-77.00808946, 38.89807036],
    angle=0,
    group='museum',
    order=33,
    detail=62,
    replace=[[-7.42, 13.01, 4, 4]],
    view=[0.0, -1.32, 14.31, 17.626, 61, 41],
)


stone = ashlar("d4c2a3")
trim = washed("f0e2c7")
pane = [warm("465560"),"354551",warm("615f57"),"465764","37495b"]


def build(m):
    plan = [(-64,-42),(9,-80.5),(16,-68),(23,-70),(64,77),(61,80.5),(-61,80.5),(-64,77)]
    bays(m,plan,4.8,26.47,stone,trim,pane,base=-8.73,floors=5,bay=4.72,cornice=.83,cap="aaa69a")
    # Post office lobby facing Union Station on the diagonal frontage.
    face = m.walls(plan)[0]
    mid = face.length/2
    face.box(mid,-3.62,78,4.66,10.86,stone,2.14)
    face.box(mid,22.21,79.1,5.12,2.81,trim,2.1)
    for j in range(16):
        s = mid+(j-7.5)*4.83
        pillar(m,*face.xy(s,3.06),7.24,14.97,.83,trim,"ede5d2")
        if j<15:
            face.panel(s+2.415,7.63,3.48,12.76,pane[j%5],.19)
            if m.detail:
                for z in (11.6,15.81):
                    face.panel(s+2.415,z,3.48,.34,trim,.27)
    steps(face,mid,7.24,40.61,8,3.64,"d9ceba",out=4.46,base=-2.8,rails=.96)
    for s in (-29,29):
        x,y = face.xy(mid+s,4.42)
        flag(m,x,y,24.93,9,.85)
        m.light(x,y,7.44,13,"ffcf9d")
    for x,y,w,d in [(-25,36,57,61),(-22,-23,48,29),(25,46,43,37)]:
        m.box(x,y,26.47,w,d,.87,"b8aa94",top="908b81")
        for i in (-1,1):
            m.box(x+w*.23*i,y,27.34,w*.36,d*.81,.66,metal("7b8883"),top=glass("8fa3a2"))
    mechanical(m,-19,4,28,50.68,7.68,1.46,"a4a398",vents=8)
