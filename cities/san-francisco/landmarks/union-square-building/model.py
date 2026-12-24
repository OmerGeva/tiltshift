"""Union Square Building, 285-295 Geary Street and 246 Powell Street.

Local +Y faces Geary Street and Union Square, -X faces Powell Street.
Two joined seven-story fronts share one roof. See source.json.
"""
from art import ashlar, glass, metal, washed, window

# Roof outline of the city footprint. It includes the cornice overhang.
FOOT = [(12.45,-13.25), (12.88,12.74), (11.56,12.71), (11.56,12.21),
        (10.1,12.25), (10.1,13.25), (-12.87,13.25), (-12.88,-13.18)]
PLACE = dict(name="Union Square Building", at=[-122.40794464,37.7871951],
             angle=8.95, group="building", replace=[FOOT],
             view=[-2,2,14.5,19.35,52,168], detail=60)

W, E, S, N = -12.3, 12.4, -13.25, 12.4      # wall planes
PARTY = -3.9                                # wall between the two fronts
ROOF, TOP, TOP_EAST = 26.4, 27.6, 27.15
SILLS = (6.75, 10.15, 13.5, 16.85, 20.2, 23.75)
WELL = (1.95, 5.5, -11.6, .4)               # x0, x1, y0, y1
WELL_FLOOR = 6

TAUPE = ashlar("aaa092")
PIER = ashlar("e2dccd")
PALE = ashlar("d2ccbf")
STONE = "e4dece"
TRIM = "d8d1c1"
SHADE = "8d8578"
PANEL = "8b867d"
SIDE = "bdb5a7"
ROOFING = "b9b9b5"
COPING = "d5d3cb"
FRAME = metal("4a4c4c")
IRON = metal("77786f")
STEEL = metal("8d9290")
UNIT = metal("bfc2c0")
DARK = glass("44545b")
SHOP = glass("6d8b91")
LIT = window("4d5a5e")
SHOP_LIT = window("6d8b91")
AWNING = "2f5fae"


def pane(m, w, s, z, wide, high, lit, out=.05):
    """One room. The same rooms are lit at both detail levels."""
    if m.detail:
        w.panel(s, z-.1, wide+.22, high+.2, FRAME, out)
        w.panel(s, z, wide, high, LIT if lit else DARK, out+.04)
        w.box(s, z+high*.5-.04, wide, .06, .08, FRAME, out+.07)
    else:
        w.panel(s, z, wide+.1, high, LIT if lit else DARK, out)


def awning(m, w, s, z, wide):
    a, b = s-wide/2, s+wide/2
    m.quad(w.pt(a,z,1.05), w.pt(b,z,1.05), w.pt(b,z+1.15,.08), w.pt(a,z+1.15,.08), AWNING)
    if m.detail:
        m.quad(w.pt(a,z-.22,1.05), w.pt(b,z-.22,1.05), w.pt(b,z,1.05), w.pt(a,z,1.05), AWNING)
        m.tri(w.pt(a,z,.08), w.pt(a,z,1.05), w.pt(a,z+1.15,.08), AWNING)
        m.tri(w.pt(b,z,1.05), w.pt(b,z,.08), w.pt(b,z+1.15,.08), AWNING)


def escape(m, w, s, wide):
    """Iron balconies with one ladder per floor."""
    if not m.detail:
        return
    for i, sill in enumerate(SILLS):
        z = sill-.35
        w.box(s, z, wide, .95, .1, IRON, .62)
        w.box(s, z+.95, wide, .05, .06, IRON, 1.08)
        w.box(s, z+.5, wide, .04, .04, IRON, 1.08)
        for k in range(7):
            w.box(s+wide*(k/6-.5)*.98, z+.1, .05, .05, .88, IRON, 1.08)
        if i:
            t = 1 if i%2 else -1
            m.beam(w.pt(s-t*wide*.32,SILLS[i-1]-.25,.75), w.pt(s+t*wide*.32,z,.75), .055, IRON, 4)
            m.beam(w.pt(s-t*wide*.32,SILLS[i-1]-.25,.98), w.pt(s+t*wide*.32,z,.98), .055, IRON, 4)


