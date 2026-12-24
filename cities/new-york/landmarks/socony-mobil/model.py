"""Socony–Mobil, with 42nd Street along the positive Y edge."""
from math import cos, pi, sin, tau
from zlib import crc32
from art import glass, metal, window

PLACE = dict(name="Socony–Mobil Building", at=[-73.97552741, 40.7507618],
             angle=-29.1, group="tower", replace=[[0, 0, 124, 57]],
             view=[0, 0, 81, 17.16, 45, -96], detail=100)

STEEL = metal("a7b1b5")
SPANDREL = metal("929da3")
EDGE = metal("d3d9d9")
FOLD = metal("bdc6c8")
SHADE = metal("7f8b92")
PANE = glass("2b3c49")
NAVY = glass("1b2c52")
SHOP = glass("8c9c9c")
ON = window("66757a")
GRANITE = "8f8b86"
DARK = "20272d"
GRAVEL = "a0988c"
FLOOR = 3.62          # 38 office floors between the podium and the club floor
BASE, CLUB, PLANT, TOP = 17.4, 155.0, 159.9, 171.4


def occupied(*key):
    return crc32(repr(key).encode()) % 100 < 16


def build(m):
    def block(l, r, b, t, z, top, paint=STEEL, roof=GRAVEL):
        m.box((l+r)/2, (b+t)/2, z, r-l, t-b, top-z, paint, top=roof, bottom=False)
        return m.walls([(l,b), (r,b), (r,t), (l,t)])

    def strip(w, a, b, z, top, paint, out):
        w.panel((a+b)/2, z, b-a, top-z, paint, out)

    def coping(l, r, b, t, z, h=.7, d=.55):
        for x, y, wide, deep in ((0,b+d/2,1,0), (0,t-d/2,1,0), (l+d/2,0,0,1), (r-d/2,0,0,1)):
            m.box((l+r)/2 if wide else x, (b+t)/2 if deep else y, z,
                  r-l if wide else d, t-b-2*d if deep else d, h, STEEL, top="aeb1ad", bottom=False)

    def grid(w, bottom, rows, n, seed, step=FLOOR):
        """Wide embossed piers and spandrels leave the pivot windows as gaps."""
        pitch, top, half = w.length/n, bottom+rows*step, .245
        strip(w, 0, w.length, bottom, top, PANE, .04)
        sill, head = .24*step, .79*step
        for j in range(rows+1):
            strip(w, 0, w.length, bottom+(j-1)*step+head if j else bottom,
                  bottom+j*step+sill if j < rows else top, SPANDREL, .1)
        for i in range(n+1):
            strip(w, (i-1+.5+half)*pitch if i else -.16,
                  (i+.5-half)*pitch if i < n else w.length+.16, bottom, top, STEEL, .16)
        for j in range(rows):
            z = bottom+j*step
            for i in range(n):
                s = (i+.5)*pitch
                if occupied(seed, i, j):
                    strip(w, s-half*pitch, s+half*pitch, z+sill, z+head, ON, .08)
                if not m.detail:
                    continue
                # A bow tie on the spandrel, an hourglass on each pier.
                e, mid = half*pitch*.84, z
                if j:
                    m.tri(w.pt(s-e,mid+.66,.13), w.pt(s-e,mid-.58,.13), w.pt(s,mid+.04,.28), SHADE)
                    m.tri(w.pt(s+e,mid-.58,.13), w.pt(s+e,mid+.66,.13), w.pt(s,mid+.04,.28), EDGE)
                if i:
                    p, e, c = i*pitch, pitch*.18, z+step/2
                    m.tri(w.pt(p-e,z+.12,.18), w.pt(p+e,z+.12,.18), w.pt(p,c,.34), EDGE)
                    m.tri(w.pt(p+e,z+step-.12,.18), w.pt(p-e,z+step-.12,.18), w.pt(p,c,.34), FOLD)

    # Opaque blue glass, set in a stainless grid with every other bay a window.
    podium = block(-63.8,63.8,-30,30,-3,BASE,NAVY)
    coping(-63.8,63.8,-30,30,BASE,.4)
    levels = ((6.35,8.3), (9.9,11.95), (13.45,15.5))
    for k, w in enumerate(podium):
        n, mid = 22 if k % 2 else 45, w.length/2
        pitch = w.length/n
        strip(w, 0, w.length, -3, .75, GRANITE, .12)
        for z in (5.35, *(z for pair in levels for z in pair)):
            strip(w, 0, w.length, z-.09, z+.09, STEEL, .14)
        strip(w, -.2, w.length+.2, BASE-.35, BASE+.4, EDGE, .2)
        for i in range(n):
            s = (i+.5)*pitch
            for j, (z, top) in enumerate(levels):
                # The second floor is mostly blank west of the arch and on Lexington.
                if j == 0 and (k == 3 or k == 2 and s > mid-22 or k == 0 and abs(s-mid) > 24):
                    continue
                strip(w, s-.7, s+.7, z, top, ON if occupied('base',k,i,j) else SHOP, .1)
            if m.detail:
                for x in (s-.76, s+.76):
                    strip(w, x-.06, x+.06, .75, BASE-.35, STEEL, .17)
        for x in (.14, w.length-.14):
            strip(w, x-.3, x+.3, .75, BASE, STEEL, .19)

        # By eye, the arches span a third of 42nd Street and two fifths of Lexington.
        half = {2: w.length/6, 3: w.length/5}.get(k, 0)
        if k == 0:
            # Loading docks fill the middle of 41st Street.
            strip(w, mid-15, mid+15, 0, 5.2, "26334b", .2)
            for i in range(4):
                strip(w, mid-13.8+i*7, mid-7.2+i*7, 0, 4.5, DARK, .24)
        shops = round(w.length/6.4)
        for i in range(shops):
            s = (i+.5)*w.length/shops
            if abs(s-mid) < (half+3 if half else 18 if k == 0 else 0):
                continue
            strip(w, s-2.25, s+2.25, .1, 4.95, STEEL, .21)
            strip(w, s-2, s+2, .85, 4.65, ON if occupied('shop',k,i) or i in (0,shops-1) else SHOP, .25)
        if half:
            foot, rise, out = 5.2, 3.35, 1.7
            def lip(i, d, lift):
                u = 2*i/16-1
                return w.pt(mid+half*u, foot+rise*(1-u*u)+lift, d)
            for i in range(16):
                a, b = lip(i,.27,0), lip(i+1,.27,0)
                m.quad((*a[:2],-1), (*b[:2],-1), b, a, GRANITE)
                m.quad(lip(i,out,0), lip(i+1,out,0), lip(i+1,out,.62), lip(i,out,.62), EDGE)
                m.quad(lip(i,out,.62), lip(i+1,out,.62), lip(i+1,0,.62), lip(i,0,.62), STEEL)
                m.quad(lip(i,0,0), lip(i+1,0,0), lip(i+1,out,0), lip(i,out,0), SHADE)
            # Openings between the granite piers, tallest at the centre.
            bays = ((0,5.2,7.6),(-8.2,5.2,7),(8.2,5.2,7),(-15.2,3.4,4.6),(15.2,3.4,4.6)) \
                if k == 2 else ((0,5,7.4),(-6.1,3.2,6.1),(6.1,3.2,6.1))
            for i, (s, wide, top) in enumerate(bays):
                strip(w, mid+s-wide/2, mid+s+wide/2, -.2, top, DARK, .33)
                strip(w, mid+s-wide*.42, mid+s+wide*.42, .1, 3, ON if i < 3 else SHOP, .38)
                if i == 0:
                    strip(w, mid-wide*.44, mid+wide*.44, 3.35, top-.3, metal("8d6038"), .38)

    # Shared spine, with short returns into the two light courts.
    tower = block(-33,28,-18.7,13,BASE,TOP)
    first = BASE+5*FLOOR
    grid(tower[2],BASE,38,21,9)
    grid(tower[0],first,33,21,10)
    for k in (1,3):
        grid(tower[k],BASE+11*FLOOR,27,11,10+k)
    for k, w in enumerate(tower):
        # Large club windows under three storeys of vertical plant louvers.
        n = 11 if k % 2 else 21
        pitch, at = w.length/n, 0
        strip(w, -.16, w.length+.16, CLUB-.04, PLANT, STEEL, .16)
        for i, bays in enumerate((2,2,3,2,2) if k % 2 else (3,)*7):
            a, b = (at+.255)*pitch, (at+bays-.255)*pitch
            strip(w, a, b, CLUB+1.1, CLUB+3.8, ON if (i+2*k) % 5 == 1 else PANE, .22)
            if m.detail:
                for j in range(1, bays):
                    x = a+(b-a)*j/bays
                    strip(w, x-.07, x+.07, CLUB+1.1, CLUB+3.8, STEEL, .27)
            at += bays
        strip(w, 0, w.length, PLANT, TOP, metal("56626a"), .05)
        for i in range(n+1):
            strip(w, (i-.255)*pitch if i else -.16,
                  (i+.255)*pitch if i < n else w.length+.16, PLANT, TOP, STEEL, .2)
            if m.detail and i < n:
                for x in (-.1,.1):
                    strip(w, (i+.5+x)*pitch-.09, (i+.5+x)*pitch+.09, PLANT, TOP, SPANDREL, .14)
        strip(w, -.24, w.length+.24, TOP-.45, TOP+.7, STEEL, .24)
    coping(-33,28,-18.7,13,TOP)

    rear = block(-38,33,-24,-18.7,BASE,35.3)
    grid(rear[0],BASE,5,24,16,(35.3-BASE)/5)
    m.box(-2.5,-23.8,35.3,71,.4,.5,STEEL,top="aeb1ad",bottom=False)
    for part, wide, deep in ((1/7,7,3), (3/5,4.5,1.2), (6/7,7,3)):
        m.box(-38+71*part,-21.4,35.3,wide,deep,.7,SPANDREL,top="59636a",bottom=False)
    for k,(l,r,inner,outer,top) in enumerate(((-58,-38,-33,-52,53.6),(33,53,28,47,53.5))):
        wing = block(l,r,-25,24,BASE,top)
        side, step = 1 if k else 3, (top-BASE)/10
        for i in (0,2,side):
            grid(wing[i],BASE,10,16 if i == side else 6,20+4*k+i,step)
        x = l if k else r
        for a, b, z, rows in ((13,24,BASE,10), (-24,-18.7,35.3,5)):
            a, b = (b,a) if k else (a,b)
            grid(m.wall((x,a),(x,b)),z,rows,round(abs(b-a)/3.1),30+k+rows,(top-z)/rows)
        coping(l,r,-25,24,top,.55)
        a, b = sorted((x,inner))
        bridge = block(a,b,-18.7,13,BASE,top)
        grid(bridge[2],BASE,10,2,32+k,step)
        grid(bridge[0],35.3,5,2,34+k,(top-35.3)/5)
        a, b = sorted((inner,outer))
        high = 56.8 if k else 57
        upper = block(a,b,-18.7,13,top,high)
        for i in (0,2,side):
            grid(upper[i],top,1,11 if i == side else 6,40+4*k+i,high-top)
        coping(a,b,-18.7,13,high,.55)

    # Roof: main bulkhead to the west, low plant room between two rows of fans.
    HOUSE = "b9b5aa"
    block(-16,2,-11.5,7,TOP,174.5,HOUSE,"c4c0b5")
    block(2,6,-6,1,TOP,174.5,HOUSE,"c4c0b5")
    # Minor units sit at simple fractions of the open deck west of the bulkhead.
    axis, open_deck = (13-18.7)/2, 33-16
    third, late = -33+open_deck/3, -33+open_deck*3/4
    for x, y, wide, deep, h in ((third,axis,7,3,1.5), (third,axis+9,5,1.4,.7),
                                (third,axis-9,5,1.4,.7), (late,axis,2,2,.8)):
        m.box(x,y,TOP,wide,deep,h,HOUSE,top="d2d2cb" if h > 1 else "4a545b",bottom=False)
    # Equal cells fill the deck between the bulkhead and the east parapet.
    west, cell, deep = 3, 7.5, 8.5
    middle = west+1.5*cell
    block(middle-6,middle+6,axis-3.3,axis+3.3,TOP,TOP+1.7,HOUSE,"aaa79e")
    fans = [west+(i+.5)*cell for i in range(3)]
    rows = (-18.7+1.5+deep/2, 13-1.5-deep/2)
    for y in rows:
        m.box(middle,y,TOP,3*cell,deep,.5,SPANDREL,top="a6adae",bottom=False)
        for x in fans:
            n = 16 if m.detail else 8
            m.column(x,y,TOP+.5,2.65,1.15,STEEL,n,upper=2.4,cap=EDGE)
            m.cap([(x+2.12*cos(tau*i/n),y+2.12*sin(tau*i/n)) for i in range(n)],TOP+1.7,DARK)
            if m.detail:
                for i in range(6):
                    a = tau*i/6+.2
                    m.tri((x,y,TOP+1.76), (x+2*cos(a),y+2*sin(a),TOP+1.76),
                          (x+2*cos(a+.38),y+2*sin(a+.38),TOP+1.76), "aab2b4")
                m.column(x,y,TOP+1.7,.4,.14,STEEL,8)
    if m.detail:
        m.box(-4.5,-2,174.5,1.6,2.8,.3,SPANDREL,top="4a545b",bottom=False)
        for x in (west+cell,west+2*cell):
            for y in rows:
                m.box(x,y,TOP+.5,.18,deep,.25,EDGE,bottom=False)
