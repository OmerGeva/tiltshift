"""The Boerum, a brick basket weave stepping up to a white crown on Smith Street.

Local metres. +X runs along Schermerhorn Street, +Y faces it, Smith Street is west.
"""
from zlib import crc32
from art import brick, glass, leaf, metal, pavers, turf, warm, washed, window

# The survey block is keyed to the middle of its bounds, in the court of the L.
PLACE = dict(name="The Boerum", at=[-73.9881086,40.6894471], angle=-27.4,
             group="tower", detail=80, view=[2,-4,30,17.85,57,62],
             anchor=[-8,-4,74], replace=[[0,0,8,8]])

BRICK = brick("a4553d")
STONE = "a99a8a"
WHITE = "e3e6e8"
PANEL = metal("cfd6da")
DARK = "33383c"
SLATE = "62676b"
PANE = glass("4d6475")
LIT = (window("a08f76"), warm("94816a"), window("8d9290"))
DECK = pavers("c9b596")
GRAVEL = "cbc6bc"
WOOD = "7d6657"

# Two-tier base, five hotel floors, six apartment floors, then the taller top floors.
LEVELS = [7.6+2.94*i for i in range(6)] + [22.3+3.35*i for i in range(1,7)] + \
         [42.4+3.7*i for i in range(1,7)]
ROOF = 64.6


def tall(steps, s):
    """Brick height at distance s along a stepped street front."""
    return next(z for end, z in steps if s <= end)


