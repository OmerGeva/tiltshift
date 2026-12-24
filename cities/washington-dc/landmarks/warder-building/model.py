"""Warder Building, Nicholas T. Haller's 1892 brick block at 9th and F,
with the narrow iron-fronted row building at 818 F Street beside it.

The west wall is measured from its north end, so bay 0 is at F Street.
"""
from math import cos, sin, pi
from art import brick, glass, metal, standing_seam, warm

PLACE = dict(
    name='Warder Building',
    at=[-77.0237435, 38.8969271],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-1.6, 3.5, 11, 19.3, 55, 157],
)

W, E, ELL = -7.2, 2.95, 6.45          # west front, party wall, rear ell
S, N, STEP = -19.1, 17.95, -.2        # south end, F Street front, ell return
ROW = 8.45                            # east side of 818 F Street
DECK = 21.45
SILLS = (9.8, 12.7, 15.6, 18.5)       # floors three to six
BAY, EDGE = 3.0125, .45               # twelve bays on 9th Street

red = brick("9c4f3d")
rubbed = "8b4738"
shade = "6c382d"
stone = "cdc4ad"
sill = "a39d8c"
iron = "50616a"
coping = metal("46525a")
tile = "a56f58"
deck = "bcb8ac"
dark = glass("3e4e59")
room = warm("5b5a50")
shop = warm("66614f")
grey = "748487"
pale = "8b999b"


def pane(side, bay, floor):
    """A fixed scatter of occupied rooms, the same at both detail levels."""
    return room if (bay*37+floor*59+bay*floor*13+side*17) % 23 < 5 else dark


def oval(w, s, z, a, b, t, out):
    return w.pt(s+a*cos(t), z+b*sin(t), out)


def sash(w, s, z, width, h, paint, round_top=False):
    m = w.model
    if m.detail:
        if round_top:
            w.arch(s, z-.05, width+.18, h+.14, iron, .045, 8)
        else:
            w.panel(s, z-.05, width+.18, h+.12, iron, .045)
    if round_top:
        w.arch(s, z, width, h, paint, .075, 8 if m.detail else 4)
    else:
        w.panel(s, z, width, h, paint, .075)
    if m.detail:
        w.panel(s, z+h*.48, width, .085, iron, .1)


def great_arch(w, s, a, b, spring, foot, paint, lights):
    """A window under four corbelled brick rings, each standing out further."""
    m = w.model
    n = 10 if m.detail else 5
    w.panel(s, foot, 2*a, spring-foot, paint, .05)
    for i in range(n):
        m.tri(w.pt(s, spring, .05), oval(w, s, spring, a, b, pi*i/n, .05),
              oval(w, s, spring, a, b, pi*(i+1)/n, .05), paint)
    rings = 4 if m.detail else 1
    grow = .52/rings
    last = .05
    for k in range(rings):
        p, q = k*grow, (k+1)*grow
        out = .1+.075*k if m.detail else .2
        paint2 = red if k % 2 else rubbed
        for i in range(n):
            t, u = pi*i/n, pi*(i+1)/n
            m.quad(oval(w, s, spring, a+p, b+p, t, out), oval(w, s, spring, a+q, b+q, t, out),
                   oval(w, s, spring, a+q, b+q, u, out), oval(w, s, spring, a+p, b+p, u, out), paint2)
            if m.detail:
                m.quad(oval(w, s, spring, a+p, b+p, t, out), oval(w, s, spring, a+p, b+p, u, out),
                       oval(w, s, spring, a+p, b+p, u, last), oval(w, s, spring, a+p, b+p, t, last), shade)
        last = out
    if m.detail:
        for i in range(n):
            t, u = pi*i/n, pi*(i+1)/n
            a2, b2 = a+.52, b+.52
            m.quad(oval(w, s, spring, a2, b2, u, last), oval(w, s, spring, a2, b2, t, last),
                   oval(w, s, spring, a2, b2, t, 0), oval(w, s, spring, a2, b2, u, 0), rubbed)
        # Iron sash: stout mullions, a frame edge and one meeting rail.
        for j in range(lights+1):
            x = s-a+.05+(2*a-.1)*j/lights
            inner = 0 < j < lights
            top = spring+(b*(1-((x-s)/a)**2)**.5-.05 if inner else 0)
            w.panel(x, foot, .17 if inner else .12, top-foot, iron, .075)
        w.panel(s, foot+1.38, 2*a, .1, iron, .085)
    w.box(s, foot-.24, 2*a+.1, .2, .22, stone, .1)


