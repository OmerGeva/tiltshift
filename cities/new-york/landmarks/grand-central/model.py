"""Grand Central Terminal. CityGML 1035381, the Park Avenue viaduct
and a miniature of the sculpture over the Tiffany clock on 42nd Street.
"""
from math import sin, cos, pi, sqrt
from art import metal, glass, warm, lit, washed, ceramic, ashlar, standing_seam, rectangle
from details import archway, pediment, doric, statue, roundel, lamp, hip
from bridges import sweep, Deck
from lettering import sign

PLACE=dict(name="Grand Central Terminal",at=[-73.9772353,40.75273022],
           angle=-29.21,order=7,group="station",replace=[[0,0,74,73],[.6,-121,13,47]],
           overpassCut=[[.8,-145,13.3,169], [0,-53.2,112,14],
                        [-53.3,56,12.4,218],[52.5,55,13,216]],
           clear=[[0,-51.2,104,12],[.7,-127,12.1,109],[-53,0,12,94],[53.5,0,11,91]],
           view=[.3,-41,23.35,18.97,63,29.21],frame=623,detail=151)
STONE=ashlar("ebdabd")
BAND="c3ad92"
BONE="f9e9cc"
GOLD="efcb89"
WHITE=ceramic("fff1ca")
BRASS=metal("9f865e")
GLASS=warm("415668")
WINDOW=glass("496171")
TIN=standing_seam("84af9d")
ROOF="889b9a"
IRON="647470"
TRIM="494e51"


def transit(m):
    m.box(0,-34.01,-1.8,86.4,20.14,37.52,STONE,top=ROOF)
    for x in (-37.08,37.66):
        m.box(x,9.27,-1.8,16.23,66.62,37.92,STONE,top=ROOF)
    m.box(.09,10,-1.37,59.46,64.58,19.52,BAND,top=ROOF)
    m.box(.6,8.73,15.62,56.69,38.73,17.02,BAND,top=ROOF)
    m.box(.6,35.26,17.3,61.3,14.51,18.63,STONE)
    # Glazed clerestories over the ticket hall, two long copper ridges and
    # a shallower ridge along the south end of the block.
    for j in range(18):
        def pt(i,x):
            a=pi*(i/18-.5)
            return x,9.03+19.3*sin(a),32.62+5.18*cos(a)
        for a,b in ((-27.76,-17.62),(-17.62,18.81),(18.81,28.95)):
            m.quad(pt(j,a),pt(j,b),pt(j+1,b),pt(j+1,a),TIN)
    m.box(.67,8.8,36.58,37.54,12.93,1.97,"8fa7a9")
    hip(m,.67,8.8,38.51,37.89,13.25,2.35,"dce2d6",29.12)
    for x in (-37.08,37.66):hip(m,x,9.27,36.09,16.64,67.1,5.75,TIN)
    hip(m,0,-34.01,35.65,87,20.61,6.21,TIN,68.22)
    hip(m,.6,35.26,35.86,61.3,14.73,5.41,TIN)
    if not m.detail:return
    for x in (-37.08,37.66):
        for sign_x in (-1,1):
            u=x+8.158*sign_x
            w=m.wall((u,-24),(u,42.5)) if sign_x==1 else m.wall((u,42.5),(u,-24))
            w.box(w.length/2,31.45,w.length+.4,1.04,1.21,BONE)
            w.box(w.length/2,35.51,w.length+.5,.97,.72,BONE)
            w.box(w.length/2,9.26,w.length+.6,.8,.9,BAND)
            for k in range(5):
                s=(k+.5)*w.length/5
                portal(w,s,10.19,8.4,18.4,k%2==0)
                doric(m,*w.xy(s-6.05,.72),10,21.72,.65,BONE,GOLD)
            w.row(15,.67,7.93,3.61,WINDOW)
    for x in range(-21,24,9):
        m.box(x,-16.9,18.11,6.08,6.42,5.46,ROOF)
        m.box(x,-26.11,36.88,5.62,3.64,2.72,ROOF)
        for u in (-1.44,1.44):
            m.column(x+u,-26.11,39.53,1.22,.25,TRIM,14)
        m.box(x,-24.67,38.31,.96,3.16,.85,"b7c3b2")
        m.box(x,-16.9,23.34,6.15,6.59,.4,"cecbbd")
        m.column(x,-16.9,23.68,2.61,.36,TRIM,16)


