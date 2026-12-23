"""Illustrative six-car train. The centre of each truck follows the grade."""
from math import hypot
from art import lit, metal, warm, glass
from bridges import girder


def guideway(m, path, supports=(), depth=1.17, metalwork="617b7a", guard=1.31, open_rail=False):
    """Sweep two sets of rails round a curve. Share the cross section at
    each bend so changes of grade leave no daylight between beams."""
    centers=[]
    for i,(x,y,z) in enumerate(path):
        a,b=path[max(0,i-1)],path[min(len(path)-1,i+1)]
        dx,dy=b[0]-a[0],b[1]-a[1]
        length=hypot(dx,dy)
        centers.append((x,y,z,-dy/length,dx/length))
    def p(f,d,h):
        x,y,z,u,v=f
        return x+d*u,y+d*v,z+h
    for a,b in zip(centers,centers[1:]):
        def band(x,y,z,q,tint):
            m.quad(p(a,x,z),p(b,x,z),p(b,y,q),p(a,y,q),tint)
        band(-4.04,4.04,0,0,"4c5155")
        band(4.04,-4.04,-depth,-depth,"51615f")
        for s in (-1,1):
            x,y=4.08*s,3.86*s
            band(x,x,-depth,guard if not open_rail else .45,metalwork)
            band(x,y,guard,guard,"c2c2ae")
            band(y,y,guard if not open_rail else .45,0,metalwork)
            for t in (-1,1):
                u=2.04*s+t*.724
                band(u-.083,u+.083,.148,.148,"c1bdb2")
                if m.detail:band(u,u,0,.148,"999898")
            if open_rail:girder(m,p(a,x,guard),p(b,x,guard),.096,.125,metalwork)
        if m.detail:
            length=hypot(a[0]-b[0],a[1]-b[1])
            n=max(1,round(length/.94))
            for j in range(n):
                def point(d,shift=0,h=.035):
                    return tuple(u+(v-u)*(j+shift)/n for u,v in zip(p(a,d,h),p(b,d,h)))
                m.quad(point(-3.66),point(3.66),point(3.66,.31),point(-3.66,.31),"80705d")
                if j%3==0:
                    for s in (-1,1):
                        girder(m,point(s*4.11,0,-depth),point(s*4.11,0,guard),.16,.16,metalwork)
    for idx in supports:
        f=centers[idx]
        for side in (-1,1):
            x,y,z=p(f,side*2.85,-depth+.05)
            m.column(x,y,z-9.72,.47,9.72,"c9c6b9",8)
        girder(m,p(f,-4.09,-depth-.22),p(f,4.09,-depth-.22),1.32,.53,metalwork)


def red_line(m, x, y, grade, n=6):
    shell=metal("c7cecf")
    belt="d93b3c"
    dark="424b54"
    panes=warm("314456")
    nose=glass("274258")
    for car in range(n):
        middle=x+(car-(n-1)/2)*21.11
        a,b=middle-10.26,middle+10.26
        za,zb=grade(a)+.16,grade(b)+.16
        def point(u,v,z):
            return middle+u,y+v,za+(zb-za)*(u+10.26)/20.52+z
        def band(u,v,h,length,width,depth,tint):
            girder(m,point(u-length*.5,v,h),point(u+length*.5,v,h),width,depth,tint)
        band(0,0,.74,20.58,2.76,.61,dark)
        band(0,0,2.27,20.48,3.01,2.51,shell)
        band(0,0,1.53,20.53,3.06,.72,belt)
        band(0,0,2.54,20.28,3.035,1.22,dark)
        band(0,0,3.56,20.42,2.78,.23,"e2e2db")
        for u in (-7.03,7.03):
            band(u,0,.36,2.77,2.93,.67,dark)
            band(u,0,3.77,4.07,1.91,.23,"8c999e")
        if m.detail:
            for s in (-1,1):
                for i in range(4):
                    u=(i-1.5)*5.39
                    band(u,1.527*s,2.2,1.78,.077,2.42,shell)
                    for d in (-1,1):
                        band(u+d*.395,1.577*s,2.57,.59,.047,1.06,panes)
                    band(u,1.58*s,2.16,.062,.043,2.2,dark)
                for i in range(3):
                    for d in (-1,1):
                        band((i-1)*5.39+d*.86,1.534*s,2.56,1.46,.082,.91,panes)
        if car<n-1:
            band(10.56,0,2.11,.7,2.31,2.4,dark)
        if car in (0,n-1):
            s=-1 if not car else 1
            band(10.04*s,0,2.22,.49,3.12,2.73,belt)
            band(10.27*s,0,2.55,.093,2.81,1.34,nose)
            band(10.33*s,0,2.46,.05,.076,1.78,shell)
            band(10.36*s,0,3.31,.04,1.47,.21,lit("ffab43"))
            for sign in (-1,1):
                tint="ffe7bd" if s<0 else "ff4236"
                band(10.31*s,sign*1.05,1.45,.07,.46,.21,lit(tint))
                if m.detail:m.light(*point(10.68*s,sign*1.05,1.45),7.22,tint,True)