def shopfront(m, w, a, b, bays, ground, end, lit):
    """Glass follows the sidewalk, which drops from Geary toward O'Farrell."""
    wide = (b-a)/bays
    for i in range(bays):
        s0, s1 = a+i*wide+.09, a+(i+1)*wide-.09
        z0 = ground+(end-ground)*(s0-a)/(b-a)+.32
        z1 = ground+(end-ground)*(s1-a)/(b-a)+.32
        m.quad(w.pt(s0,z0,.12), w.pt(s1,z1,.12), w.pt(s1,4.65,.12), w.pt(s0,4.65,.12),
               SHOP_LIT if i in lit else SHOP)
        if m.detail:
            w.box(s1+.09, min(z0,z1)-.1, .14, .18, 4.75-min(z0,z1), FRAME, .14)
    if m.detail:
        m.quad(w.pt(a,ground-1.6,.15), w.pt(b,end-1.6,.15),
               w.pt(b,end+.34,.15), w.pt(a,ground+.34,.15), "5c5a55")


def corner_front(m, w, a, b, bays, paired, rooms, last=False):
    """Taupe walls between rusticated light piers, under a bracketed cornice."""
    step = (b-a)/bays
    for i in range(bays):
        s = a+(i+.5)*step
        for f, sill in enumerate(SILLS):
            high = 2.45 if f==0 else 1.95 if f<5 else 1.85
            lit = (i,f) in rooms
            if paired and f:
                for k, d in enumerate((-.68,.68)):
                    pane(m, w, s+d, sill, .95, high, lit and k==(i+f)%2)
                    if m.detail and f<5:
                        w.box(s+d, sill+high+.08, .36, .22, .5, STONE, .1)
            else:
                wide = 2.6 if paired else 1.75 if (f<5 or i!=1) else 1.0
                pane(m, w, s, sill, wide, high, lit)
                if m.detail and 0<f<5:
                    w.box(s, sill+high+.08, .4, .22, .5, STONE, .1)
            if m.detail and f and f<5:
                w.box(s, sill-.3, 2.7 if paired else 2.05, .26, .18, TRIM, .1)
        if not (last and i==bays-1):
            awning(m, w, s, 8.15, 2.9 if paired else 2.05)


def cornice(m, w, top, project, trim, brackets, start=0, stop=None):
    stop = w.length if stop is None else stop
    mid, wide = (start+stop)/2, stop-start
    w.box(mid, top-.42, wide, project, .42, trim, project/2)
    w.box(mid, top-.72, wide, project*.68, .3, trim, project*.34)
    if m.detail:
        n = max(2,round(wide/brackets))
        for i in range(n):
            s = start+wide*(i+.5)/n
            w.box(s, top-1.32, .24, project*.6, .6, trim, project*.3)
            w.box(s, top-1.72, .2, project*.3, .4, trim, project*.15)


def corner_building(m):
    geary = m.wall((PARTY,N), (W,N))
    powell = m.wall((W,N), (W,S))
    # A broad pier turns the corner. Powell has six bays, the last with a fire escape.
    corner_front(m, geary, .35, geary.length-1.25, 3, False, {(1,1), (0,3), (2,4)})
    corner_front(m, powell, 1.35, powell.length-.2, 6, True,
                 {(1,0), (0,2), (3,1), (4,3), (2,4), (5,2), (1,5)}, True)
    step = (powell.length-1.55)/6
    for i in range(7):
        s = .475 if i==0 else min(1.35+i*step, powell.length-.45)
        powell.box(s, 6.3, .95, .3, 16.55, PIER, .12)
        if i<6:
            # Uplights graze the foot of each pier.
            powell.panel(s, 6.6, .8, 3.1, washed("e0dacb"), .3)
    for s in (.2, geary.length-.475):
        geary.box(s, 6.3, .95 if s>1 else .4, .3, 16.55, PIER, .12)
    geary.panel(geary.length-.475, 6.6, .8, 3.1, washed("e0dacb"), .3)
    for w in (geary, powell):
        n = w.length
        w.box(n/2, 4.7, n, .5, 1.45, STONE, .2)
        w.box(n/2, 6.15, n, .72, .2, TRIM, .3)
        w.box(n/2, 22.85, n, .42, .3, STONE, .2)
        cornice(m, w, TOP, .95, STONE, 1.2)
        if m.detail:
            w.box(n/2, 4.62, n, .3, .1, washed("ffe2ad"), .3)
    # Close the projecting corner of the crown and fascia.
    for z, h, d, tint in ((TOP-.42,.42,.95,STONE), (TOP-.72,.3,.646,STONE),
                          (6.15,.2,.66,TRIM), (4.7,1.45,.45,STONE)):
        m.box(W-d/2, N+d/2, z, d, d, h, tint)
    m.box(W-.135, N+.135, 6.3, .27, .27, 16.55, PIER, bottom=False)
    shopfront(m, geary, .5, geary.length-.1, 3, .45, .62, {1})
    shopfront(m, powell, .1, powell.length-.35, 8, .62, -.62, {1,2,5})
    escape(m, powell, 1.35+5.5*step, 3.1)


