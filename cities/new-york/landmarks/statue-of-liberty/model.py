"""Liberty Enlightening the World and Fort Wood.

The local y-axis follows the long podium stair. The crown, sleeve, tablet
and torch are composed in this same frame. The profile follows slices from
NYC's 2017 survey. Dimensions and proportions from NPS statue statistics.
"""
from math import pi, tau, cos, sin, hypot
from art import (circle, rectangle, scale, along, edges, washed, brass, metal,
                 glass, warm, lit, ashlar, lit_stone, pavers)
from lettering import sign
from sculpt import stitch, form, sweep

STAR=[(33,34.49),(33.07,18.15),(45.03,13.07),(34.61,1.18),(46.48,-9.23),
      (33.73,-16.67),(34.42,-35.84),(18.48,-33.31),(.99,-51.02),(-17.62,-32.64),
      (-32.72,-36.04),(-33.54,-16.11),(-46.78,-10.26),(-35.73,.48),(-46.74,12),
      (-33.74,18.05),(-33.64,33.98),(-17.25,34.06),(-11.91,46.97),(-3.27,39.05),
      (2.5,39.35),(10.26,47.73),(16.69,34.41)][::-1]
PLACE=dict(name="Statue of Liberty",group="monument",order=4,angle=32.45,
    at=[-74.04454277,40.68924567],offset=-3.34,
    view=[0,0,46.5,18.56,64,-51],detail=144,frame=566,
    anchor=[0,-2,85],replace=[[0,0,85,88]],clear=[[0,0,79,83]],area=STAR)

STONE=lit_stone("c4ae97")
LIGHT=lit_stone("e1ccb6")
BROWN=lit_stone("a38e7e")
BLOCK=ashlar("bda797")
PAVING=pavers("e3cfc0")
STEEL=metal("616872")
GATE=glass("504f4c")
COPPER=washed("69b8a4")
BRIGHT=washed("89cbb6")
SHADE=washed("4e9c8d")
DEEP=washed("327970")
DARK=metal("236863")