def portal(w,s,z,width,h,bright):
    m=w.model
    r=width/2
    base=z+h-r
    w.arch(s,z,width,h,GLASS if bright else WINDOW,.135,16)
    if not m.detail:return
    archway(w,s,base,r,.71,.37,BAND,BONE,.53,18)
    w.box(s,base+r-.3,1.87,.96,1.47,GOLD,.68)
    for j in range(-5,6):
        x=j*width/12
        w.panel(s+x,z,.28 if j%3==0 else .127,h-r+sqrt(r*r-x*x),TRIM,.218)
    for j in range(1,7):
        y=z+j*h/7
        a=width if y<=base else 2*sqrt(r*r-(y-base)**2)
        w.panel(s,y,a,.25 if j%2==0 else .145,TRIM,.224)
    for j in [-1,1]:w.box(s+j*(r+.34),z,.63,.72,base-z,BONE,.18)


def ornament(w,s,z):
    m=w.model
    # A winged helmet, dial in a carved surround, and pale figures on the sides.
    pediment(w,s,z,17.85,5.15,STONE,BONE,1.31)
    w.arch(s,z,7.24,6.39,BONE,1.54,18)
    roundel(w,s,z+3.03,2.9,BONE,BRASS,1.71,.23,24)
    w.clock(s,z+3.03,2.16,1.87,lit("d2f3fa"),"4f4a43")
    def p(u,v,d=1.51):return w.pt(s+u,z+v,d)
    m.lathe(*w.xy(s,1.41),[(1.14,z+5.22),(.64,z+7.22),(1.06,z+8.96),
                         (.44,z+9.48),(.52,z+10.01),(.29,z+10.61),(0,z+10.76)],WHITE,9)
    for side in [-1,1]:
        def at(x,h,d=1.51):return p(x*side,h,d)
        m.beam(at(.32,8.84),at(1.57,8.26),.4,WHITE,7,.22)
        m.beam(at(1.57,8.26),at(1.95,8.85+side*.81),.28,WHITE,6,.15)
        m.beam(at(.13,10.52),at(.94,11.08),.31,BONE,6,.02)
        m.beam(at(.48,8.61,.97),at(2.93,10.33,.97),.791,WHITE,6,.08)
        m.beam(at(2.67,4.08),at(4.67,5.53),.86,WHITE,7,.76)
        m.beam(at(4.5,5.47),at(4.85,6.38),.49,WHITE,7,.54)
        m.beam(at(4.1,4.77),at(6.88,3.19),.49,WHITE,6,.34)
        m.beam(at(4.11,3.04),at(6.47,3.14),.69,WHITE,7,.67)
        m.beam(at(6.5,3.27),at(8.82,1.05),.57,WHITE,7,.34)
        if m.detail:
            for j in range(6):
                m.beam(at(3.23+.63*j,4.46-.37*j,1.68),
                       at(3.92+.68*j,2.32-.19*j,1.76),.28,BONE,5,.76)
            m.light(*at(3.03,3.11,3.79),7.36,"ffc875")


def front(m):
    w=m.wall((-43.2,-44.08),(43.2,-44.08))
    s=43.2
    w.box(s,8.42,88.21,3.77,1.32,BAND,.55)
    w.box(s,29.83,87.89,4.13,1.71,BAND,.49)
    w.box(s,31.43,88.86,4.54,.83,BONE,.74)
    w.box(s,32.24,87.35,3.12,4.16,STONE,.69)
    w.box(s,36.31,87.62,3.49,.49,BONE,.62)
    for x in (-22.32,0,22.32):portal(w,s+x,9.61,11.46,18.72,True)
    for side in (-1,1):
        for x in (7.81,14.47,30.22):
            doric(m,*w.xy(s+side*x,1.69),9.62,20.32,1.04,BONE,BONE)
        w.box(s+side*37.69,9.25,10.32,2.27,20.99,STONE,.72)
        w.panel(s+side*11.17,9.41,4.58,11.93,WINDOW,.14)
        if m.detail:
            a=s+side*11.17
            w.box(a,21.44,4.86,1.4,.7,BONE,.37)
            roundel(w,a,25.74,2.14,"837964",GOLD,.19,.39,24)
            roundel(w,a,25.74,1.51,STONE,BRASS,.24,.1,24)
            for j in range(3):w.panel(a+(j-1)*1.22,9.56,.19,11.87,TRIM,.23)
            for i in range(4):
                u=s+side*(7.7+i*7.46)
                m.light(*w.xy(u,4.61),12.9,16.31,"ffd596")
            w.arch(s+side*37.31,32.49,8.26,6.33,BAND,2.55)
            roundel(w,s+side*37.31,35.14,1.57,BONE,GOLD,2.68,.18)
    ornament(w,s,36.58)
    for j in range(5):
        u=s+(j-2)*16.92
        w.panel(u,.24,13.2,7.82,warm("4c5e61"),.12)
        w.box(u,6.46,14.61,4.72,.395,"934c40",1.79)
        if m.detail:
            for i in range(-3,4):w.box(u+1.81*i,.23,.31,.63,7.36,TRIM,.34)
            m.light(*w.xy(u,3.5),6.1,9.13,"ffd193")
    if m.detail:
        for j in range(52):w.box(1+j*1.66,30.79,.75,1.52,.69,BONE,1.95)
        sign(w,"GRAND CENTRAL TERMINAL",s,32.87,1.35,BRASS,2.38,23.14)
        statue(m,*w.xy(s,4.25),10.17,1.52,"49605c","ccb799")