def pier(w, s, width, spring):
    """Brick pier with the reeded capital that carries the arches."""
    w.box(s, -.6, width, .3, spring+.6, red, .1)
    if not w.model.detail:
        return
    w.box(s, -.6, width+.06, .36, 1.05, stone, .12)
    w.box(s, spring-1.32, width+.1, .42, .22, rubbed, .12)
    w.box(s, spring-.24, width+.1, .42, .26, rubbed, .12)
    w.panel(s, spring-1.1, width, .86, shade, .265)
    n = max(3, round(width/.27))
    for j in range(n):
        w.box(s+width*((j+.5)/n-.5), spring-1.1, width/n*.55, .1, .86, red, .3, top=False)


def shopfront(w, s, width, paint, door=False):
    """Iron-framed glazing between piers, with a transom and stone lintel."""
    w.panel(s, .3, width, 3.95, iron, .04)
    w.panel(s, .95 if not door else .32, width-.3, 2.25 if not door else 2.6, paint, .065)
    w.panel(s, 3.42, width-.3, .62, paint if not door else dark, .065)
    w.box(s, 4.25, width, .18, .42, stone, .07)
    if w.model.detail:
        for j in (-1, 1):
            w.panel(s+j*width*.25, .95, .12, 2.25, iron, .1)
        w.panel(s, 3.42, .1, .62, iron, .1)
        w.box(s, 3.16, width, .2, .16, iron, .1)


def dressing(w, a, b):
    """Horizontal courses, frieze and string over one stretch of wall."""
    c, d = (a+b)/2, b-a
    for j, z in enumerate(SILLS):
        w.box(c, z-.2, d, .24, .18, sill, .06)
        if j < 3:
            w.panel(c, z+1.86, d, .34, stone, .06)
        if w.model.detail:
            w.panel(c, z-.52, d, .3, rubbed, .055)
            w.panel(c, z-.4, d, .07, shade, .075)
    if not w.model.detail:
        w.panel(c, 20.62, d, 1.05, "7d3f32", .05)
        return
    w.box(c, 20.5, d, .16, .13, rubbed, .05)
    n = round(d/.62)
    for r in range(3):
        for i in range(n-(r % 2)):
            x, z = a+d*(i+.5+.5*(r % 2))/n, 20.88+.27*r
            w.model.quad(w.pt(x-.22, z, .06), w.pt(x, z-.21, .06),
                         w.pt(x+.22, z, .06), w.pt(x, z+.21, .06), shade)


def cornice(w, a, b, top, thick):
    """Moulded metal cornice, brick parapet and dark coping."""
    c, d = (a+b)/2, b-a
    w.box(c, 21.72, d, .3, .22, coping, .15)
    w.box(c, 21.94, d, .55, .24, coping, .27)
    w.box(c, DECK-.1, d, thick, top-DECK+.1, red, .03-thick/2)
    w.box(c, top, d+.12, thick+.3, .17, coping, .05-thick/2, top=standing_seam("b9bab4"))


def tile_roof(w, a, b):
    """A pantiled slope with three eyebrow vents between the parapets."""
    m, c, d = w.model, (a+b)/2, b-a
    z, top, back = 21.78, 22.98, -1.2
    m.quad(w.pt(a, z, .24), w.pt(b, z, .24), w.pt(b, top, back), w.pt(a, top, back), tile)
    m.quad(w.pt(b, DECK, back), w.pt(a, DECK, back), w.pt(a, top, back), w.pt(b, top, back), red)
    w.box(c, z-.12, d, .3, .12, coping, .12)
    w.box(c, top-.03, d, .3, .14, coping, back)
    if m.detail:
        for k in (-1, 0, 1):
            w.box(c+k*1.85, 22.2, .58, .5, .26, "a8583d", -.35)
            w.panel(c+k*1.85, 22.24, .4, .16, "35383a", -.09)