def fort(m):
    m.prism(scale(STAR,1.021),-1,11.46,BLOCK,PAVING,scale(STAR,.993))
    for k,h,tint in ((1,.71,STONE),(1.005,.237,LIGHT)):
        ring=scale(STAR,k)
        z=11.46 if h>.5 else 12.17
        inner=scale(ring,.969)
        for (a,b),(c,d) in zip(edges(ring),edges(inner)):
            m.prism([a,b,d,c],z,z+h,tint)
    # Broad terraced base, with two flights of steps on either end.
    m.prism(rectangle(0,0,41.52,41.87),11.45,16.23,STONE,PAVING,rectangle(0,0,40.3,40.43))
    m.box(0,0,16.21,40.78,40.78,.391,LIGHT,top=PAVING)
    m.box(0,0,16.56,26.14,26.07,3.93,STONE,top=PAVING)
    m.box(0,0,20.45,26.48,26.56,.42,LIGHT,top=PAVING)
    for side in (-1,1):
        for z,h,deck,back,dist,width,wall in ((11.47,5.14,23.57,18.93,4.88,9.24,13.65),
                                             (16.61,4.26,15.77,11.47,4.03,9.15,12.25)):
            steps=round(h/.19) if m.detail else 5
            for i in range(steps):
                d=deck-back+dist*(1-i/steps)
                m.box(0,side*(back+d*.5),z+i*h/steps,width,d,h/steps,LIGHT)
            for s in (-1,1):
                m.box(s*(width+wall)/4,side*(deck+back)*.5,z,(wall-width)*.5,deck-back,h,STONE)
                m.box(s*(width+wall)/4,side*(deck+back)*.5,z+h,(wall-width)*.5+.19,deck-back+.19,.09,LIGHT)
                if not m.detail:continue
                for k in range(6):
                    u=(k+.5)/6
                    m.box(s*(width/2+.6+k*.035),side*(deck+dist*u),z,
                          1.2-k*.085,dist/6,h*(1-u)+.55,STONE)
                for x in (width/2,1.36):
                    start=(s*x,side*(deck+dist),z)
                    end=(s*x,side*deck,z+h)
                    m.wire((*start[:2],z+.96),(*end[:2],z+h+.96),.034,STEEL)
                    for j in range(6):
                        a=along(start,end,j/5)
                        m.wire(a,(*a[:2],a[2]+.96),.045,STEEL)
        if not m.detail:continue
        for sign_ in (-1,1):
            x=sign_*20.26
            m.box(x,side*8.22,12.41,.48,5.15,3.14,GATE)
            m.box(x,side*8.22,15.53,.97,5.43,.21,LIGHT)
    if not m.detail:return
    for w in m.walls(STAR):
        mid=w.length/2
        w.panel(mid,11.16,w.length,.3,BROWN,.023)
        for i in range(1,round(w.length/4.56)):
            s=i*w.length/round(w.length/4.56)
            w.panel(s,8.31,.74,1.17,BROWN,.321)
            w.panel(s,8.55,.49,.78,GATE,.342)
        m.light(*w.pt(mid,4.55,2.25),8.2,"ffce83")
    for w in m.walls(rectangle(0,0,39.68,39.8)):
        for s in (4.6,8.6,w.length-8.6,w.length-4.6):
            w.box(s,16.6,1.1,.68,.29,STEEL)
            w.panel(s,16.8,.91,.16,lit("fff7dc"),.359)
            m.light(*w.pt(s,17.1),11.2,"ffd499")
        for a,b in ((.1,12.69),(w.length-12.69,w.length-.1)):
            for z in (16.79,17.61):
                m.wire(w.pt(a,z),w.pt(b,z),.039,STEEL)
            for j in range(19):
                s=a+(b-a)*j/18
                m.wire(w.pt(s,16.63),w.pt(s,17.61),.026,STEEL)


