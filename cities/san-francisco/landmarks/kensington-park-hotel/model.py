"""Kensington Park Hotel, the 1924 Elks Club at 450 Post Street.

Original geometry in metres. X runs east along Post Street, Y runs back into
the block and Z is height above the kerb. The origin is the middle of the
street front, so the shopfronts meet the pavement. See source.json.
"""
from math import cos, pi, sin
from zlib import crc32
from art import brick, glass, metal, warm, window

PLACE = dict(name="Kensington Park Hotel", at=[-122.4093425, 37.7882733], angle=9.2,
             group="building", view=[1, 6, 34, 18.9, 38, -42], detail=60,
             replace=[[[-14.0, -.6], [14.1, -.6], [14.1, 43.2], [5.6, 43.2],
                       [5.6, 41.2], [-14.0, 43.2]]])

BRICK = brick("d6bf97")
SIDE = brick("c9b48f")
TERRA = "c7a676"
PALE = "d5bb8f"
SHADE = "a98556"
ROOF = "77767b"
PALE_ROOF = "b5b4b0"
PANE = glass("3d4854")
SASH = "56675f"
FRONT = .65                 # recessed middle of the street wall
WEST, EAST = -13.3, 13.7    # outer edges
A, B = -7.7, 7.5            # inner edges of the two towers
BAY = (B-A)/3
ROWS = [29.3+3*i for i in range(6)]


def pane(m, wall, s, z, w, h, key, out=.08, arched=False, share=23, frame=True):
    """One window. The occupied rooms are the same at both detail levels."""
    n = crc32(key.encode()) % 100
    tint = (warm("6b6251") if n % 2 else window("56606a")) if n < share else PANE
    if arched:
        wall.arch(s, z, w, h, tint, out, 6 if m.detail else 4)
    else:
        wall.panel(s, z, w, h, tint, out)
    if m.detail and frame:
        wall.box(s, z-.2, w+.36, .3, .2, TERRA, .1)
        wall.panel(s, z+h*.48, w, .09, SASH, out+.03)


def grid(m, wall, name, cols, rows, w=1.15, h=1.65, margin=1.2, share=18):
    for i in range(cols):
        s = margin+(wall.length-2*margin)*(i+.5)/cols
        for z in rows:
            pane(m, wall, s, z, w, h, f"{name}/{i}/{z:.1f}", share=share)