def ninth_street(m):
    w = m.wall((W, N), (W, S))
    at = [EDGE+BAY*k for k in range(13)]
    at[0], at[12] = 0, w.length
    for i in range(12):
        s = EDGE+BAY*(i+.5)
        great_arch(w, s, .95, .95, 7.9, 5.35, pane(0, i, 1), 2)
        shopfront(w, s, 1.98, dark if i in (4, 7, 8, 11) else shop, door=i == 5)
        for f, z in enumerate(SILLS):
            vaulted = f == 3 and i in (2, 3, 8, 9)
            for k in (-1, 1):
                sash(w, s+k*.66, z, .84, 1.78, pane(0, i, f+2), vaulted)
    for i in range(13):
        s = EDGE+BAY*i
        if i in (0, 12):
            pier(w, .74 if i == 0 else w.length-.74, 1.44, 7.9)
        else:
            pier(w, s, 1.0, 7.9)
    dressing(w, 0, w.length)
    cornice(w, 0, at[2], 23.0, .8)
    tile_roof(w, at[2], at[4])
    cornice(w, at[4], at[8], 23.62, 1.45)
    tile_roof(w, at[8], at[10])
    cornice(w, at[10], at[12], 23.0, .8)
    if m.detail:
        for i in range(4, 8):
            for k in (-1, 0, 1):
                s = EDGE+BAY*(i+.5)+k*.86
                w.panel(s, 22.82, .5, .36, "343b3f", .06)
                w.panel(s, 22.72, .6, .1, stone, .07)
    # Blank shelf where a tenant's sign would stand.
    w.box(EDGE+BAY*2, 4.68, BAY*4-.3, .5, .16, iron, .45)
    fire_escape(m, w)


def fire_escape(m, w):
    """Iron balconies over the main door. The survey outline shows the reach."""
    s, width, reach = 17.8, 4.2, .92
    levels = (5.6, *[z+.05 for z in SILLS])
    for j, z in enumerate(levels):
        w.box(s, z, width, reach-.05, .09, iron, reach/2+.03)
        if not m.detail:
            continue
        a, b = s-width/2, s+width/2
        for h in (.5, .98):
            m.rail([w.pt(a, z+h, .1), w.pt(a, z+h, reach), w.pt(b, z+h, reach),
                    w.pt(b, z+h, .1)], .028, iron, 3)
        for k in range(15):
            x = a+width*k/14
            m.wire(w.pt(x, z+.05, reach), w.pt(x, z+.98, reach), .014, iron)
        for x in (a+.15, b-.15):
            m.beam(w.pt(x, z-.75, .1), w.pt(x, z, reach-.08), .03, iron, 3)
        if j < 4:
            top = levels[j+1]
            lean = -1 if j % 2 else 1
            for out in (.36, .72):
                m.beam(w.pt(s-lean*1.0, z+.08, out), w.pt(s+lean*1.0, top, out), .035, iron, 3)
            for k in range(1, 9):
                x, y = s+lean*(k/4.5-1), z+(top-z)*k/9
                m.wire(w.pt(x, y, .36), w.pt(x, y, .72), .018, iron)


def f_street(m):
    w = m.wall((E, N), (W, N))
    step = 4.5
    left = (w.length-2*step)/2
    for i in range(2):
        s = left+step*(i+.5)
        great_arch(w, s, 1.52, 1.12, 7.72, 5.35, pane(1, i+3, 1), 3)
        shopfront(w, s, 3.15, shop)
        for f, z in enumerate(SILLS):
            for k in (-1, 0, 1):
                sash(w, s+k*1.32, z, .86, 1.78, pane(1, i+1, f+2))
    pier(w, .62, 1.16, 7.72)
    pier(w, w.length/2, 1.3, 7.72)
    pier(w, w.length-.72, 1.4, 7.72)
    dressing(w, 0, w.length)
    cornice(w, 0, w.length, 23.0, .8)
    w.box(w.length/2, 4.68, w.length-1.4, .5, .16, iron, .45)