def pedestal(m):
    # Hunt's podium, rusticated corners and colonnaded loggia.
    def layer(z,h,w,upper,tint):
        m.prism(rectangle(0,0,w,w),z,z+h,tint,tint,rectangle(0,0,upper,upper),True)
    for a,b,w,d,p in [
        (20.85,21.64,20.07,20.07,LIGHT),(21.64,22.1,19.68,19.68,BROWN),
        (22.1,23.18,19.42,18.57,STONE),(23.18,23.51,18.65,18.65,LIGHT),
        (23.51,26.57,17.52,17.52,STONE),(26.57,27.31,18.42,18.42,LIGHT),
        (27.31,28.74,18.42,16.38,STONE),(28.74,29.4,16.45,16.45,LIGHT),
        (29.4,33.65,15.65,15.24,STONE),(33.65,34.04,15.91,15.91,LIGHT),
        (34.04,39.76,11.73,11.73,BROWN),(39.75,40.31,15.55,15.55,STONE),
        (40.31,41.14,15.63,16.95,STONE),(41.14,41.47,17.15,17.15,LIGHT),
        (41.47,44.31,13.25,13.25,STONE),(44.31,44.89,13.67,13.67,LIGHT),
        (44.89,46.02,13.32,14.07,STONE),(46.02,46.39,14.07,14.07,LIGHT),
        (46.39,46.94,12.5,12.5,DEEP)]:
        layer(a,b-a,w,d,p)
    for w in m.walls(rectangle(0,0,15.16,15.16)):
        c=w.length/2
        for s in (1.47,w.length-1.47):
            w.box(s,34,2.94,3.04,5.77,BLOCK,-1.511)
            if not m.detail:continue
            for i in range(7):
                w.box(s,34.04+.81*i,2.87,.22,.703,STONE,.056)
                w.box(s+.958*(-1)**i,34.04+.81*i,.967,.298,.703,LIGHT,.055)
        for k in range(4):
            s=c+(k-1.5)*2.98
            w.box(s,34.03,.872,1.98,5.65,STONE,-.934)
            if not m.detail:continue
            w.box(s,34.03,1.066,2,.327,LIGHT,-.939)
            w.box(s,39.37,1.126,2.1,.287,LIGHT,-.893)
            w.box(s,39.61,1.459,2.18,.206,LIGHT,-.87)
            w.box(s,34.33,.612,.071,5.01,LIGHT,.062)
        w.panel(c,34.19,1.45,2.04,warm("4d5659"),-1.687)
        w.panel(c,42.03,1.14,1.52,GATE,-.937)
        for j in range(7):
            s=c+2.62*(j-3)
            w.box(s,41.42,.716,.728,1.04,STONE,.572)
            if m.detail:w.box(s,42.42,.85,.85,.185,LIGHT,.575)
            if j==6:continue
            w.box(s+1.31,41.46,2.01,.54,.69,LIGHT,.601)
            if m.detail:
                for h in (42.27,42.46):
                    m.wire(w.pt(s,h,.591),w.pt(s+2.62,h,.591),.034,STEEL)
        if not m.detail:continue
        for k in range(7):
            s=c+2.52*(k-3)
            w.box(s,23.63,2.23,.455,2.76,STONE,1.31)
            w.panel(s,23.85,1.95,2.31,BROWN,1.55)
            w.panel(s,23.97,1.76,2.04,STONE,1.57)
            m.beam(w.pt(s,26.49,1.65),w.pt(s,26.49,1.83),.435,LIGHT,10)
            m.beam(w.pt(s,26.49,1.79),w.pt(s,26.49,1.87),.364,BROWN,10)
        for k in (1,2,3,4):
            for s in (1.49,w.length-1.49):
                w.box(s,28.8+.875*k,3.04,.38,.768,STONE,.12)
        for k in (-1,1):
            m.light(*w.pt(c+6.58*k,42.53,.3),13.61,"ffde9c")
            m.light(*w.pt(c+3.05*k,35,-.9),4.83,"ffc486")
    ring=[(-5.29,-6.21),(5.28,-6.21),(6.12,-5.27),(6.12,5.3),
          (5.26,6.11),(-5.27,6.11),(-6.18,5.31),(-6.18,-5.27)]
    m.prism(ring,46.94,47.94,COPPER,BRIGHT)
    m.prism(scale(ring,.987),47.93,48.25,BRIGHT,COPPER,scale(ring,.889))
    if m.detail:
        for w in m.walls(ring):
            for k in range(round(w.length/.694)):
                w.box(.29+k*.694,47,.059,.083,.885,BRIGHT,.024)


