"""Random House and the three offset glass slabs of the Park Imperial."""
from art import glass, metal, window, rectangle

PLACE = dict(name="Random House Tower", at=[-73.98255, 40.76526], angle=-29.2,
             group="tower", detail=86, view=[2, 1, 108, 17.08, 57, -37],
             anchor=[4, -6, 207.2], replace=[[3.5, 1.5, 10, 10]])

STONE = "d0c8bc"
TRIM = metal("a9b3bb")
ROOF = "777e84"
DARK = glass("344755")


def occupancy(i, j, seed):
    value = (i*73856093 ^ j*19349663 ^ seed*83492791)
    return ((value ^ (value >> 11)) * 2654435761 >> 16) % 100


def build(m):
    # A continuous granite lattice around the two office wings.
    def grid(w, base, top, floors, seed, bays=None):
        n = bays or max(1, round(w.length / 3.15))
        step, rise = w.length/n, (top-base)/floors
        for j in range(floors):
            z = base + rise*(j+.18)
            for i in range(n):
                k = occupancy(i,j,seed)
                pane = (window("e9c697" if k < 9 else "c8d7db") if k < 17
                        else glass("526473" if k < 50 else "465564"))
                w.panel((i+.5)*step, z, step*.73, rise*.66, pane, .08)
        if m.detail:
            for j in range(1, floors):
                w.panel(w.length/2, base+j*rise, w.length, .09, "ada9a5", .06)

    site = [(-19,-27),(34.5,-27),(16.9,33.6),(-19,33.6)]
    m.prism(site, 0, 25.3, STONE, ROOF)
    for i,w in enumerate(m.walls(site)):
        n = round(w.length/3)
        w.row(n, .25, 6.2, w.length/n-.55, DARK, out=.08)
        grid(w, 7, 24.8, 4, i, n)
        w.panel(w.length/2, 24.6, w.length, .45, TRIM, .13)
        if i in (1,2):
            width = 17 if i == 1 else 8
            height = 29.5 if i == 1 else 7
            s = w.length*(.51 if i == 1 else .66)
            w.box(s, 0, width, 1.2, height, glass("536c7a"), .45)
            for k in range(5):
                w.panel(s+(k-2)*width/5, .15, width/5-.23, 4.7,
                        window("ddbd8a") if k in (1,3) else DARK, 1.14)
            w.box(s, 5, width+.5, 3, .42, TRIM, 1.7)
            if m.detail:
                for k in range(6):
                    w.box(s+(k/5-.5)*width, 0, .14, .24, height, TRIM, 1.1)

    m.prism([(23.2,-10.6),(29.6,-10.6),(21.7,16.7),(13.2,16.7),
             (13.2,7.8),(19.2,7.8),(19.2,-1.4),(23.2,-1.4)],
            25.3,29.5,glass("4a6172"),ROOF)

    # The east glass slot steps back between the north and south shoulders.
    office = [(-10.4,-24.3),(23,-24.3),(23,-1.6),(19,-1.6),
              (19,7.6),(13,7.6),(13,16.8),(14.3,16.8),(14.3,30.4),(-17,30.4),
              (-17,-10.8),(-10.4,-10.8)]
    m.prism(office, 25.3, 114, STONE, ROOF)
    for i,w in enumerate(m.walls(office)):
        if i in (3,4,5):
            w.panel(w.length/2,25.3,w.length,88.7,glass("354f62"),.09)
            if m.detail:
                w.row(round(w.length/1.55),25.3,88.7,.12,TRIM,out=.2)
        elif w.length > 2:
            grid(w,25.3,108,20,i+5)
            w.panel(w.length/2,108.5,w.length-.35,3.1,DARK,.1)
            w.panel(w.length/2,111.6,w.length,2.4,TRIM,.1)
            if m.detail:
                w.row(round(w.length/.62),108.5,3.1,.1,TRIM,out=.2)

    for y,top in [(-20.925,96.6),(-14.175,105.6)]:
        block = rectangle(-13.7,y,6.6,6.75)
        m.prism(block,25.3,top,STONE,ROOF)
        for index in (0,3):
            grid(m.walls(block)[index],25.3,top-2,round((top-27)/4.15),index+23)
    # Draw only exposed side returns where adjacent residential bars meet.
    def glazing(a, b, low, high, seed):
        w = m.wall(a,b)
        w.panel(w.length/2,low,w.length,high-low,glass("4c697c"),0)
        bays = max(1,round(w.length/3))
        for j in range(23):
            z = 114+j*3.4
            if z < low or z+3.4 > high:
                continue
            if m.detail:
                w.panel(w.length/2,z,w.length,.43,metal("42596b"),.07)
            for i in range(bays):
                k = occupancy(i,j,seed+20)
                if k < 13:
                    w.panel((i+.5)*w.length/bays,z+.68,w.length/bays-.32,2.28,
                            window("ae9379" if k < 9 else "92abbc"),.13)
        if m.detail:
            w.row(bays*2,low,high-low,.085,metal("8596a1"),out=.18)
        w.panel(.1,low,.2,high-low,TRIM,.21)
        if high > 195:
            w.panel(w.length/2,high-3.7,w.length,2.6,DARK,.24)
            w.panel(w.length/2,high-1.1,w.length,1.1,TRIM,.25)
            if m.detail:
                w.row(bays*3,high-3.7,2.6,.09,metal("78858d"),out=.32)

    bars = [(-10.4,18.6,-10.8,-1.6,207.2),
            (-14,14.3,-1.6,7.6,201.8),
            (-17.5,10,7.6,16.8,197.3)]
    for i,(x,r,y,t,h) in enumerate(bars):
        edge = [21.4,17,13][i]
        shoulder = [191.8,192.2,192.7][i]
        seed = 11*i
        glazing((x,t),(x,y),114,h,seed)
        glazing((edge,y),(edge,t),114,shoulder,seed+1)
        glazing((r,y),(r,t),shoulder,h,seed+2)
        if i==0:
            glazing((x,y),(edge,y),114,shoulder,seed+3)
            glazing((x,y),(r,y),shoulder,h,seed+4)
        else:
            glazing((x,y),(bars[i-1][0],y),114,h,seed+4)
        if i==2:
            glazing((edge,t),(x,t),114,shoulder,seed+5)
            glazing((r,t),(x,t),shoulder,h,seed+6)
        else:
            nx = [17,13][i]
            next_top = [192.2,192.7][i]
            glazing((edge,t),(nx,t),114,shoulder,seed+5)
            glazing((r,t),(nx,t),shoulder,next_top,seed+8)
            glazing((r,t),(bars[i+1][1],t),next_top,h,seed+6)
            glazing((bars[i+1][1],t),(x,t),bars[i+1][4],h,seed+7)
        m.cap(rectangle((r+edge)/2,(y+t)/2,edge-r,t-y),shoulder,TRIM)
        rim = rectangle((r+x)/2,(y+t)/2,r-x,t-y)
        well = rectangle((r+x)/2,(y+t)/2,r-x-1.5,t-y-1.5)
        m.cap(rim,h,TRIM,holes=[well])
        m.sides(well[::-1],h-2,well[::-1],h,ROOF)
        m.cap(well,h-2,ROOF)