def occupied(face, row, bay, share=15):
    h = crc32(f"{face}/{row}/{bay}".encode())
    return LIT[h//100 % 3] if h % 100 < share else None


def pane(m, w, s, z, wide, high, lamp, out, bars=2):
    w.panel(s, z, wide, high, lamp or PANE, out)
    if m.detail and bars:
        for i in range(1, bars+1):
            w.panel(s-wide/2+wide*i/(bars+1), z, .09, high, DARK, out+.05)


def slab(m, w, s, z, wide, high, out):
    """A cast stone surround standing off the wall. Its back is never seen."""
    if not m.detail:
        w.panel(s, z, wide, high, STONE, out)
        return
    l, r, t = s-wide/2, s+wide/2, z+high
    w.panel(s, z, wide, high, STONE, out)
    m.quad(w.pt(l,t,out), w.pt(r,t,out), w.pt(r,t,0), w.pt(l,t,0), STONE)
    m.quad(w.pt(l,z,0), w.pt(r,z,0), w.pt(r,z,out), w.pt(l,z,out), STONE)
    m.quad(w.pt(l,z,0), w.pt(l,z,out), w.pt(l,t,out), w.pt(l,t,0), STONE)
    m.quad(w.pt(r,z,out), w.pt(r,z,0), w.pt(r,t,0), w.pt(r,t,out), STONE)


def weave(m, w, face, bays, index, steps, first=1, last=17):
    """Alternate rows tied sideways with columns tied over three floors.

    index maps a bay to its place in the weave, so that the pattern turns corners.
    """
    pitch = w.length/bays
    wide = pitch*.69
    def stands(b, r):
        c = (b+.5)*pitch
        return (0 <= b < bays and first <= r <= last and
                min(tall(steps,c-wide/2), tall(steps,c+wide/2)) > LEVELS[r]-.1)
    def upright(b, r):
        i = index(b)
        return i % 2 == 0 and (r-(2 if i//2 % 2 == 0 else 0)) % 4 != 2
    def sideways(b, r):
        i = index(b)
        return i % 2 == 0 and not upright(b,r)
    for b in range(bays):
        c = (b+.5)*pitch
        for r in range(first, last+1):
            if not stands(b,r):
                continue
            z, top = LEVELS[r-1]+.72, LEVELS[r]-.42
            # One surround for each tied run, drawn from its first window.
            if upright(b,r):
                if not (stands(b,r-1) and upright(b,r-1)):
                    q = r
                    while stands(b,q+1) and upright(b,q+1):
                        q += 1
                    slab(m,w,c,z-.2,wide+.4,LEVELS[q]-.22-z+.2,.13)
                    for k in range(r,q):
                        w.panel(c,LEVELS[k]-.42,wide,1.14,PANEL,.18)
                        if m.detail:
                            w.panel(c,LEVELS[k]+.11,wide,.07,STONE,.22)
            else:
                tied = lambda x: stands(x,r) and (sideways(x,r) or sideways(x+1,r))
                if not (stands(b-1,r) and tied(b-1) and (sideways(b,r) or sideways(b-1,r))):
                    q = b
                    while stands(q+1,r) and (sideways(q,r) or sideways(q+1,r)):
                        q += 1
                    slab(m,w,(c+(q+.5)*pitch)/2,z-.2,(q-b)*pitch+wide+.4,top-z+.4,.13)
                    for k in range(b,q):
                        w.panel((k+1)*pitch,z,pitch-wide-.1,top-z,PANEL,.18)
                        if m.detail:
                            w.panel((k+1)*pitch,z,.07,top-z,STONE,.22)
            pane(m,w,c,z,wide,top-z,occupied(face,r,b),.18)


def crown(m, w, face, bays, steps=((999,0),), low=13):
    """White grid of large windows, only where brick does not stand in front."""
    pitch = w.length/bays
    for b in range(bays):
        c = (b+.5)*pitch
        for r in range(low,18):
            if max(tall(steps,c-1.2), tall(steps,c+1.2)) > LEVELS[r-1]+1:
                continue
            pane(m,w,c,LEVELS[r-1]+.62,pitch-.95,2.55,occupied(face,r,b),.05)
    if m.detail:
        for b in range(bays+1):
            s = min(max(b*pitch,.2),w.length-.2)
            z = max(LEVELS[low-1], tall(steps,s))
            if z < ROOF:
                w.panel(s,z,.34,ROOF-z,"f1f3f3",.16)
        w.box(w.length/2,ROOF-.35,w.length,.24,.35,"f1f3f3",.1)


def shops(m, w, face, bays, skip=(), base=0):
    """Double-height frames: tall shop glass, white spandrel, mezzanine window."""
    pitch = w.length/bays
    w.box(w.length/2,-2.5,w.length,.24,base+3.3,SLATE,.1)
    for b in range(bays):
        if b in skip:
            continue
        c = (b+.5)*pitch
        slab(m,w,c,base+.8,pitch*.69+.4,6.15-base,.15)
        lamp = occupied(face,0,b,35)
        pane(m,w,c,base+1,pitch*.69,3.3-base*.4,lamp,.2,1)
        w.panel(c,4.45,pitch*.69,.95,PANEL,.2)
        pane(m,w,c,5.5,pitch*.69,1.25,None,.2)


def inner(m, w, face, bays, first, last, hidden=lambda s, r: False):
    """Plain punched windows toward the court."""
    pitch = w.length/bays
    for b in range(bays):
        c = (b+.5)*pitch
        for r in range(first,last+1):
            if hidden(c,r):
                continue
            z = LEVELS[r-1]+.8
            if m.detail:
                w.panel(c,z-.16,pitch*.6+.32,LEVELS[r]-z-.2,STONE,.06)
            pane(m,w,c,z,pitch*.6,LEVELS[r]-z-.5,occupied(face,r,b),.11,1)


def parapet(m, path, z, high, tint, thick=.3):
    for a, b in zip(path,path[1:]):
        w = m.wall(a,b)
        w.box(w.length/2,z,w.length,thick,high,tint,-thick/2)


def pergola(m, x, y, z, w, d):
    m.box(x,y,z+2.55,w,d,.16,WOOD)
    if m.detail:
        for i in (-1,1):
            for j in (-1,1):
                m.box(x+i*(w/2-.15),y+j*(d/2-.15),z,.18,.18,2.55,WOOD,top=False,bottom=False)
        n = round(w/.7)
        for i in range(n):
            m.box(x-w/2+(i+.5)*w/n,y,z+2.71,.16,d,.14,"96806f",bottom=False)


def body(m):
    # Brick volumes, low to high. The two inner fronts line up through the crown.
    m.prism([(-23.1,-33.65),(-1.5,-33.55),(-1.8,3.2),(39.5,3.7),(39.6,21.85),(-22.85,21.6)],
            -2.5,42.4,BRICK,cap=False)
    m.cap([(8.9,3.33),(39.5,3.7),(39.6,21.85),(8.9,21.73)],42.4,DECK)
    m.prism([(-23.1,-33.65),(-1.5,-33.55),(-1.8,3.2),(8.9,3.33),(8.9,21.73),(-22.85,21.6)],
            42.4,46.1,BRICK,cap=DECK)
    m.prism([(-1.5,-33.55),(6.8,-33.5),(6.7,-23.45),(-1.62,-23.5)],-2.5,19.8,BRICK,cap=DECK)
    m.prism([(-20.4,-29.7),(-1.55,-29.7),(-1.8,3.2),(8.9,3.33),(8.9,18.2),(-20.4,18.2)],
            46.1,ROOF,WHITE,cap=GRAVEL)
    def step(x0,y0,x1,y1,top):
        m.box((x0+x1)/2,(y0+y1)/2,46.1,x1-x0,y1-y0,top-46.1,BRICK,top=DECK,bottom=False)
    for x0,x1,top in [(-20.5,-14,57.2),(-14,-11.6,53.5),(-11.6,-7.9,49.8)]:
        step(x0,-33.62,x1,-29.7,top)
    for x0,x1,top in [(-20.7,-12.3,57.2),(-12.3,-9,53.5),(-9,-5,49.8)]:
        step(x0,18.2,x1,21.6,top)
    for y0,y1,top in [(-29.7,-22.2,57.2),(-22.2,-19.5,53.5),(-19.5,-15.6,49.8),
                      (4,8,49.8),(8,11,53.5),(11,18.2,57.2)]:
        step(-22.98,y0,-20.4,y1,top)


def fronts(m):
    south = m.wall((-23.1,-33.65),(-1.5,-33.55))
    west = m.wall((-22.85,21.6),(-23.1,-33.65))
    north = m.wall((39.6,21.85),(-22.85,21.6))
    s_steps = [(2.6,46.1),(9.1,57.2),(11.5,53.5),(15.2,49.8),(99,46.1)]
    w_steps = [(3.4,46.1),(10.6,57.2),(13.6,53.5),(17.6,49.8),(37.2,46.1),(41.1,49.8),
               (43.8,53.5),(51.3,57.2),(99,46.1)]
    n_steps = [(30.7,42.4),(44.6,46.1),(48.6,49.8),(51.9,53.5),(60.3,57.2),(99,46.1)]
    weave(m,south,"s",6,lambda b:b,s_steps)
    weave(m,west,"w",14,lambda b:13-b,w_steps)
    weave(m,north,"n",16,lambda b:18-b,n_steps)
    low = m.wall((-1.5,-33.55),(6.8,-33.5))
    weave(m,low,"l",2,lambda b:b+1,[(99,19.8)],last=4)
    shops(m,south,"sb",6,base=-.8)
    shops(m,west,"wb",14)
    shops(m,north,"nb",16,skip=(8,9,10),base=.6)
    w_shift = lambda steps,d: [(e-d,z) for e,z in steps]
    crown(m,m.wall((-20.4,-29.7),(-1.55,-29.7)),"cs",5,w_shift(s_steps,2.7))
    crown(m,m.wall((-20.4,18.2),(-20.4,-29.7)),"cw",12,w_shift(w_steps,3.4))
    crown(m,m.wall((8.9,18.2),(-20.4,18.2)),"cn",7,w_shift(n_steps,30.7))
    crown(m,m.wall((8.9,3.33),(8.9,18.2)),"ce",4,low=13)
    crown(m,m.wall((-1.8,3.2),(8.9,3.33)),"ci",3)
    crown(m,m.wall((-1.55,-29.7),(-1.8,3.2)),"cc",8)
    inner(m,m.wall((-1.8,3.2),(39.5,3.7)),"in",10,2,11)
    inner(m,m.wall((-1.5,-33.55),(-1.8,3.2)),"ie",9,2,12,
          lambda s,r: s < 11 and r < 6)
    inner(m,m.wall((6.7,-23.45),(-1.62,-23.5)),"il",2,2,4)
    # Coping at each brick shoulder.
    for w,steps in ((south,s_steps),(west,w_steps),(north,n_steps)):
        a = 0
        for end,z in steps:
            b = min(end,w.length)
            w.box((a+b)/2,z,b-a,.42,.5,"8d4a37",-.12)
            a = b
    # Street entrances have blank canopies.
    m.box(2.5,22.95,4.55,9.4,2.3,.85,"2b2d2f")
    m.box(2.5,22.95,4.46,8.9,2,.09,warm("d9d4c4"))
    north.panel(37.1,.6,10.8,6.6,"777b80",.12)
    north.panel(37.1,.6,2.9,4,"b8babb",.2)
    north.panel(37.1,.6,2,3.4,PANE,.26)
    for s in (33.5,40.7):
        north.panel(s,1.6,2.3,2.5,warm("c79f70") if s < 36 else PANE,.2)
    if m.detail:
        for s in (35.35,38.85):
            north.panel(s,2.3,.2,.8,warm("ffe0a8"),.27)
        for x in (-1.2,1.2,3.8,6.2):
            m.beam((x,21.9,6.7),(x,23.7,5.4),.05,PANEL,4)
        m.light(2.5,23,4.3,7,"ffd3a0")
    m.box(1.6,-34.8,3.4,8,2.3,.4,"2b2d2f")
    low.panel(4.1,-.9,7,4.3,"777b80",.14)
    low.panel(2.4,-.8,2.2,3.5,PANE,.2)
    low.panel(5.7,-.8,2.2,3.5,warm("c79f70"),.2)
    if m.detail:
        m.light(1.6,-35,3.2,6,"ffd3a0")


def court(m):
    """Gravel roof of the one-storey base behind the L, inside the block."""
    ring = [(-1.7,-23.5),(6.9,-23.4),(7.2,-6.3),(39.4,-6),(39.5,3.7),(-1.8,3.2)]
    m.prism(ring,-2.5,8,"8f6a5b",cap=GRAVEL)
    parapet(m,[(6.9,-23.4),(7.2,-6.3),(39.4,-6),(39.5,3.7)],8,.9,"8f6a5b")
    if m.detail:
        for i in range(12):
            m.box(9+i*2.6,-5,8,1.7,.7,.95,leaf("6d6d3f"),bottom=False)
        for i in range(5):
            m.box(6.2,-20+i*2.9,8,.7,1.8,.95,leaf("6d6d3f"),bottom=False)


def amenities(m):
    """Resident terrace beside a screened equipment roof on the east shoulder."""
    z = 42.4
    m.box(23.1,12.5,z,.5,18,2.5,PANEL)
    m.box(31.3,12.7,z,15.9,17.8,.12,"b3b5b6",bottom=False)
    m.box(16.2,18.4,z,12.6,5,.12,turf("5f7f48"),bottom=False)
    m.box(16.2,5.6,z,12.6,3.2,.12,turf("5f7f48"),bottom=False)
    for x,y,w,d,h in [(30.3,10,6.6,3.6,3.6),(31.6,5.8,3.6,3.2,3.5),(29.8,16,6.6,2,3.3)]:
        m.box(x,y,z,w,d,h,"a7adaf",top="c3c8c9")
    parapet(m,[(8.9,3.4),(39.45,3.8),(39.45,21.7)],z,.7,"8d4a37")
    if not m.detail:
        return
    m.box(16.4,10.7,z,2.3,2.3,2.3,"8b8177",top="55595b")
    for x in (28.4,30.3,32.2):
        m.column(x,10,z+3.6,.75,.35,DARK,10)
    m.box(36.2,9.6,z,1.7,6,1.8,PANEL)
    for i in range(6):
        m.box(11.5+i*1.8,5.6,z+.12,.75,2,.4,"eeeae0",bottom=False)
    for x,y in [(11.6,19),(14.2,17.6),(18.4,19.4),(20.8,17.8)]:
        m.box(x,y,z+.12,1.7,.9,.6,"eee9df",bottom=False)
    for x in (12,20.5):
        m.box(x,12.8,z,3,1,.75,"776c62",bottom=False)
        m.box(x,8.4,z,2.6,.8,1.1,leaf("66794a"),bottom=False)
    for x in (13,20):
        m.light(x,11,z+1.2,4,"ffc88f",True)


def rooftop(m):
    z = ROOF
    ring = [(-20.25,-29.55),(-1.7,-29.55),(-1.95,3.35),(8.75,3.45),(8.75,18.05),(-20.25,18.05)]
    for w in m.walls(ring):
        w.box(w.length/2,z,w.length,.18,.55,WHITE)
    # Core and plant rooms in lidar order, north to south.
    for x,y,w,d,h,c in [(-9.3,5,5,12.8,7.1,"b9bfc0"), (-4.4,1.6,4.6,10,1.5,"a9b5b1"),
                       (-1,10.2,11,3.2,4.3,"c5c8c6"), (-12.6,13,4.4,3,3.6,"c8c3b8"),
                       (-14.6,-6.4,8.4,9,4.7,"9da6aa"),
                       (-9.2,-18.6,5,13.6,7.4,"c1c5c5"), (-5,-15,3.2,6.4,4.3,"a9b5b1"),
                       (-14.6,-21,4.2,9.4,6.1,"cdc6b2"), (-4.6,-22,3.6,7,1.6,"c1c5c5")]:
        m.box(x,y,z,w,d,h,c,top="d2d3cf" if h > 5 else c,bottom=False)
    for y in (-4.2,-8.6):
        m.column(-14.6,y,z+4.7,1.75,.8,"7f898d",16,cap=DARK)
        if m.detail:
            m.box(-14.6,y,z+5.52,3.3,.16,.06,PANEL)
            m.box(-14.6,y,z+5.52,.16,3.3,.06,PANEL)
    m.box(-17.6,15.4,z,4.8,4.6,.12,turf("52703f"),bottom=False)
    m.box(-17.4,8.2,z,5,8.6,.1,DECK,bottom=False)
    m.box(4.3,15.3,z,8.2,5,.1,DECK,bottom=False)
    m.box(4,6,z,8.6,4.6,.1,DECK,bottom=False)
    for x,y,w,d in [(-16.2,9,3.6,4.6),(-7.4,16.3,4.6,2.6),(5.8,14.8,4.2,4.4),
                    (3.4,5.8,7,3.8),(-17.4,-13.8,4.2,3.4)]:
        pergola(m,x,y,z,w,d)
    if m.detail:
        for x,y in [(-10.3,8),(-8.2,8),(-10.3,2),(-8.2,-15),(-10.2,-21)]:
            m.box(x,y,z+7.1,1.4,1.8,.9,"8e9799")
        for x,y in [(-18.5,16),(-16.6,15),(-18.2,5.4),(7,8.8)]:
            m.box(x,y,z+.1,1.8,.8,.55,"ece7dc",bottom=False)
        for y in (4,-1,-6,-11):
            m.box(-19.6,y,z,.6,2.6,.8,leaf("64764b"),bottom=False)


def terraces(m):
    """Private outdoor rooms on the State Street shoulders."""
    if not m.detail:
        return
    for x in (-7.8,-4.7):
        m.box(x,-31.6,46.1,.16,3.5,1.7,WOOD,bottom=False)
    for x,y,z in [(-6.2,-32.6,46.1),(-3,-32.6,46.1),(-9.8,-32.6,49.8),(-17.2,-32.6,57.2),
                  (1,-32.3,19.8),(4.6,-32.3,19.8),(4.8,-24.6,19.8)]:
        m.box(x,y,z,2,.6,.95,leaf("66794a"),bottom=False)
    for x,y,z in [(-6.2,-30.9,46.1),(-3,-30.9,46.1),(-17,-31,57.2),(2.5,-28,19.8)]:
        m.box(x,y,z,1.6,.9,.6,"e5ddd0",bottom=False)
    parapet(m,[(-1.5,-33.4),(6.65,-33.35),(6.55,-23.6)],19.8,.8,"8d4a37")


def build(m):
    body(m)
    fronts(m)
    court(m)
    amenities(m)
    rooftop(m)
    terraces(m)
