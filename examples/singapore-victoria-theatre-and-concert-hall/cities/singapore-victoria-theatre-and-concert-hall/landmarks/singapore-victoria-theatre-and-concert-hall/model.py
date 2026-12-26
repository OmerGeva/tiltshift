"""Victoria Theatre and Concert Hall. Two temple-fronted halls and a clock tower.

+X runs along the Empress Place front, from the theatre to the concert hall.
The front faces -Y. Both halls share one plan, mirrored about the tower.
"""
from math import cos, pi, sin

from art import glass, metal, pavers, shingle, warm, washed

W, FRONT, REAR = 36.8, -19.5, 27      # half width, main front, rear wall
PC, PW, PY = 20.6, 8.2, -26.8         # portico centre, half width, front
BASE, EAVE, TOP = 7.4, 18.4, 20.2     # plinth storey, cornice, balustrade
WHITE, TRIM, GREY = "f0eee7", "faf8f1", "bab7b1"
STONE, JOINT = "a09f9b", "85847f"
TILE, COPPER = shingle("cd6a45"), metal("79ab98")
DARK, LIT = glass("3b4a51"), warm("6c6f6b")
SHUTTER, STEEL, SKY = "dedcd4", metal("9a9a96"), glass("7fa3ab")

PLACE = dict(
    name="Victoria Theatre and Concert Hall", at=[103.851701, 1.288395], angle=55.1,
    group="attraction", view=[0, -4, 19, 18.75, 60, 328],
    anchor=[0, -14.6, 55],
    replace=[[(-W, FRONT), (-PC-PW, FRONT), (-PC-PW, PY), (-PC+PW, PY), (-PC+PW, FRONT),
              (PC-PW, FRONT), (PC-PW, PY), (PC+PW, PY), (PC+PW, FRONT), (W, FRONT),
              (W, REAR), (-W, REAR)]],
    lot=dict(ground=[-38, -28, 38, 28.2], surface="plaza"),
)


