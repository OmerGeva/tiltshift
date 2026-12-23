"""Brooklyn-bound subway on the Williamsburg Bridge."""
from transit import subway

# Same local datum and profile as williamsburg-bridge/model.py.
P=243.84
K=442.2

def grade(y):
    u=abs(y)
    if u<P:return 43.59-3.89*(u/P)**2
    if u<K:return 39.7-7.66*(u-P)/(K-P)
    if y>0:return 32.04-.02954*(u-K)-.268*max(0,u-1079)
    return 32.04-.02519*(u-K)-.091*max(0,u-951)


def crossing():
    # One car length every 1.5 seconds. Start in the main span, then
    # restart each car inside the covered approaches on opposite shores.
    speed = 18.345 / 1.5
    keys = []
    for start, end in [(14, -920), (1040, 14)]:
        t = keys[-1][0]+.000001 if keys else 0
        n = round((start-end)/12)
        for i in range(n+1):
            y = start-(start-end)*i/n
            keys.append([t+(start-y)/speed, 0, y, grade(y)-43.59])
    return keys


PLACE = dict(name="Williamsburg Bridge subway", group="detail", angle=68.24,
             at=[-73.97213840,40.71357306], view=[0,0,45,17.72,42,-113], detail=950,
             consist=[8,1.5], motion=crossing())


def build(m):
    subway(m,-1.74,0,lambda y:43.59+.16,1,"b8753c",2.94,moving=True)