def robes(m):
    # The weight is on the left foot. A pleated underskirt flares toward
    # the plinth. The outer layer wraps diagonally up to the left shoulder.
    rows=[(48.17,-.38,.05,5.52,5.05),(49.01,-.09,-.14,5.13,4.66),
          (52.15,.22,-.23,4.91,4.71),(56.61,.58,-.71,4.59,4.28),
          (60.9,.67,-.93,4.37,4.15),(65.91,.41,-1.19,4.48,4.21),
          (69.71,.28,-1.26,3.94,3.81),(72.73,.11,-1.1,4.22,3.74),
          (74.16,.07,-.79,3.81,3.18),(75.1,0,-.83,2.33,2.17),
          (75.57,-.08,-1.14,1.54,1.74)]
    n=76 if m.detail else 22
    def shape(a,z,extra=0):
        i=0
        while i<len(rows)-2 and rows[i+1][0]<z:i+=1
        f=(z-rows[i][0])/(rows[i+1][0]-rows[i][0])
        _,x,y,r,s=along(rows[i],rows[i+1],f)
        t=a+.106*sin(a+.37)*(z-48)/12
        g=(.246*sin(14*t+.44)+.137*cos(23*t-.82)) if m.detail else .124*cos(9*t)
        roughness=1-min(.67,max(0,(z-49)/13))
        size=g*roughness+extra
        return (x+(r+size)*sin(a),y-(s+size)*cos(a),z)
    stitch(m,[[shape(tau*i/n,z) for i in range(n)] for z,*_ in rows],SHADE)
    outer=[]
    for j in range(14 if m.detail else 7):
        f=j/(13 if m.detail else 6)
        ring=[]
        for i in range(n):
            t=tau*i/n
            hem=54.35+5.52*sin(t)+1.19*sin(2*t-.73)+.19*cos(5*t)
            if m.detail:hem+=.29*cos(11*t)
            z=hem+(75.11+.28*sin(t)-hem)*f
            a=t+(1-f)*.033+f*(.51+.261*cos(t))
            u=t+sin(t-.24*f)*.17
            d=.355+.25*(1-f)+.247*cos(7*u)+.114*sin(12*u)
            if m.detail:d+=.068*sin(19*u+.36*f)+.049*cos(26*u)
            d+=.47*(1-f)*max(0,cos(t-.45))
            ring.append(shape(a,z,d))
        outer.append(ring)
    stitch(m,outer,COPPER,caps=False)
    stitch(m,[outer[0],[(x*.88,y*.87,z+.15) for x,y,z in outer[0]]],BRIGHT,caps=False)
    neck=[(.21+1.21*sin(tau*i/n),-1.56-1.27*cos(tau*i/n),75.57) for i in range(n)]
    stitch(m,[outer[-1],neck],COPPER,caps=False)
    # Long ridges emerge from the cloth, turn across the front and taper
    # behind the shoulder. The shared under-surface closes the valleys.
    def ridge(centers,paint):
        strip=[]
        for a,z,w,h,d in centers:
            # A round crest and two unequal sides, buried in the under-surface.
            section=[]
            for u,q in ((-1,-.61),(-.61,.59),(-.17,.94),(.19,1),(.51,.78),(.85,.24),(1,-.31)):
                section.append(shape(a+u*w,z,d+h*q))
            strip.append(section)
        stitch(m,strip,paint,closed=False,caps=False)
    ridge([(-1.93,64,.02,.05,.07),(-1.61,64.69,.25,.39,.52),(-1.26,65.54,.31,.77,.54),
           (-1.02,66.49,.296,.781,.532),(-.72,67.92,.27,.66,.57),
           (-.41,69.42,.26,.71,.573),(-.04,71.25,.28,.61,.49),
           (.26,72.97,.284,.67,.46),(.48,74.19,.284,.64,.41),
           (.68,74.91,.356,.58,.39),(1.03,75.35,.39,.21,.18),
           (1.22,75.51,.39,.08,.08)],BRIGHT)
    if m.detail:
        ridge([(-1.4,61.51,.06,.17,.22),(-1.16,62.73,.21,.57,.663),
               (-.83,64.52,.183,.57,.572),(-.49,66.76,.21,.674,.51),
               (-.18,69.01,.214,.62,.469),(.24,71.99,.22,.61,.49),
               (.52,73.84,.196,.42,.481),(.67,74.91,.161,.23,.28)],COPPER)
        ridge([(-1.03,55.48,.01,.09,.11),(-.83,56.61,.13,.66,.71),
               (-.53,58.19,.14,.641,.73),(-.139,61.19,.164,.594,.678),
               (.246,65.73,.161,.42,.591),(.53,70.73,.12,.29,.45),
               (.67,74.57,.052,.01,.068)],BRIGHT)
        ridge([(.38,58.09,.046,.164,.34),(.447,60.02,.083,.39,.72),
               (.63,63.74,.13,.52,.74),(.68,67.37,.15,.55,.77),
               (.73,71.64,.19,.39,.61),(.741,74.62,.112,.07,.24)],COPPER)
    sweep(m,[(-3.63,-1.8,72.51,.03),(-4.23,-1.16,70.23,.52),(-4.198,.53,68.93,.79),
             (-3.12,2.04,67.35,.93),(-1.27,3.076,66.68,1.081),(.618,3.36,66.48,1.064),
             (1.831,3.36,67.62,.731),(2.161,2.17,70.19,.45),(2.161,1.68,71.34,.062)],
          COPPER,10,(0,1,0),.648)
    sweep(m,[(2.781,-.73,73.76,.12),(2.55,.79,74.21,.81),(2.71,2.03,73.01,1.038),
             (2.09,2.94,67.31,.846),(1.53,3.04,63.5,.804),(.92,3.25,59.02,.51),(1.47,2.81,54.48,.02)],
          BRIGHT,9,(0,1,0),.56)
    # Sandal and links.
    m.ellipsoid(1.68,-4.77,48.58,1.27,.83,.661,COPPER,12,6,.21)
    if m.detail:
        for j in range(5):
            m.ellipsoid(.9+j*.386,-5.45+.12*j,48.48,.254,.42,.27-.024*j,BRIGHT,7,4)
        for j in range(10):
            x=4.36-.387*j
            y=3.82+.13*j
            p=[(x+.36*cos(tau*i/8),y+.191*sin(tau*i/8)*(j%2),48.43+.191*sin(tau*i/8)*(1-j%2))
               for i in range(8)]
            m.rail(p,.087,DARK,5,True)