def bow(w, s, z, width, rise, depth, paint, out=0., n=10, roof=None):
    """A segmental pediment. Its flat faces look along the wall normal."""
    if not w.model.detail:
        n = 6
    pts = [(s-width/2*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(pts, pts[1:]):
        w.model.tri(w.pt(s, z, out), w.pt(b, k, out), w.pt(a, h, out), paint)
        w.model.tri(w.pt(s, z, out-depth), w.pt(a, h, out-depth), w.pt(b, k, out-depth), paint)
        w.model.quad(w.pt(a, h, out), w.pt(b, k, out), w.pt(b, k, out-depth), w.pt(a, h, out-depth), roof or paint)


def gable(m, x, half, y0, y1, z, ridge, paint, face, hip=0.):
    """A ridge along Y. The -Y end may slope back as a hip."""
    a, b, c, d = (x-half, y0, z), (x+half, y0, z), (x+half, y1, z), (x-half, y1, z)
    p, q = (x, y0+hip, ridge), (x, y1, ridge)
    m.quad(b, c, q, p, paint)
    m.quad(d, a, p, q, paint)
    m.tri(a, b, p, paint if hip else face)
    m.tri(c, d, q, face)


def sash(w, s, z, width, h, paint, crown=True):
    """A tall upper window with quoined frame and little pediment."""
    m = w.model
    if m.detail:
        w.panel(s, z-.35, width+.9, h+.7, TRIM, .05)
    w.panel(s, z, width, h, paint, .1)
    if not m.detail:
        return
    w.box(s, z+h*.62, width, .1, .12, TRIM, .12)
    w.box(s, z, .1, .1, h, TRIM, .12)
    if crown:
        k = z+h+.4
        w.box(s, k, width+1.3, .45, .2, TRIM, .2)
        m.tri(w.pt(s-width/2-.65, k+.2, .42), w.pt(s+width/2+.65, k+.2, .42), w.pt(s, k+1., .42), TRIM)


def disc(w, s, z, r, paint, out, n=12):
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        w.model.tri(w.pt(s, z, out), w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), paint)


def oculus(w, s, z):
    if w.model.detail:
        disc(w, s, z, .95, TRIM, .06)
        disc(w, s, z, .58, DARK, .1, 10)


def arch(w, s, width, h, paint, z=.5):
    n = 8 if w.model.detail else 4
    if w.model.detail:
        w.arch(s, z, width+.9, h+.45, TRIM, .06, n)
        w.box(s, z+h+.1, .55, .3, 1., TRIM, .1)
    w.arch(s, z, width, h, paint, .11, n)


def courses(w, a, b):
    """Shadow joints of the rusticated ground storey."""
    if w.model.detail:
        for i in range(6):
            w.panel((a+b)/2, 1.15+i*.92, b-a, .07, JOINT, .025)


def balustrade(w, a, b, z, h=1., out=-.3):
    w.box((a+b)/2, z+h-.2, b-a, .35, .2, TRIM, out)
    if w.model.detail:
        n = max(2, round((b-a)/.75))
        for i in range(n):
            w.box(a+(b-a)*(i+.5)/n, z, .2, .2, h-.2, TRIM, out, top=False)
    else:
        w.panel((a+b)/2, z, b-a, h-.2, WHITE, out)


def order(w, s, z, top, r=.42):
    """One giant Corinthian column, reduced to base, shaft and capital."""
    m, (x, y) = w.model, w.xy(s)
    if not m.detail:
        w.box(s, z, r*1.8, r*1.8, top-z, TRIM, 0, False)
        return
    m.column(x, y, z, r, top-z-.8, TRIM, 8, r*.86, False)
    m.column(x, y, top-.8, r*.86, .8, WHITE, 8, r*1.5, False)
    w.box(s, z, r*2.4, r*2.4, .3, TRIM)


def portico(m, x, hall):
    y0, z, top = PY, BASE+.35, 16.9
    m.box(x, (y0+FRONT)/2, 0, PW*2, FRONT-y0, BASE, STONE, top=False, bottom=False)
    m.box(x, (y0+FRONT)/2, BASE, PW*2+.5, FRONT-y0+.5, .35, STONE)
    front = m.wall((x-PW, y0), (x+PW, y0))
    sides = [m.wall((x+PW, y0), (x+PW, FRONT)), m.wall((x-PW, FRONT), (x-PW, y0))]
    courses(front, 0, PW*2)
    for i, s in enumerate((3.6, 8.2, 12.8)):
        arch(front, s, 2.3, 4.7, LIT if (i+hall) % 3 == 0 else DARK)
    for w in sides:
        courses(w, 0, w.length)
        arch(w, w.length/2, 2.5, 4.7, DARK)
    # The former balcony is glazed behind the columns.
    pane = glass("52656a") if hall else DARK
    m.box(x, (y0+FRONT)/2+.6, z, PW*2-2.4, FRONT-y0-1.2, top-z, pane, top=False, bottom=False)
    glazing = m.wall((x-PW+1.2, y0+1.2), (x+PW-1.2, y0+1.2))
    for i, s in enumerate((2.3, 7, 11.7)):
        if hall and i != 1 or not hall and i == 2:
            glazing.panel(s, z+(1 if hall else 5), 2.4, 6.4 if hall else 1.4, LIT, .05)
        if m.detail:
            for k in (z+3.1, z+6.2):
                glazing.box(s, k, 4, .1, .12, STEEL, .06)
            glazing.box(s-.9, z, .1, .1, top-z, STEEL, .06)
    line = m.wall((x-PW, y0+.75), (x+PW, y0+.75))
    stops = (.6, 1.75, 6, 10.4, PW*2-1.75, PW*2-.6)
    for s in stops:
        line.box(s, z, 1.1, 1.1, 1.1, TRIM)
        order(line, s, z+1.1, top)
    for a, b in ((2.3, 5.4), (6.6, 9.8), (11, 14.1)):
        balustrade(line, a, b, z, 1.1, 0)
    for w in sides:
        far = w.length-.6 if w is sides[0] else .6
        w.box(far, z, 1.2, 1.1, top-z, TRIM, -.6, False)
        balustrade(w, 1.3, w.length-1.3, z, 1.1, -.6)
    pediment(m, x, y0, FRONT, top, -9)
    if m.detail:
        # Blank shield where the real gable carries arms.
        disc(front, PW, 20, .72, WHITE, .3, 8)


def pediment(m, x, y0, y1, z, back):
    """Entablature, moulded gable and tiled roof running back to the hall."""
    s = 1 if y1 > y0 else -1
    half = PW+.35
    m.box(x, (y0+y1)/2, z, PW*2, abs(y1-y0), 1.3, WHITE, top=False)
    m.box(x, (y0+y1)/2-s*.25, z+1.3, half*2+.6, abs(y1-y0)+.5, .4, TRIM)
    gable(m, x, half, *sorted((y0+s*.25, back)), z+1.7, 22.75, TILE, WHITE)
    w = m.wall((x-half, y0), (x+half, y0)) if s > 0 else m.wall((x+half, y0), (x-half, y0))
    for a, b in ((-.25, half), (half*2+.25, half)):
        m.beam(w.pt(a, z+1.85, -.05), w.pt(b, 22.8, -.05), .33, TRIM, 4)
    if m.detail:
        for i in range(22):
            w.box(.6+i*(half*2-1.2)/21, z+1.05, .32, .3, .25, TRIM, .12)


def hall(m, sign, music):
    x = sign*PC
    portico(m, x, music)
    # The two outer pavilions rise through the full height. Between them, a
    # glazed gallery stands in front of the set-back wall of the auditorium.
    for y0, y1 in ((FRONT, -10), (17, REAR)):
        m.box(sign*(W+7.6)/2, (y0+y1)/2, BASE, W-7.6, y1-y0, EAVE-BASE, GREY, top=False, bottom=False)
        m.box(sign*(W+7.6)/2, (y0+y1)/2, EAVE, W-7.6+.8, y1-y0+.8, .7, TRIM)
    m.box(sign*(W+7.4)/2, 3.5, BASE, W-9, 27, 7, WHITE)
    m.box(sign*20.7, 3.5, 14, 26.2, 27, 6.2, WHITE, top=False, bottom=False)
    m.box(sign*20.7, 3.5, 20.2, 27, 27, .3, TRIM)
    # Main tiled roof with a hip behind the portico and a rear gable parapet.
    for y0, y1, za, zb in ((FRONT+.7, -10, 19.1, 20.5), (17, REAR-.7, 20.5, 19.1)):
        a, b = sorted((sign*8, sign*(W-.7)))
        m.quad((a, y0, za), (b, y0, za), (b, y1, zb), (a, y1, zb), TILE)
        for q in (a, b):
            y, h = (y1, y0) if zb > za else (y0, y1), 19.1
            tri = ((q, y[1], h), (q, y[0], h), (q, y[0], 20.5))
            m.tri(*tri, WHITE)
            m.tri(*tri[::-1], WHITE)
    gable(m, sign*20.7, 13.3, -13, 19, 20.5, 26, TILE, WHITE, 8)
    for d in (-1, 1):
        m.beam((sign*20.7+d*13.3, 19, 20.6), (sign*20.7, 19, 26.1), .35, TRIM, 4)

    front = m.wall((-W, FRONT), (W, FRONT))
    rear = m.wall((W, REAR), (-W, REAR))
    side = m.wall((W, FRONT), (W, REAR)) if sign > 0 else m.wall((-W, REAR), (-W, FRONT))
    along = (lambda y: y-FRONT) if sign > 0 else (lambda y: REAR-y)

    # Front bays between tower and portico, then the outer wing.
    for i, bx in enumerate((7.1, 10.5, 31.1, 34.6)):
        s = W+sign*bx
        on = (i*2+music) % 5 in (1, 4)
        sash(front, s, 9.2, 1.35, 3.6, LIT if on else DARK)
        oculus(front, s, 16.1)
        arch(front, s, 1.6, 4.1, LIT if i == 2-music else DARK, .9)
    for bx in (5.55, 8.8, 12, 29.3, 32.85, 36.3):
        front.box(W+sign*bx, BASE, .75, .4, EAVE-BASE, TRIM, .1, False)
    courses(front, W+min(sign*5.1, sign*12.4), W+max(sign*5.1, sign*12.4))
    courses(front, W+min(sign*28.8, sign*W), W+max(sign*28.8, sign*W))
    balustrade(front, W+min(sign*5.2, sign*12.2), W+max(sign*5.2, sign*12.2), 19.1, 1.1)
    balustrade(front, W+min(sign*29.2, sign*W), W+max(sign*29.2, sign*W), 19.1, 1.1)

    # Side front: arched pavilions, and five wide glazed bays between.
    for c, half in ((-14.75, 4.75), (22, 5)):
        s = along(c)
        bow(side, s, 19.1, 7.2, 2.7, 3.4, TRIM, .25)
        for d in (-1, 1):
            side.box(s+d*(half-.6), BASE, .9, .4, EAVE-BASE, TRIM, .1, False)
            side.box(s+d*(half-.55), 19.1, 1.1, 1.1, 1.3, TRIM, -.5)
        for d in (-1.8, 1.8):
            sash(side, s+d, 9.2, 1.35, 3.6, LIT if (c > 0) == (d > 0) and music else DARK)
            oculus(side, s+d, 16.1)
        arch(side, s, 2.1, 4.6, DARK)
        courses(side, s-half, s+half)
    gallery = m.wall((W-.8, FRONT), (W-.8, REAR)) if sign > 0 else m.wall((-W+.8, REAR), (-W+.8, FRONT))
    upper = m.wall((33.8, FRONT), (33.8, REAR)) if sign > 0 else m.wall((-33.8, REAR), (-33.8, FRONT))
    gallery.box(along(3.5), 13.7, 27, .5, .7, TRIM, .1)
    for i in range(5):
        s = along(-7.3+5.4*i)
        gallery.panel(s, BASE+.5, 4.1, 5.5, DARK, .06)
        if (i+music*2) % 4 == 1:
            gallery.panel(s+.9, BASE+1.1, 1.9, 4.1, LIT, .1)
        if m.detail:
            gallery.box(s, BASE+.5, .12, .12, 5.5, STEEL, .1)
            gallery.box(s, BASE+3.6, 4.1, .12, .12, STEEL, .1)
        arch(side, s, 1.9, 4.5, DARK if i != 3 else LIT)
        upper.panel(s, 15.4, 3.2, 2.6, GREY, .04)
        if m.detail:
            for d in (-.9, .9):
                upper.panel(s+d, 15.8, .9, 1.8, DARK, .08)
    for i in range(6):
        gallery.box(along(-10+5.4*i), BASE, 1., .5, 6.3, TRIM, .15, False)
        upper.box(along(-10+5.4*i), 14.4, .6, .3, 5.6, TRIM, .08, False)
    courses(side, along(3.5)-13.5, along(3.5)+13.5)
    balustrade(gallery, along(3.5)-13.4, along(3.5)+13.4, 14.4, 1.)

    # Rear: a shallow temple front between bays of banded paired columns.
    m.box(x, REAR+.35, 0, PW*2, .7, BASE, STONE, top=False)
    m.box(x, REAR+.35, BASE, PW*2, .7, 9.5, GREY, top=False, bottom=False)
    pediment(m, x, REAR+.9, REAR-.2, 16.9, 17)
    proud = m.wall((x+PW, REAR+.7), (x-PW, REAR+.7))
    courses(proud, 0, PW*2)
    for s in (3.8, 8.2, 12.6):
        arch(proud, s, 2.1, 4.7, SHUTTER)
        sash(proud, s, 8.9, 1.35, 4.4, SHUTTER)
        oculus(proud, s, 15.5)
    for s in (.6, 1.75, 6, 10.4, PW*2-1.75, PW*2-.6):
        if m.detail:
            order(proud, s, BASE+.35, 16.9, .4)
        else:
            proud.panel(s, BASE, .8, 9.5, TRIM, .3)
    for i, bx in enumerate((9.9, 31.1, 34.6)):
        s = W-sign*bx
        sash(rear, s, 8.9, 1.35, 4.2, SHUTTER)
        rear.panel(s, .5, 1.5, 3.8, LIT if i == music else SHUTTER, .09)
        for d in (-1.4, 1.4):
            rear.box(s+d, BASE, .5, .35, 8.6, TRIM, .12, False)
            if m.detail:
                for z in (9.6, 11.3, 13):
                    rear.box(s+d, z, .8, .55, .5, TRIM, .14)
    rear.box(W-sign*10, 19.1, 4.2, .4, 1.3, WHITE, -.3)
    rear.box(W-sign*32.8, 19.1, 7.6, .4, 1.3, WHITE, -.3)


def centre(m):
    """Link range, main entrance and glazed passage between the halls."""
    m.box(0, 3.2, BASE, 15.4, 45.4, EAVE-BASE, GREY, top=False, bottom=False)
    m.box(0, 3.2, EAVE, 15.4, 46, .7, TRIM)
    m.box(0, FRONT-.6, 0, 10.2, 1.4, BASE, STONE, top=False, bottom=False)
    m.box(0, FRONT-.6, BASE, 10.2, 1.4, EAVE-BASE, GREY, top=False, bottom=False)
    m.box(0, FRONT-.6, BASE, 10.6, 1.8, .35, STONE)
    m.box(0, FRONT-.6, EAVE-.4, 10.9, 2.1, 1.1, TRIM)
    w = m.wall((-5.1, FRONT-1.3), (5.1, FRONT-1.3))
    courses(w, 0, 10.2)
    arch(w, 5.1, 3.7, 5.7, LIT, .1)
    for s in (.5, 1.6, 8.6, 9.7):
        w.box(s, BASE, .75, .5, 10.6, TRIM, .15, False)
    w.panel(5.1, 9, 4.4, 5.7, TRIM, .05)
    for s, k in ((3.6, .8), (5.1, 1.35), (6.6, .8)):
        w.panel(s, 9.6, k, 3.7, LIT if k > 1 else DARK, .1)
    if m.detail:
        w.box(5.1, 8.7, 5, .9, .35, TRIM, .3)
        bow(w, 5.1, 13.6, 3.2, .9, .3, TRIM, .3)
        w.box(5.1, 11.8, 4.4, .15, .14, TRIM, .12)
    bow(w, 5.1, 19.1, 9.2, 3.6, 3, TRIM, .2)
    if m.detail:
        bow(w, 5.1, 19.3, 7.4, 2.7, .1, WHITE, .3)

    # The atrium light: glass beneath a run of grey aluminium fins.
    m.box(0, 8.4, 19, 12, 34.4, 1.7, SKY, top=False, bottom=False)
    for d in (-1, 1):
        a, b = (d*6, -8.8), (d*6, 25.6)
        if d < 0:
            a, b = b, a
        m.quad((*a, 20.7), (*b, 20.7), (0, b[1], 21.3), (0, a[1], 21.3), SKY)
        inner = m.wall((d*7.7, -9), (d*7.7, 25)) if d < 0 else m.wall((d*7.7, 25), (d*7.7, -9))
        bow(inner, 17, 20.2, 7, 3, 1.2, TRIM, 0)
    n = 23 if m.detail else 9
    for i in range(n):
        m.box(0, -8.2+33.4*i/(n-1), 21.35, 12.4, .22 if m.detail else .4, .5, STEEL)
    m.box(0, 25.7, 19, 9, 1.4, 2.6, SKY, top=STEEL)
    rear = m.wall((7.7, 25.9), (-7.7, 25.9))
    for s in (3.2, 7.7, 12.2):
        sash(rear, s, 8.9, 1.35, 4.2, SHUTTER)
        for d in (-1.35, 1.35):
            rear.box(s+d, BASE, .5, .35, 8.6, TRIM, .12, False)
            if m.detail:
                for z in (9.6, 11.3, 13):
                    rear.box(s+d, z, .8, .55, .5, TRIM, .14)
    low = m.wall((W, REAR), (-W, REAR))
    arch(low, W, 3, 5, LIT, .1)
    courses(low, 0, W-PC-PW)
    courses(low, W-12.4, W+12.4)
    courses(low, W+PC+PW, W*2)


def tower(m):
    y, body = -14.6, washed("f3f1ea")
    m.box(0, y, 19, 9.2, 9.2, 3.4, WHITE)
    m.prism([(-3.95, y-3.95), (3.95, y-3.95), (3.95, y+3.95), (-3.95, y+3.95)], 22.4, 42.2, body, False)
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(i*4.35, y+j*4.35, 19, 1.5, 1.5, 7.6, TRIM, top=False, bottom=False)
            m.box(i*4.35, y+j*4.35, 26.6, 1.9, 1.9, .4, TRIM)
            m.column(i*4.35, y+j*4.35, 27, .6, 1., TRIM, 6, .15)
            # Belfry corner piers.
            m.box(i*2.95, y+j*2.95, 43, 1.9, 1.9, 5.3, body, top=False, bottom=False)
            if m.detail:
                for z in (44, 45.4, 46.8):
                    m.box(i*2.95, y+j*2.95, z, 2.1, 2.1, .55, TRIM)
    m.box(0, y, 41.7, 8.7, 8.7, .5, TRIM)
    m.box(0, y, 42.2, 9.5, 9.5, .8, TRIM)
    m.box(0, y, 43, 3.6, 3.6, 5.3, "655f55", top=False, bottom=False)
    m.box(0, y, 48.3, 8.3, 8.3, .7, TRIM)
    c = [(-3.95, y-3.95), (3.95, y-3.95), (3.95, y+3.95), (-3.95, y+3.95)]
    for i, w in enumerate(m.walls(c)):
        s = w.length/2
        if m.detail:
            w.clock(s, 39.8, 1.75, .14, warm("5d5c56"), "2f3438", 10, 9)
            disc(w, s, 39.8, 2.05, TRIM, .08, 20)
            for k in range(12):
                w.panel(s, 23.4+k*1.2, 7.86, .09, washed("d2d0c9"), .05)
            for d in (-3, -2.2, 2.2, 3):
                w.box(s+d, 40.7, .4, .5, 1., TRIM, .2)
        else:
            disc(w, s, 39.8, 1.8, warm("5d5c56"), .14, 10)
        w.panel(s, 29, 1, 3, DARK, .13)
        w.panel(s, 35, .4, 1.5, DARK, .13)
        for d in (-1.2, 0, 1.2):
            x0, y0 = w.xy(s+d, -.8)
            m.column(x0, y0, 43, .33, 5.3, TRIM, 6 if m.detail else 4, cap=False)
        bow(w, s, 42.6, 4.6, 1., .8, TRIM, .55)
    m.light(0, y-5.2, 44, 8, "ffd9a0")
    n = 20 if m.detail else 10
    m.column(0, y, 49, 3.2, .5, TRIM, n)
    m.column(0, y, 49.5, 2.85, 1.3, WHITE, n, cap=False)
    m.column(0, y, 50.8, 3.05, .3, TRIM, n)
    m.dome(0, y, 51.1, 2.6, 2.2, COPPER, n, 6 if m.detail else 3)
    m.column(0, y, 53.2, .3, .8, COPPER, 6, .1)
    if m.detail:
        for i in range(10):
            a = 2*pi*i/10
            path = [(2.63*cos(t)*cos(a), y+2.63*cos(t)*sin(a), 51.1+2.23*sin(t)) for t in (0, .5, 1, 1.45)]
            m.rail(path, .05, COPPER, 3)


def build(m):
    m.box(0, .1, 0, 76, 56.2, .06, pavers("c3beb4"), bottom=False)
    m.box(0, (FRONT+REAR)/2, 0, W*2, REAR-FRONT, BASE, STONE, top=False, bottom=False)
    m.box(0, (FRONT+REAR)/2, BASE-.3, W*2+.5, REAR-FRONT+.5, .4, STONE)
    hall(m, -1, 0)
    hall(m, 1, 1)
    centre(m)
    tower(m)