def subway(m,x,y,level,cars=10,marker="ffa446",width=3.02,moving=False):
    """A stainless-steel consist with four door pairs per side.
    Its long axis is +Y. Each car pitches to follow the local track.
    """
    shell=metal("cbd3dc")
    lower=metal("abb7c4")
    front="293443"
    glasswork=lit("ffe1a6") if moving else warm("32455d")
    for i in range(cars):
        mid=y+(i-(cars-1)/2)*18.345
        end=9.004
        a,b=level(mid-end),level(mid+end)
        def p(xoff,yoff,h):
            return x+xoff,mid+yoff,(a+b)*.5+(b-a)*yoff/(2*end)+h
        def band(u,v,h,span,w,d,tint):
            girder(m,p(u,v-span*.5,h),p(u,v+span*.5,h),w,d,tint)
        band(0,0,.764,17.994,2.693,.911,front)
        band(0,0,2.212,18.109,width,2.499,shell)
        if moving and not m.detail:
            band(0,0,2.568,18.05,width+.04,1.112,glasswork)
            continue
        band(0,0,1.49,18.151,width+.019,.65,lower)
        band(0,0,2.568,18.05,width+.022,1.112,front)
        band(0,0,3.552,18.011,width-.237,.31,shell)
        if i:band(0,-end,2.126,1.12,2.511,2.411,front)
        if m.detail:
            for sign in (-1,1):
                band(0,sign*6.48,.358,2.841,2.827,.534,front)
                band(0,sign*6.55,3.756,3.94,1.998,.188,lower)
                u=sign*(width*.5+.044)
                for j in range(4):
                    v=(j-1.5)*4.377
                    band(u,v,2.291,1.663,.083,2.351,lower)
                    for s in (-1,1):
                        band(u+.049*sign,v+.401*s,2.536,.618,.061,.911,glasswork)
                    band(u+.064*sign,v,2.287,.063,.061,2.211,front)
                for j in range(3):
                    for s in (-1,1):
                        band(u,(j-1)*4.377+s*.643,2.56,1.117,.058,.916,glasswork)
                band(u,4.393,3.251,1.88,.045,.251,lit(marker))
                band(u,7.881,2.532,.671,.08,.855,glasswork)
        for t in (-1,1):
            if i != (0 if t<0 else cars-1):continue
            band(0,t*end,2.227,.327,width+.046,2.664,front)
            band(0,t*(end+.166),2.52,.091,width-.19,1.137,glass("293747"))
            band(0,t*(end+.199),2.27,.097,.711,2.538,shell)
            band(0,t*(end+.274),2.526,.069,.488,.961,glass("354359"))
            band(0,t*(end+.303),3.25,.068,.489,.474,lit(marker))
            for s in (-1,1):
                c="fff1bc" if t<0 else "ef3623"
                band(s*1.088,t*(end+.184),1.45,.071,.352,.273,lit(c))
                if not moving:m.light(*p(s*1.088,t*(end+.504),1.45),5.93,c,True)
