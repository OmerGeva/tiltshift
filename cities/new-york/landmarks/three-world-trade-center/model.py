"""Three World Trade Center. The paired exterior trusses face the memorial and Church St."""
from art import rectangle,curtain,glass,metal,window,warm,lit,washed
PLACE=dict(name="3 World Trade Center",at=[-74.01166008,40.71097788],angle=-26.7,group="tower",order=31,
           replace=[[0,0,51,40]],view=[8,0,156,16.15,57,89],detail=45)
STEEL=metal("cee0e5")
CABLE="dcecf4"
GLASS=curtain("6099b4")


def build(m):
    podium=[(-51,27),(-39,-29.7),(43,-29.7),(45,-16),(46,20),(40,29),(-30,29)]
    m.prism(podium,0,43.96,curtain("8ab4be"),cap="a1aeb2")
    m.edge(podium,43.88,.46,STEEL)
    m.box(12.23,.67,43.95,55,56.47,163.44,GLASS,top="a2adb2")
    m.box(12.23,8.33,207.39,53,41.11,93.16,curtain("6498b5"),top="c6ced0")
    m.box(12.23,.16,300.55,52.38,24.69,28.31,glass("698fab"),top="8d999f")
    m.box(12.23,.16,327.66,52.73,25.2,1.63,washed("c1e2ef"))
    for x in (-1,1):
        p=12.23+x*27.66
        m.box(p,.16,43.94,4,24.41,280.55,curtain("457d9f"),top=STEEL)
        for sign,end in [(-1,207.39),(1,300.55)]:
            a,b=12.5*sign,27.98*sign
            n=round((end-44)/20)
            m.box(p,a,43.94,2.15,1.61,end-43.94,STEEL)
            m.box(p,b,43.94,1.53,1.58,end-43.94,STEEL)
            for i in range(n):
                z=44+(end-44)*i/n
                t=44+(end-44)*(i+1)/n
                m.beam((p,a if i%2 else b,z),(p,b if i%2 else a,t),.87,CABLE,5)
                m.beam((p,a,z),(p,b,z),.64,STEEL,5)
        if m.detail:
            for y,lo,hi in [(-27.55,44,207),(-12.39,207,301),(28.28,44,301)]:
                for i in range(8):
                    m.box(i*7.52-14,y,lo,.42,2.07,hi-lo,STEEL)
    if m.detail:
        for w in m.walls(podium):
            n=max(1,round(w.length/5))
            for i in range(n):w.box((i+.5)*w.length/n,0,.49,.79,44,STEEL)
            w.row(n,.65,8.56,w.length/n*.78,warm("64808e"))
            for i in range(5):w.box(w.length/2,9.57+7.14*i,w.length,.75,.62,STEEL)