def viaduct(m):
    rail="7c877b"
    road="848b92"
    stone="dbceb7"
    points=[(.57,-229.71,4.82,10.3),(.84,-194,7.72,10.3),(1.07,-161.01,9.9,10.6),(.05,-76.69,10,10.6),(.55,-64.5,9.69,11)]
    sweep(m,points,1.15,rail,road,rail,True,.38,True)
    for side in (-1,1):
        path=[(.5+side*x,y,9.71,w) for x,y,w in [(2.83,-66,5.72),(3.11,-61,6),
                 (4.32,-57.89,7.5),(6.71,-55.6,9.06),(10.26,-54.19,9.82),
                 (13.12,-53.89,10.38),(40.13,-53.63,10.42),(45.63,-52.43,9.74),
                 (49.49,-49.77,9.43),(52.39,-45.56,9.07),(53.49,-40,9.07),
                 (53.56,-21,9.16),(53.06,14.3,9.07),(52.72,46,9.36),
                 (52.39,77,9.82),(52.26,114,9.64),(51.9,146,8.66)]]
        path.extend([(.5+side*x,y,z,9.38) for x,y,z in
                     ([(43.2,163,6.42),(38,178,3.09)] if side==1 else [(52.4,178,4.03)])])
        sweep(m,path,1.42,stone,road,BAND,side==1,.62)
        for y in range(-35,151,15):
            m.box(.5+side*52.71,y,-2,5.6,1.32,10.52,STONE)
        for x in (14,24,34,44):
            m.box(.5+side*x,-53.63,-1.5,1.77,7.76,10.12,STONE)
            if m.detail:
                portal(m.wall((side*x-4.17,-57.52),(side*x+4.17,-57.52)),4.17,.91,6.76,6.78,False)
                m.box(side*x,-58.71,5.84,7.76,2.78,.5,"ac3434")
                if x in (14,34):lamp(m,side*x,-58.27,9.71,4.33)
        if m.detail:
            for y in (-29,-15,5,28,49,70,92,114,133):
                lamp(m,.5+side*56.79,y,9.71,4.39)
            for y in (-171,-144,-117,-91,-66):lamp(m,.5+side*5.26,y,9.9,5.04)
    # Through arch over 42nd Street. A little cafe occupies the next bays.
    # The triangular island under the bronze connects the two ramps.
    m.prism([(-.08,-66.34),(1.07,-66.34),(5.83,-58.87),(14.8,-51.28),
             (45.18,-50.68),(45.1,-42.6),(-44,-42.6),(-44,-50.68),
             (-13.81,-51.28),(-4.85,-58.87)],8.24,9.68,stone,cap="c7bdab",bottom=True)
    m.prism([(.48,-59.11),(4.31,-53.19),(11.3,-48.36),(-10.2,-48.36),(-3.31,-53.19)],
            9.59,9.98,BAND,cap=BONE)
    m.box(.14,-46.72,9.59,86.55,5.18,.6,BAND,top=BONE)
    m.box(.26,-47.31,5.41,7.22,4.13,3.18,STONE)
    for x in (-4.61,5.61):
        w=m.wall((x,-92.33),(x,-60.87))
        archway(w,15.73,-9.53,17.85,1.18,1.15,rail,stone,.59,20)
    m.box(.61,-121.71,-.26,10.12,56.2,8.6,STONE)
    for y in (-61,-93,-114,-143,-163,-184,-206):
        m.box(.61,y,-1.4,9.14,2.46,8.19 if y<-169 else 10.08,BAND)
    if m.detail:
        m.box(.5,-93.11,2.43,9.71,1.63,4.64,warm("456163"))
        m.box(.5,-92.83,6.48,9.8,2.01,.78,"bd3426")
        m.light(.64,-91.34,5.28,10,"ffc881")
        for y in range(-89,-63,3):m.box(.53,y,8.18,10.31,.31,.56,IRON)


def build(m):
    transit(m)
    front(m)
    viaduct(m)