def tablet(m):
    # Tilted marble slab. Edges are 4.14 by 7.19 by .61 m.
    v=(.451,.357,.818)
    u=(.428,-.884,.15)
    def unit(x):return tuple(q/hypot(*x) for q in x)
    def cross(a,b):return tuple(a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1)))
    v=unit(v)
    normal=unit(cross(u,v))
    u=cross(v,normal)

    class Plane:
        model=m
        def pt(self,s,z,out=0):
            return tuple(c+(s-2.07)*a+(z-3.595)*b+out*d for c,a,b,d in zip((6.86,-.65,68.89),u,v,normal))

    w=Plane()
    def edge(d):
        return [w.pt(0,0,d),w.pt(4.14,0,d),w.pt(4.14,7.19,d),w.pt(0,7.19,d)]
    stitch(m,[edge(-.305),edge(.305)],BRIGHT,caps=False)
    m.quad(*edge(.305),COPPER)
    m.quad(*edge(-.305)[::-1],COPPER)
    sweep(m,[(3.39,1.62,72.1,1.42),(4.81,2.23,69.01,1.63),(5.7,2.42,66.51,1.68),
             (6.47,2.02,66.1,1.16),(7.11,.26,66.58,1.03),(7.95,-1.07,68.08,1.02),(8.29,-1.571,68.85,.845),(8.62,-1.88,69.57,.154)],COPPER,10)
    sweep(m,[(3.09,.47,73.89,.951),(4.37,1.46,72.11,1.43),(5.28,1.88,69.8,1.39),
             (5.68,2.45,67.85,1.571),(5.62,2.71,65.29,1.174),(5.51,2.62,64.61,.74),(5.21,1.91,64.38,.326)],BRIGHT,9)
    if not m.detail:return
    for words,z in (("JULY",5.47),("IV",4.4),("MDCC",3.33),("LXXVI",2.26)):
        sign(w,words,2.07,z,.68,DEEP,.347,None,.059)
    m.rail([w.pt(x,z,.334) for x,z in ((.16,.17),(3.98,.17),(3.98,7.02),(.16,7.02))],.049,BRIGHT,5,True)
    # Fingers around the edge and the opposing thumb behind it.
    for i in range(4):
        z=3.52+i*.577
        sweep(m,[(*w.pt(3.13,z,-.76),.34),(*w.pt(4.17,z,-.52),.32),
                 (*w.pt(4.29,z,.263),.321),(*w.pt(3.93,z+.041,.546),.285),
                 (*w.pt(3.53-.076*i,z+.12,.511),.233),(*w.pt(3.47-.081*i,z+.14,.4),.087)],COPPER,8)
    sweep(m,[(*w.pt(3.86,3.61,-.688),.372),(*w.pt(3.16,4.86,-.64),.39),
             (*w.pt(2.63,5.45,-.57),.212)],SHADE,8)