def east_building(m):
    w = m.wall((E,N), (PARTY,N))
    n = w.length
    step = (n-.9)/4
    rooms = {(1,2), (3,1), (2,4), (0,3), (2,0)}
    for i in range(4):
        s = .35+(i+.5)*step
        for f, sill in enumerate(SILLS):
            high = 2.05 if f<5 else 1.75
            if m.detail:
                w.panel(s, sill-.28, 2.12, high+.72, STONE, .045)
                w.box(s, sill-.34, 2.2, .24, .17, TRIM, .12)
                if f<5:
                    w.box(s, sill+high+.3, 2.2, .26, .16, TRIM, .12)
            pane(m, w, s, sill, 1.42, high, (i,f) in rooms, .07)
        for d in (-1.42, 1.42):                 # dark ornamental panels
            w.panel(s+d, 23.75, .62, 1.75, PANEL, .06)
    for s in (.22, n-.22):
        w.box(s, 6.3, .44, .22, 19.2, STONE, .1)
    w.box(n/2, 4.95, n, .5, 1.05, STONE, .2)
    w.box(n/2, 6.0, n, .62, .18, TRIM, .28)
    w.box(n/2, 22.95, n, .4, .3, STONE, .2)
    cornice(m, w, TOP_EAST, .9, TRIM, .72)
    # Two wide shops and a narrow lobby beside the corner building.
    for a, b, lit in ((.6,6.1,{0}), (6.7,13.1,{1}), (13.75,15.9,{0})):
        shopfront(m, w, a, b, 2 if b-a>4 else 1, .2, .42, lit)
    escape(m, w, .35+step/2, 3)


