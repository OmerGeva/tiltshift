"""Capitol pool, marble platform and the Grant group."""
from art import rectangle, water, metal, washed
from architecture import steps

PLACE = dict(
    name='Capitol Reflecting Pool and Grant Memorial',
    at=[-77.01357084, 38.88979822],
    angle=0,
    group='monument',
    order=15,
    detail=62,
    clear=[[1, 0, 119, 162], [58, -2, 16, 84]],
    view=[6.11, -0.0, 6.89, 17.365, 57, 69],
)


bronze = metal("3e5950")
stone = washed("d6cbb5")


def horse(m,x,y,z,k,rider):
    def at(a,b,c):
        return x+k*a, y+k*b, z+k*c
    m.ellipsoid(*at(0,0,1.53),1.21*k,.47*k,.53*k,bronze,9,5)
    m.beam(at(-.82,0,1.68),at(-1.32,0,2.56),.36*k,bronze,7,.27*k)
    m.beam(at(-1.3,0,2.57),at(-1.91,0,2.23),.29*k,bronze,7,.15*k)
    m.beam(at(1,0,1.61),at(1.5,0,.41),.19*k,bronze,6,.08*k)
    for i in (-1,1):
        for j in (-1,1):
            m.beam(at(i*.77,j*.24,1.45),at(i*1.0,j*.31,.01),.16*k,bronze,6,.083*k)
    if rider:
        m.column(*at(0,0,1.91),.42*k,1.08*k,bronze,7,.35*k)
        m.ellipsoid(*at(-.09,0,3.19),.25*k,.25*k,.31*k,bronze,8,5)
        for s in (-1,1):
            m.beam(at(0,s*.31,2.82),at(-.7,s*.23,2.25),.137*k,bronze)
            m.beam(at(-.08,s*.41,2.12),at(-.38,s*.52,1.09),.17*k,bronze)


def build(m):
    # Scan lines follow the curved end of the basin and the recess by Grant.
    profile = [(-117,-40,-40),(-83,-48,56),(-65,-52,51),(-58,-53,38),(-44,-54,30),
               (-32,-55,29),(-31,-55,35),(26,-55,35),(27,-55,29),(37,-54,30),
               (47,-52,33),(54,-51,40),(59,-50,49),(74,-46,53),(86,-42,57),(117,-30,-30)]
    columns = 10 if m.detail else 4
    with m.drape():
        for a,b in zip(profile,profile[1:]):
            n = 1+int((b[0]-a[0])/(8 if m.detail else 15))
            for i in range(n):
                def point(f,u,z=.26):
                    y,l,r = [v+(w-v)*f for v,w in zip(a,b)]
                    return l+(r-l)*u,y,z
                for j in range(columns):
                    m.quad(point(i/n,j/columns),point(i/n,(j+1)/columns),
                           point((i+1)/n,(j+1)/columns),point((i+1)/n,j/columns),water("508d97"))
                for u in (0,1):
                    p,q = point(i/n,u,.35),point((i+1)/n,u,.35)
                    m.beam(p,q,.52,"c2bcac",4)
    m.box(56.9,-2.6,-2.1,21.66,77.6,3.83,"c8bda9",top=stone)
    west = m.walls(rectangle(56.9,-2.6,21.66,77.6))[3]
    steps(west,38.8,1.73,56.9,6.4,1.7,stone,count=9,base=-2.39)
    for y in (-36.9,32.0):
        m.box(56.9,y,1.73,6.7,8.9,1.78,"b9b4a7",top=stone)
        for i in ((-1,0,1) if m.detail else (0,)):
            horse(m,56.9+i*.65,y+1.83*i,3.51,1.07,m.detail and i==0)
    m.box(56.9,-2.65,1.73,10.22,9,1.35,"d6cdb8")
    m.box(56.9,-2.65,3.08,6.82,5.14,5.91,stone)
    m.box(56.9,-2.65,8.99,7.51,5.62,.65,"cdc2b3")
    horse(m,56.9,-2.65,9.64,1.93,True)
    for x,y in rectangle(56.9,-2.65,10.11,9.07):
        m.box(x,y,1.73,2.12,1.79,1.21,stone)
        if m.detail:
            m.ellipsoid(x,y,3.35,1.2,.67,.49,bronze,8,4)
        m.light(x,y,2,3.7,"ffc279")