def face(m):
    # The neck, the pinned hair and a few larger planes of the face.
    n=22 if m.detail else 10
    form(m,[(73.1,0,-.91,2.46,2.65),(74.94,-.02,-1.19,1.55,1.75),
            (76.41,.11,-1.37,1.19,1.47),(78.58,.1,-1.4,1.28,1.65)],SHADE,n)
    m.ellipsoid(0,-.37,78.39,2.11,1.52,2.51,SHADE,n,9 if m.detail else 5)
    form(m,[(76.31,.02,-2.8,.37,.5),(76.52,.02,-2.58,.853,1.017),
            (77.01,.04,-2.24,1.27,1.367),(77.71,.05,-2.18,1.49,1.461),
            (78.12,.05,-2.19,1.546,1.399),(78.65,.05,-2.12,1.578,1.471),
            (79.01,.05,-2.1,1.56,1.543),(80.28,.05,-1.86,1.68,1.661),
            (81.24,.05,-1.42,1.12,1.158)],COPPER,n)
    for s in (-1,1):
        m.ellipsoid(.05+1.41*s,-1.99,77.68,.321,.391,.551,SHADE,9,4)
        # The sweep from the parting over each temple.
        sweep(m,[(.05,-3.39,79.93,.369),(.82*s,-3.29,79.69,.44),
                 (1.51*s,-2.72,79.13,.501),(1.72*s,-1.88,78.31,.495),
                 (1.62*s,-.67,77.96,.54),(1.01*s,.18,78.03,.369)],
              BRIGHT,10 if m.detail else 5,(0,0,1),1.22)
        sweep(m,[(1.57*s,-.92,78.47,.524),(1.66*s,-.31,77.56,.612),
                 (1.75*s,.24,76.81,.47),(2.31*s,.82,75.21,.386),
                 (2.44*s,1.33,74.46,.09)],SHADE,8,(1,0,0))
        if not m.detail:continue
        for j in range(3):
            a=.211*j
            sweep(m,[(.02,-3.74+a*.15,79.8+a,.076),(.721*s,-3.7+a*.15,79.51+a,.137),
                     (1.53*s,-3.114+a*.31,78.74+a,.145),(1.994*s,-2.07,78.09+a,.128),
                     (2.024*s,-.68,77.72+a,.112),(1.49*s,.23,77.79+a,.021)],
                  COPPER,5)
        # Soft low relief for eyelid, brow and lip.
        sweep(m,[(.16*s+.05,-3.61,78.41,.12),(.63*s+.05,-3.545,78.52,.134),
                 (.99*s+.05,-3.276,78.51,.091),(1.258*s+.05,-2.97,78.37,.039)],
              BRIGHT,6,(0,0,1),.688)
        sweep(m,[(.309*s+.05,-3.566,78.116,.031),(.613*s+.05,-3.523,78.159,.089),
                 (.948*s+.05,-3.328,78.14,.055),(1.079*s+.05,-3.173,78.152,.015)],
              DEEP,7,(0,0,1),.78)
        sweep(m,[(.307*s+.05,-3.552,78.084,.016),(.665*s+.05,-3.472,78.02,.064),
                 (1.042*s+.05,-3.19,78.128,.021)],BRIGHT,7)
    form(m,[(77.44,.05,-3.65,.121,.141),(77.54,.05,-3.692,.327,.236),
            (77.67,.05,-3.792,.22,.256),(78.19,.05,-3.548,.16,.25),
            (78.62,.05,-3.434,.202,.226)],COPPER,9 if m.detail else 5)
    if m.detail:
        m.ellipsoid(.05,-3.595,77.026,.434,.074,.089,BRIGHT,11,5)
        sweep(m,[(-.439,-3.536,77.094,.011),(-.192,-3.625,77.121,.047),(.042,-3.684,77.092,.041),
                 (.284,-3.639,77.117,.047),(.531,-3.543,77.084,.011)],DEEP,7)
        for s in (-1,1):
            m.ellipsoid(.05+s*.239,-3.715,77.512,.121,.174,.089,SHADE,7,4)


