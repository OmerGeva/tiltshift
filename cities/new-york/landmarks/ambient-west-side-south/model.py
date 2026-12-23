"""West Side Yard · south storage track. Independent rigid six-car set."""
from art import lit, metal

# Ease through a 34-second run, then hold until the next dispatch.
def path():
    keys = []
    for start, a, b in [(6, -20, 150), (64, 150, -20)]:
        for second in range(35):
            u = second / 34
            keys.append([start+second, a+(b-a)*u*u*(3-2*u), 0, 0])
    return [[0,-20,0,0]] + keys + [[108,-20,0,0]]


PLACE = dict(name="West Side Yard · south train", group="detail",
             at=[-74.0048,40.755], angle=-29, offset=-6.8, detail=195,
             view=[75,12.6,-3,17.25,57,102], motion=path())


def strip(m, a, b, y, width, z, color):
    lo, hi = y-width/2, y+width/2
    m.quad((a,lo,z),(b,lo,z),(b,hi,z),(a,hi,z),color)


def train(m, x, y, count):
    for i in range(count):
        c = x+12.5+25*i
        roof = ("c3c9ce","d2d5d4","bcc5ca")[i%3]
        m.box(c,y,.72,24.5,3.12,3.32,"aebbc4",top=metal(roof),bottom=False)
        if not m.detail:
            continue
        m.box(c,y,.37,24.85,2.7,.69,"343946",bottom=False,top=False)
        for sign in (-1,1):
            side = y+sign*1.58
            def panel(a,b,z,h,tint):
                l,r = (c+a,c+b) if sign < 0 else (c+b,c+a)
                m.quad((l,side,z),(r,side,z),(r,side,z+h),(l,side,z+h),tint)
            panel(-12,12,1.59,.38,"265893")
            for j in range(8):
                a = -9.22+j*2.35
                panel(a,a+1.97,2.18,1.13,lit("ffc579") if (j+i*7+int(y))%11==0 else "203849")
            k = c+sign*8.4
            m.box(k,y,4.04,4.45,2.16,.31,metal("929ea8"),bottom=False)
            strip(m,k-1.55,k+1.55,y,1.48,4.37,"596775")
            strip(m,k-.12,k+.12,y,1.5,4.39,"a3afb8")
            panel(-11.37,-10.04,1.18,2.36,"64798a")
            panel(10.04,11.37,1.18,2.36,"64798a")
        strip(m,c-5.5,c+5.5,y,.87,4.07,"dfe3e1")
    for sign,cab in [(-1,x+.25),(1,x+25*count-.25)]:
        m.box(cab,y,1.08,.49,3.13,2.89,"ffbd2f",bottom=False)
        m.box(cab+sign*.25,y,2.12,.12,2.91,1.53,"1f303e",bottom=False)
        if m.detail:
            m.box(cab+sign*.33,y,1.21,.14,.86,2.56,"667584")
            for s in (-1,1):
                m.box(cab+sign*.28,y+s,1.64,.13,.38,.27,lit("ff6338"))


def build(m):
    train(m,0,12.6,6)