def block(m, x0, x1, y0, y1, z0, z1, tint=SIDE, roof=ROOF, rim=.6):
    """Walls, flat roof and a low parapet. z1 is the top of the parapet."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, z0, ring, z1, tint)
    if not rim or (z1 < 32 and not m.detail):   # low courtyard roofs
        return m.cap(ring, z1, roof)
    t = .32
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.cap(ring, z1, PALE, [inner])
    m.sides(inner[::-1], z1-rim, inner[::-1], z1, SIDE)
    m.cap(inner, z1-rim, roof)


def massing(m):
    # Street block. The middle roof lies below the towers and the gable.
    block(m, A, B, FRONT+.5, 19.9, 0, 55.7, rim=.7)
    for x0, x1, inset in ((WEST, A, (.35, 0)), (B, EAST, (0, .35))):
        ring = [(x0, 0), (x1, 0), (x1, 19.9), (x0, 19.9)]
        m.prism(ring, -1.5, 48.3, BRICK, ROOF)
        block(m, x0+inset[0], x1-inset[1], .25, 5.5, 48.3, 61.5, BRICK, rim=.45)
    block(m, WEST+.35, A, 5.5, 10.5, 48.3, 58.3)
    block(m, WEST+.35, A, 10.5, 19.0, 48.3, 60.9)
    block(m, B, EAST-.35, 5.5, 15.0, 48.3, 59.9, rim=.7)
    block(m, B, EAST-.35, 15.0, 19.9, 48.3, 56.2)
    # Rear hotel wing, over the wider club floors and the low side roofs.
    block(m, -9.1, 8.2, 19.9, 40.4, -1.5, 30.7, rim=0)
    block(m, -8.0, 7.35, 21.2, 39.5, 30.7, 40.0, roof=PALE_ROOF, rim=.75)
    block(m, WEST, -9.1, 19.9, 24.6, -1.5, 30.4)
    block(m, WEST, -9.1, 24.6, 40.4, -1.5, 25.1)
    block(m, WEST, -11.2, 40.4, 42.6, -1.5, 28.3, rim=0)
    block(m, WEST, -11.2, 37.7, 40.4, 25.1, 28.3, rim=0)
    block(m, 8.2, 13.6, 19.9, 33.0, -1.5, 25.1)
    block(m, 8.2, 13.6, 33.0, 37.8, -1.5, 28.6)
    block(m, 6.1, 13.7, 37.8, 42.7, -1.5, 31.3)


def rooftop(m):
    # Two raking braces hold the gable from behind.
    for x in (-2.35, 2.15):
        for side in (-.16, .16):
            p = [(x+side, 1.15, 55), (x+side, 7.0, 55), (x+side, 1.15, 58.7)]
            m.tri(*(p if side > 0 else p[::-1]), SIDE)
        m.quad((x+.16, 7, 55), (x+.16, 1.15, 58.7), (x-.16, 1.15, 58.7), (x-.16, 7, 55), PALE)
    m.box(-1.0, 18.3, 55, 2.2, 2.2, 2.8, SIDE, top=ROOF, bottom=False)
    m.box(-4.4, 17.0, 55, 1.3, 1.2, 1.5, metal("a9a9a6"), bottom=False)
    m.box(10.6, 2.8, 61.05, 1.0, .9, 2.3, metal("a9a9a6"), bottom=False)
    for x, y in ((-3.4, 27.2), (-3.4, 34.5), (3.7, 27.2), (3.7, 34.5)):
        m.box(x, y, 39.25, 1.2, 1.2, .95, metal("a4a5a4"), bottom=False)
    # Flagpole behind the peak of the gable.
    m.beam((0, 1.95, 55), (0, 1.95, 68), .09, metal("d8d7d0"), 5, .06)
    m.box(0, 1.95, 67.95, .24, .24, .2, metal("d3ad5b"))
    for i in range(5):
        c = "b34748" if i % 2 == 0 else "eee9de"
        z = 66.35+i*.3
        for y, flip in ((1.93, 1), (1.97, -1)):
            q = [(.1, y, z), (2.5, y, z), (2.5, y, z+.3), (.1, y, z+.3)]
            m.quad(*q[::flip], c)
    for y, flip in ((1.90, 1), (2.0, -1)):
        q = [(.1, y, 66.95), (1.05, y, 66.95), (1.05, y, 67.85), (.1, y, 67.85)]
        m.quad(*q[::flip], "34476b")


def gable(m):
    y0, y1, mid = FRONT, FRONT+.5, (A+B)/2
    m.quad((A, y0, -1.5), (B, y0, -1.5), (B, y0, 58), (A, y0, 58), BRICK)
    m.tri((A, y0, 58), (B, y0, 58), (mid, y0, 60.4), BRICK)
    m.quad((B, y1, 55), (A, y1, 55), (A, y1, 58), (B, y1, 58), SIDE)
    m.tri((B, y1, 58), (A, y1, 58), (mid, y1, 60.4), SIDE)
    for p, q in (((A, 58), (mid, 60.4)), ((mid, 60.4), (B, 58))):
        lo, hi = y0-.14, y1+.1
        m.quad((p[0], lo, p[1]+.16), (q[0], lo, q[1]+.16), (q[0], hi, q[1]+.16), (p[0], hi, p[1]+.16), PALE)
        m.quad((p[0], lo, p[1]-.2), (q[0], lo, q[1]-.2), (q[0], lo, q[1]+.16), (p[0], lo, p[1]+.16), TERRA)
    m.box(mid, y0+.2, 58.6, 1.5, .8, 2.2, TERRA)
    if m.detail:
        w = m.wall((A, y0-.2), (B, y0-.2))
        w.arch(w.length/2, 58.95, .7, 1.45, SHADE, .06, 6)


def curve(cx, z, half, rise, n):
    return [(cx+half*cos(pi*i/n), z+rise*sin(pi*i/n)) for i in range(n+1)]


def hood(m, cx, half, z, rise, y, tint, n, r, fill=None):
    """An arched moulding with an optional panel below it."""
    p = curve(cx, z, half, rise, n)
    for a, b in zip(p, p[1:]):
        if fill:
            m.tri((cx, y, z), (a[0], y, a[1]), (b[0], y, b[1]), fill)
        if m.detail:
            m.beam((a[0], y-.1, a[1]), (b[0], y-.1, b[1]), r, tint, 5)
        elif r > .1:        # a flat band reads the same from far away
            m.quad((a[0], y-.1, a[1]-r), (b[0], y-.1, b[1]-r),
                   (b[0], y-.1, b[1]+r), (a[0], y-.1, a[1]+r), tint)


def middle(m):
    """Three tall bays. Paired rooms climb to lacy terra-cotta hoods."""
    w = m.wall((A, FRONT), (B, FRONT))
    n = 12 if m.detail else 6
    for i in range(3):
        c = BAY*(i+.5)
        cx = A+c
        # Two club floors behind each broad segmental arch.
        w.panel(c, 7.55, BAY-1.05, 6.75, PALE, .05)
        hood(m, cx, BAY/2-.52, 14.1, .85, FRONT-.12, TERRA, n, .2, PALE)
        for j in range(3):
            s = c+(j-1)*1.28
            pane(m, w, s, 7.7, .94, 2.45, f"club2/{i}/{j}", .13, share=38, frame=False)
            pane(m, w, s, 11.35, .94, 2.8, f"club3/{i}/{j}", .13, True, 38, False)
            if m.detail:
                w.panel(s, 10.3, .94, .85, TERRA, .13)
                for k in (-.27, 0, .27):
                    w.panel(s+k, 10.42, .1, .58, SHADE, .16)
                w.panel(s, 8.9, .94, .08, SASH, .17)
                w.panel(s, 12.5, .94, .08, SASH, .17)
        if m.detail:
            for s in (c-.64, c+.64):
                w.box(s, 7.6, .18, .2, 5.7, TERRA, .16)
        for j in (-1, 1):
            s = c+j*1.22
            pane(m, w, s, 18.0, 1.9, 2.6, f"mezz/{i}/{j}", share=38)
            pane(m, w, s, 23.35, 1.42, 2.85, f"tall/{i}/{j}")
            for k, z in enumerate(ROWS+[48.55, 51.15]):
                pane(m, w, s, z, 1.36, 1.75, f"mid/{i}/{j}/{k}")
            if m.detail:
                w.panel(s, 19.35, .09, 1.25, SASH, .13)
                w.panel(s, 22.35, 1.7, .62, TERRA, .1)
                w.panel(s, 50.42, 1.36, .5, TERRA, .1)
                for k in range(4):
                    w.panel(s-.6+.4*k, 22.45, .16, .4, SHADE, .13)
                    w.panel(s-.48+.32*k, 50.48, .11, .38, SHADE, .13)
                diamond(m, w, s, 28.05)
                hood(m, cx+j*1.22, .82, 46.0, .28, FRONT-.05, TERRA, 4, .08)
        # Slender pilaster between the paired rooms.
        w.box(c, 17.7, .42, .36, 36.2, PALE, .12)
        # Hanging lacework below the high arch.
        hood(m, cx, BAY/2-.42, 53.55, 2.6, FRONT-.12, TERRA, n, .22, PALE)
        if m.detail:
            hood(m, cx, BAY/2-.85, 53.55, 2.15, FRONT-.14, SHADE, 10, .07)
            for k in range(-4, 5):
                if k:
                    top = 53.55+2.15*(1-(k*.42/(BAY/2-.75))**2)**.5
                    w.box(c+k*.42, 53.1, .2, .26, top-53.1, TERRA if k % 2 else SHADE, .2)
            w.box(c, 53.1, .3, .4, 2.6, TERRA, .25)
    # Broad piers end in pinnacles on the gable.
    for i in (1, 2):
        s = BAY*i
        w.box(s, 7.3, .95, .85, 9, PALE, .1)
        w.box(s, 17.6, 1.02, .8, 36.2, BRICK, .12, PALE)
        w.box(s, 53.8, .62, .6, 2.1, TERRA, .12)
        m.column(*w.xy(s, .12), 55.9, .42, 2.4, TERRA, 4, 0, phase=pi/4)
        for z, h in ((22.1, 1.2), (47.4, .9)):
            w.box(s, z, 1.24, 1.05, h, TERRA, .16)
    for s in (.2, w.length-.2):
        w.box(s, 7.3, .4, .5, 46.4, PALE, .12)
    w.box(w.length/2, 47.7, w.length, .3, .3, TERRA, .1)
    w.box(w.length/2, 22.0, w.length, .3, .22, TERRA, .1)


def diamond(m, wall, s, z, r=.52):
    p = [wall.pt(s+x*r, z+y*r*.72, .09) for x, y in ((0, -1), (1, 0), (0, 1), (-1, 0))]
    m.quad(*p, SHADE)
    p = [wall.pt(s+x*r*.5, z+y*r*.36, .13) for x, y in ((0, -1), (1, 0), (0, 1), (-1, 0))]
    m.quad(*p, PALE)


def towers(m):
    for name, x0, x1, lo, hi in (("w", WEST, A, WEST+.35, A), ("e", B, EAST, B, EAST-.35)):
        w = m.wall((x0, 0), (x1, 0))
        up = m.wall((lo, .25), (hi, .25))
        c = w.length/2
        for j in (-1, 1):
            pane(m, w, c+j*1.35, 7.85, .92, 2.15, f"{name}/low/{j}", arched=True)
        pane(m, w, c, 11.7, 1.32, 2.4, name+"/3")
        pane(m, w, c, 17.35, 1.32, 2.75, name+"/4")
        pane(m, w, c, 24.0, 1.32, 2.75, name+"/5")
        for k, z in enumerate(ROWS):
            pane(m, w, c, z, 1.36, 1.75, f"{name}/{k}")
        for z in (48.75, 51.4):
            pane(m, up, up.length/2, z, 1.3, 1.65, f"{name}/{z}")
        # Shallow brick buttresses and a crenellated stone cap.
        for s in (.45, up.length-.45):
            up.box(s, 48.3, .9, .32, 11.8, BRICK, .1)
            up.box(s, 60.1, 1.0, .75, 1.75, TERRA, -.1)
        up.box(c-.18, 60.75, up.length-2, .5, .85, TERRA, 0)
        # Open belfry panel, shown as a deep shadow.
        up.panel(up.length/2, 55.6, 1.62, 3.8, TERRA, .06)
        up.panel(up.length/2, 55.85, 1.24, 3.25, "5d4e3b", .1)
        # Belt courses turn the visible corners.
        for z, h, d in ((15.1, .3, .4), (21.9, .3, .4), (47.75, .55, .65)):
            w.box(c, z, w.length, d, h, TERRA, .06)
        if m.detail:
            for j in (-.33, .33):
                up.arch(up.length/2+j, 56.0, .46, 2.4, SHADE, .14, 5)
            up.box(up.length/2, 55.85, .13, .16, 3.2, PALE, .16)
            up.box(up.length/2, 55.4, 1.9, .4, .22, TERRA, .12)
            up.panel(up.length/2, 50.6, 1.3, .55, TERRA, .1)
            diamond(m, w, c, 28.15)
            w.panel(c, 22.3, 1.5, .55, TERRA, .1)
            for z, h in ((11.7, 2.4), (17.35, 2.75), (24.0, 2.75)):
                w.box(c, z+h+.12, 1.95, .26, .17, TERRA, .1)
                for j in (-.9, .9):
                    w.box(c+j, z+h-.28, .17, .26, .42, TERRA, .1)
                w.panel(c, z, .07, h, SASH, .12)
            for j in (-1, 1):
                for k in range(4):
                    w.panel(c+j*1.35-.6, 7.95+k*.5, .2+.1*(k % 2), .3, TERRA, .06)
                    w.panel(c+j*1.35+.6, 7.95+k*.5, .2+.1*(k % 2), .3, TERRA, .06)


def balcony(m):
    w = m.wall((-9, 0), (9, 0))
    w.box(9, 15.95, 18, 1.5, .45, TERRA, .6, PALE)
    w.box(9, 16.4, 18, .2, 1.2, PALE, 1.22)
    for s in (.1, 17.9):
        w.box(s, 16.4, .2, 1.2, 1.2, PALE, .62)
    for x in (A+.1, A+BAY, A+2*BAY, B-.1):
        for d in (-.32, .32):
            w.box(x+9+d, 14.75, .3, 1.0, 1.2, TERRA, .42)
        w.box(x+9, 16.35, .62, .36, 1.42, TERRA, 1.24)
    if m.detail:
        for i in range(34):
            s = .5+i*17/33
            if min(abs(s-9-x) for x in (A, A+BAY, A+2*BAY, B)) < .42:
                continue
            for lean in (-1, 1):
                q = [w.pt(s-.19*lean, 16.6, 1.35), w.pt(s-.19*lean+.1, 16.6, 1.35),
                     w.pt(s+.19*lean+.1, 17.35, 1.35), w.pt(s+.19*lean, 17.35, 1.35)]
                m.quad(*q, SHADE)
        for i in range(26):
            w.box(.6+i*16.8/25, 15.65, .22, .5, .3, TERRA, .95)


def street(m):
    """Shops, two lodge entrances and the hotel arch under blank awnings."""
    w = m.wall((WEST, 0), (EAST, 0))
    at = lambda x: x-WEST
    # Ground floor face, flush with the towers.
    w.box(at(.2), -1.5, w.length, .75, 8.7, PALE, -.32)
    w.box(at(.2), 7.1, w.length, .5, .35, TERRA, .1)
    for i, (x0, x1) in enumerate(((-12.6, -8.15), (-7.85, -3.4), (3.4, 7.75), (8.2, 12.7))):
        c, half = (x0+x1)/2, (x1-x0)/2
        w.panel(at(c), .35, 2*half, 3.3, glass("38414a"), .1)
        p = curve(c, 3.65, half, 1.05, 8 if m.detail else 5)
        for a, b in zip(p, p[1:]):
            m.tri((c, -.1, 3.65), (a[0], -.1, a[1]), (b[0], -.1, b[1]), glass("38414a"))
        # Lit displays are separate panels with dark glass around them.
        for j in (-1, 1):
            if (i, j) != (3, 1):
                w.panel(at(c+j*half*.52), .75, half*.62, 1.75, warm("8f7a58"), .15)
        if m.detail:
            hood(m, c, half, 3.65, 1.05, -.06, TERRA, 8, .1)
            w.box(at(c), 2.85, 2*half, .16, .16, "e4ded0" if i == 0 else "3e3b38", .14)
            for x in (x0, c, x1):
                w.box(at(x), .1, .14, .18, 3.5, "e4ded0" if i == 0 else "3e3b38", .14)
    # Hotel portal, a stone arch inside a taller Gothic frame.
    w.box(at(0), 0, 5.3, .45, 7.7, TERRA, .12)
    w.arch(at(0), .1, 3.9, 5.7, SHADE, .37, 12 if m.detail else 6)
    w.arch(at(0), .1, 3.2, 5.25, "5b4a37", .41, 12 if m.detail else 6)
    w.panel(at(0), .2, 1.75, 2.45, warm("efc88c"), .46)
    if m.detail:
        for i in range(13):
            s = -2.4+i*.4
            w.box(at(s), 6.15, .13, .16, 1.3, PALE, .4)
        for x in (-2.35, 2.35):
            w.box(at(x), 0, .5, .3, 6.0, PALE, .42)
            m.column(x, -.65, 6.3, .28, 1.7, TERRA, 6, .42)
    awning(m, -5.62, 4.3, 3.0, 1.85, 2.1, "c9ad83", "302f31")
    awning(m, 0, 3.0, 3.1, 1.35, 2.5, "b99a72", "302f31")
    for x in (4.2, 5.6, 7.0, 8.9, 10.3, 11.7):
        awning(m, x, 1.36, 3.0, .6, 1.5, "4c443e", "3a3532")
    m.light(0, -2.0, 2.9, 6.0, "ffc384")
    for x in (-10.4, -5.6, 5.6):
        m.light(x, -1.6, 2.4, 4.0, "ffbd7a")


def awning(m, x, width, z, rise, out, tint, trim):
    """Rounded canvas awning with a plain valance and no lettering."""
    n = 6 if m.detail else 2
    p = [(-.12-out*sin(pi*i/(2*n)), z+rise*cos(pi*i/(2*n))) for i in range(n+1)]
    a, b = x-width/2, x+width/2
    for (y, u), (v, t) in zip(p, p[1:]):
        m.quad((a, v, t), (b, v, t), (b, y, u), (a, y, u), tint)
        m.tri((a, -.12, z), (a, v, t), (a, y, u), tint)
        m.tri((b, -.12, z), (b, y, u), (b, v, t), tint)
    m.box(x, -.12-out/2, z-.38, width, out, .38, trim)


def backs(m):
    # Plain upper sides and courtyard rooms. Only the exposed storeys matter.
    grid(m, m.wall((EAST, 0), (EAST, 19.9)), "east", 5, ROWS[4:], margin=1.6)
    grid(m, m.wall((EAST-.35, 5.5), (EAST-.35, 15)), "eastup", 3, [48.9, 52, 55.2])
    grid(m, m.wall((EAST, 19.9), (WEST, 19.9)), "north", 8, ROWS[2:], margin=1.1)
    grid(m, m.wall((B, 19.9), (A, 19.9)), "northup", 5, [48.9, 51.9])
    grid(m, m.wall((7.35, 21.2), (7.35, 39.5)), "wing-e", 6, [31.8, 35.0])
    grid(m, m.wall((-8, 39.5), (-8, 21.2)), "wing-w", 6, [31.8, 35.0])
    grid(m, m.wall((7.35, 39.5), (-8, 39.5)), "wing-n", 5, [31.8, 35.0])
    grid(m, m.wall((6.1, 40.4), (-9.1, 40.4)), "club-n", 5, [20.2, 23.4, 26.6])
    grid(m, m.wall((-9.1, 37.7), (-9.1, 24.6)), "club-w", 4, [26.6])


def build(m):
    massing(m)
    gable(m)
    rooftop(m)
    middle(m)
    towers(m)
    balcony(m)
    street(m)
    backs(m)
