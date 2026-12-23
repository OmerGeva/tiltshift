"""Brooklyn-bound subway on the Manhattan Bridge."""
from transit import subway

# Same local datum and profile as manhattan-bridge/model.py.
P=1470*.3048/2
K=464.6

def surface(y):
    u=abs(y)
    if u<P:return 45.12-2.96*(u/P)**2
    if y>759:return 25.2-.0941*(y-759)
    if y<-777:return 24.64-.064*(u-777)
    return 42.16-.0317*(u-P)


def crossing():
    # One car length every 1.5 seconds. Start in the main span, then
    # restart each car inside the covered approaches on opposite shores.
    speed = 18.345 / 1.5
    keys = []
    for start, end in [(14, -810), (810, 14)]:
        t = keys[-1][0]+.000001 if keys else 0
        n = round((start-end)/12)
        for i in range(n+1):
            y = start-(start-end)*i/n
            keys.append([t+(start-y)/speed, 0, y, surface(y)-45.12])
    return keys


PLACE = dict(name="Manhattan Bridge subway", group="detail", angle=23.005,
             at=[-73.99046256,40.70697363], view=[0,0,47,17.75,74,112], detail=950,
             consist=[10,1.5], motion=crossing())


def build(m):
    subway(m,-12.267,0,lambda y:45.12+.219,1,"ffa446",3.02,moving=True)