def crown(m):
    # Seven rays. The rim dips at the back. A band of 25 observation windows
    # runs between two rolled edges along the front of the diadem.
    n=44 if m.detail else 16
    def pt(t,r,h):
        return (r*sin(t),-1.689-r*cos(t),h+.481*cos(t))
    def band(r,h):return [pt(tau*i/n,r,h) for i in range(n)]
    stitch(m,[band(1.854,79.29),band(2.132,79.73),band(2.211,80.47),
              band(2.131,80.67),band(1.65,81.018),band(.821,81.26),band(.23,81.358)],
           lambda i,j: DARK if i==1 else COPPER if i<3 else BRIGHT)
    if m.detail:
        for z,r in ((79.655,2.144),(80.53,2.235),(80.68,2.184)):
            m.rail(band(r,z),.078,BRIGHT,6,True)
        for i in range(26):
            a=(i-12.5)*.191
            m.beam(pt(a,2.146,79.686),pt(a,2.24,80.551),.071,BRIGHT,5)
            if i<25:
                t=a+.0955
                m.quad(pt(t-.063,2.169,79.829),pt(t+.063,2.169,79.829),
                       pt(t+.063,2.24,80.391),pt(t-.063,2.24,80.391),
                       warm("31565a") if i%4!=2 else glass("374a53"))
    for i in range(-3,4):
        a=i*.659
        tip=pt(a,4.934-1.43*(cos(a)+.1),80.04+max(0,cos(a))*2.26)
        a0=pt(a-.148,1.986,80.632)
        a1=pt(a+.148,1.986,80.632)
        rim=pt(a,1.763,81.069)
        base=pt(a,2.178,80.184)
        m.tri(a0,a1,tip,COPPER)
        m.tri(a0,tip,rim,BRIGHT)
        m.tri(tip,a1,rim,COPPER)
        m.tri(base,tip,a0,SHADE)
        m.tri(base,a1,tip,SHADE)


def sleeve(m):
    sweep(m,[(-1.21,-1.05,72.03,1.59),(-2.66,-1.2,73.52,1.97),
             (-3.61,-1.81,75.99,1.766),(-3.81,-2.14,78.21,1.117),
             (-3.858,-2.75,79.53,1.032),(-4.118,-3.31,81.51,1.12),
             (-4.36,-4.21,83.31,.917),(-4.51,-5.13,84.91,.79),
             (-4.51,-5.62,86.63,.89)],COPPER,14 if m.detail else 7,(1,0,0),1.14)
    # Scalloped cuff and the three deep folds beneath the elbow.
    form(m,[(70.43,-2.76,-1.71,.97,1.32),(71.44,-3.51,-1.62,1.447,2.09),
            (73.05,-3.86,-1.72,1.652,2.21),(74.42,-4.04,-1.87,1.81,2.39),
            (75.67,-4.202,-1.96,1.761,2.41),(76.84,-4.04,-2.06,1.621,2.28),
            (77.88,-3.96,-2.29,1.178,1.371)],SHADE,13)
    for i in range(4 if m.detail else 2):
        u=i if m.detail else 2*i
        v=u*.081
        sweep(m,[(-2.13,-2.23,77.67-u*.69,.052),(-2.61,-3.57,76.81-u*.981,.273),
                 (-3.32,-4.081,76.12-u*.987,.308),(-4.112,-4.32+v,75.73-u*1.071,.369),
                 (-4.986,-4.04+v*2,75.41-u*1.036,.389),(-5.68+v,-3.243,75.55-u*.931,.497),
                 (-5.887+v*2,-2.17,75.88-u*.84,.489),(-5.668+v*2,-1.144,76.51-u*.78,.419),
                 (-5.11+v,-.501,77.02-u*.753,.381),(-4.48,.044,77.28-u*.671,.277),
                 (-3.51,.071,77.19-u*.611,.061)],
              BRIGHT if i%2==0 else COPPER,8,(0,0,1),1.29)
    m.ellipsoid(-4.39,-6.061,85.81,1.082,1.081,1.76,COPPER,11,7)
    if not m.detail:return
    for i in range(4):
        z=84.73+i*.551
        sweep(m,[(-5.01,-5.918,z-.15,.391),(-5.568,-6.483,z,.319),
                 (-5.482,-7.014,z+.104,.314),(-4.931,-7.43,z+.15,.334),
                 (-4.395,-7.344,z+.31,.271),(-4.202,-7.22,z+.34,.127)],
              COPPER,8,(0,0,1),.83)
    sweep(m,[(-3.83,-5.735,85.43,.477),(-3.811,-6.57,86,.381),(-4.067,-7.097,86.93,.367),
             (-4.55,-7.34,87.301,.32),(-4.835,-7.29,87.326,.162)],BRIGHT,8)