def roof(m):
    x0, x1, y0, y1 = WELL
    hole = [(x0,y0), (x0,y1), (x1,y1), (x1,y0)]
    m.cap([(W,S), (E,S), (E,N), (W,N)], ROOF, ROOFING, [hole])
    m.sides(hole, WELL_FLOOR, hole, ROOF, SIDE)
    m.cap(hole[::-1], WELL_FLOOR, "77736c")
    if m.detail:
        for a, b in (((x0,y1),(x0,y0)), ((x1,y0),(x1,y1))):   # court windows
            w = m.wall(b, a)
            for f, z in enumerate(SILLS):
                w.row(4, z, 1.7, 1.0, lambda i: LIT if (i*3+f*5)%11==1 else DARK, .8, .04)
    # Parapets. The street ones are the backs of the cornices.
    t = .4
    m.box(W+t/2, (S+N)/2, ROOF, t, N-S, TOP-ROOF, COPING, bottom=False)
    m.box((W+PARTY)/2+t/2, N-t/2, ROOF, PARTY-W-t, t, TOP-ROOF, COPING, bottom=False)
    m.box((E+PARTY)/2, N-t/2, ROOF, E-PARTY, t, TOP_EAST-ROOF, COPING, bottom=False)
    m.box((W+E)/2+t/2, S+t/2, ROOF, E-W-t, t, 1.1, COPING, bottom=False)
    m.box(E-t/2, 0, ROOF, t, N-S-2*t, 1.2, COPING, bottom=False)
    # Party wall, stair and lift house, and the curb around the light well.
    m.box(PARTY, -6.1, ROOF, .4, 13.4, 1.4, COPING, bottom=False)
    house = [(-4.1,.6), (.4,.6), (.4,7.2), (-4.1,7.2)]
    m.sides(house, ROOF, house, 28.55, SIDE)
    peak = [(*p,z) for p, z in zip(house, (28.7,28.55,28.55,28.7))]
    m.quad(*peak, COPING)
    for x, y, w, d in ((x0-.15,(y0+y1)/2,.3,y1-y0+.6), (x1+.15,(y0+y1)/2,.3,y1-y0+.6),
                       ((x0+x1)/2,y0-.15,x1-x0,.3), ((x0+x1)/2,y1+.15,x1-x0,.3)):
        m.box(x, y, ROOF, w, d, 1.25, COPING, bottom=False)
    m.box(3.75, 1.2, ROOF, 1.1, 1, 2.8, SIDE, bottom=False)
    units = [(8,-9.75,2,3.3,2.2), (9.65,-4,1.6,2.9,1.4), (-10,-10.3,1.5,1,1.4),
             (-8,-10.3,1.5,1,1.3), (-9.9,-8.3,1.6,1,1.4), (-9.75,-1.3,1.4,1,1.2),
             (-7.75,-1.15,1.4,1.1,1.1), (-5.8,.5,1.6,1.1,.9), (-7.9,3,1.6,1,1.2),
             (-5.9,3.1,1.6,1.1,1.1)]
    for x, y, w, d, h in units:
        m.box(x, y, ROOF, w, d, h, UNIT, bottom=False)
        if m.detail:
            m.box(x, y, ROOF+h+.02, w*.6, d*.6, .06, "6f7473", bottom=False)


def billboard(m):
    """Rooftop sign on a raking steel frame. Left blank on purpose."""
    a, b, y, low, top = -11.9, 10, 11.05, 28.1, 34.1
    mid, wide = (a+b)/2, b-a
    m.box(mid, y, low, wide, .3, top-low, metal("5d6262"))
    face = m.wall((b,y+.15), (a,y+.15))
    face.panel(wide/2, low+.25, wide-.5, top-low-.5, "e9e6dc", .03)
    face.box(wide/2, low-.18, wide, .8, .1, STEEL, .4)
    n = 10 if m.detail else 5
    for i in range(n):
        x = a+.5+(wide-1)*i/(n-1)
        m.beam((x,y-.2,ROOF), (x,y-.2,top-.2), .09, STEEL, 4)
        m.beam((x,7.3,ROOF), (x,y-.25,top-.5), .08, STEEL, 4)
        if m.detail:
            m.beam((x,8.6,ROOF+2.6), (x,y-.25,ROOF+2.6), .055, STEEL, 4)
            m.beam((x,9.8,ROOF+4.9), (x,y-.25,ROOF+4.9), .055, STEEL, 4)
            m.beam((x,8.6,ROOF+2.6), (x,y-.25,ROOF+.4), .05, STEEL, 4)
    if m.detail:
        for yy, z in ((8.6,ROOF+2.6), (9.8,ROOF+4.9)):
            m.beam((a+.5,yy,z), (b-.5,yy,z), .06, STEEL, 4)


def build(m):
    base = -3
    for a, b, tint in (((W,N),(W,S),TAUPE), ((W,S),(E,S),SIDE), ((E,S),(E,N),SIDE)):
        m.quad((*a,base), (*b,base), (*b,ROOF), (*a,ROOF), tint)
    m.quad((E,N,base), (PARTY,N,base), (PARTY,N,ROOF), (E,N,ROOF), PALE)
    m.quad((PARTY,N,base), (W,N,base), (W,N,ROOF), (PARTY,N,ROOF), TAUPE)
    corner_building(m)
    east_building(m)
    roof(m)
    billboard(m)