def iron_front(m):
    """818 F Street: three bays of slim columns under a bracketed cornice."""
    top = 13.0
    m.prism([(E, STEP), (ELL, STEP), (ELL, 3.79), (ROW, 3.79), (ROW, N), (E, N)],
            -3, top, brick("8d4a3a"), deck)
    w = m.wall((ROW, N), (E, N))
    c, d = w.length/2, w.length
    w.panel(c, -.5, d, top+.5, grey, .05)
    n, step = 3, (d-.9)/3
    for f, (z, h) in enumerate(((.7, 2.9), (5.35, 2.75), (9.0, 2.75))):
        for i in range(n):
            s = .45+step*(i+.5)
            paint = shop if not f and i < 2 else pane(2, i+2, f)
            w.panel(s, z, step-.42, h, paint, .09)
            if m.detail:
                w.panel(s, z+h*.5, step-.42, .08, grey, .12)
        if m.detail:
            for i in range(n+1):
                x, y = w.xy(.45+step*i, .2)
                m.column(x, y, z-.1, .11, h+.05, pale, 7, .085, cap=False)
                w.box(.45+step*i, z+h-.12, .34, .3, .24, pale, .16)
                w.box(.45+step*i, z-.4, .32, .3, .3, pale, .16)
    for z in (4.15, 8.3):
        w.box(c, z, d, .5, .3, pale, .2)
        if m.detail:
            for i in range(n):
                w.panel(.45+step*(i+.5), z+.38, step-.5, .34, "66777b", .08)
    w.box(c, 12.1, d, .3, .8, grey, .14)
    w.box(c, 12.9, d, 1.0, .3, pale, .45)
    # The small pitched tin roof behind the cornice.
    m.quad(w.pt(0, 13.2, .95), w.pt(d, 13.2, .95), w.pt(d, 14.1, -.5), w.pt(0, 14.1, -.5),
           standing_seam("9aa3a2"))
    m.quad(w.pt(d, top, -.5), w.pt(0, top, -.5), w.pt(0, 14.1, -.5), w.pt(d, 14.1, -.5), "8d4a3a")
    for s in (0, d):
        a, b, e = w.pt(s, 13.2, .95), w.pt(s, 14.1, -.5), w.pt(s, 13.0, -.5)
        m.tri(*((a, e, b) if s == 0 else (a, b, e)), grey)
    if m.detail:
        for s in (.16, d-.16):
            w.box(s, 11.5, .3, .42, 1.4, pale, .24)
            w.box(s, 12.2, .32, .8, .7, pale, .42)
        for i in range(1, 9):
            w.box(d*i/9, 12.5, .12, .62, .38, pale, .4)
        for i in range(4):
            m.box(5.0+1.25*(i % 2), 9.2+1.5*(i//2), top+.1, 1.05, 1.2, 1.0, metal("c6c9c5"))
            m.column(5.0+1.25*(i % 2), 9.2+1.5*(i//2), top+1.1, .4, .08, "4c5659", 10)
    m.box(ROW-.15, 10.9, top, .3, 14.0, .5, brick("8d4a3a"))


def roofscape(m):
    """Low plant, hatches and ducts, placed by eye."""
    white = metal("d5d6d0")
    # Party walls and the parapet on the ell.
    for x, y, a, b in ((E-.17, (STEP+N-.8)/2, .34, N-.8-STEP), (ELL-.17, (S+STEP)/2, .34, STEP-S),
                       ((E+ELL)/2, STEP-.17, ELL-E, .34), ((W+ELL)/2, S+.17, ELL-W, .34)):
        m.box(x, y, DECK, a, b, .6, red, top="c7c3b7")
    # Raised flue run crossing the roof between the two halves.
    m.box(-.75, 2.8, DECK+.3, 6.3, .5, .5, white)
    for x, y, a, b, h in ((-1.6, 13.5, .9, 2.1, 1.35), (-3.6, 10.5, 1.1, 1.4, 1.2)):
        m.box(x, y, DECK, a, b, h, metal("b4b8b4"), top="6a7173")
    if not m.detail:
        return
    for y in (8.6, -.5, -3.8, -11.6):
        m.box(-1.3, y, DECK, .95, .95, .42, white)
    for x, y in ((-2.2, 7.3), (-2.7, 5.7), (-2.4, -1.4)):
        m.column(x, y, DECK, .38, .75, metal("9fa5a3"), 9, .46)
    for y in (-4, -5.5, -8.3, -9.8, -11.3):
        m.box(4.3, y, DECK, .95, .95, .85, metal("c3c7c3"))
        m.column(4.3, y, DECK+.85, .36, .07, "4c5659", 9)
    m.box(1.7, -4.2, DECK+.2, .55, 6.6, .5, white)
    m.box(1.7, -7.9, DECK, .85, .85, .95, white)
    m.box(.6, 6.6, DECK+.15, .3, 7.4, .28, white)
    m.box(1.5, 6.3, DECK+.2, 1.9, .5, .4, white)
    m.box(1.2, -13.3, DECK+.15, 6.4, .4, .4, white)
    m.box(.2, -15.9, DECK+.15, 5.2, .5, .45, white)
    # Plain party wall with shallow brick piers above the row building.
    e = m.wall((E, STEP), (E, N))
    for k in range(4):
        e.box(1.4+k*4.8, 13.0, .7, .3, 7.9, red, .1)


def build(m):
    m.prism([(W, S), (ELL, S), (ELL, STEP), (E, STEP), (E, N), (W, N)], -3, DECK, red, deck)
    ninth_street(m)
    f_street(m)
    iron_front(m)
    roofscape(m)
    for y in (12.5, 3.5, -5.5):
        m.light(W-1.4, y, 3.4, 5, "ffc888")
    m.light(-2.1, N+1.4, 3.4, 5, "ffc888")