def torch(m):
    x,y=-4.748,-6.758
    n=28 if m.detail else 12
    m.lathe(x,y,[(.06,82.53),(.28,82.72),(.29,82.93),(.46,83.04),
                 (.435,83.29),(.581,83.45),(.65,83.69),(.603,84.59),
                 (.667,87.47),(.941,87.69),(.918,87.86),(.783,87.93),
                 (1.338,88.323),(1.72,88.424),(1.734,88.626),(1.371,88.76),
                 (.876,88.76),(.803,89.683),(1.046,89.826),(.827,90.18)],COPPER,n)
    if m.detail:
        for i in range(n):
            t=i*tau/n
            m.beam((x+.769*cos(t),y+.769*sin(t),87.9),
                   (x+1.671*cos(t),y+1.671*sin(t),88.443),.068,BRIGHT,5)
            if i%2:continue
            ring=[]
            for j in range(11):
                a=pi*j/10
                u=t+.225*cos(a)
                r=1.33+.24*sin(a)
                ring.append((x+r*cos(u),y+r*sin(u),88.723+.743*sin(a)))
            m.rail(ring,.069,SHADE)
            m.beam((x+1.514*cos(t),y+1.514*sin(t),89.38),
                   (x+1.584*cos(t),y+1.584*sin(t),89.627),.12,BRIGHT,6,.024)
        m.edge(circle(x,y,1.536,n),89.51,.051,BRIGHT)
    else:m.column(x,y,88.59,1.49,.851,SHADE,n,1.6)
    # Gilded flame, in three overlapping leaves.
    gold=brass("ffce59")
    form(m,[(89.892,x,y,.614,.614),(90.48,x-.149,y,.966,.866),
            (91.21,x-.1,y-.07,.743,.78),(92.104,x+.173,y+.091,.557,.37),
            (92.99,x+.33,y+.34,.021,.026)],gold,n//2)
    sweep(m,[(x-.19,y,90.24,.289),(x-.767,y-.16,90.72,.411),
             (x-1.14,y+.04,91.774,.049)],gold,7)
    sweep(m,[(x+.11,y,90.14,.376),(x+.52,y-.353,90.71,.378),
             (x+1.11,y-.03,91.69,.266),(x+1.317,y+.29,92.437,.015)],brass("ffe588"),7)
    m.light(x,y,91.71,7.71,"ffb03a",True)


def build(m):
    fort(m)
    pedestal(m)
    robes(m)
    tablet(m)
    face(m)
    crown(m)
    sleeve(m)
    torch(m)
