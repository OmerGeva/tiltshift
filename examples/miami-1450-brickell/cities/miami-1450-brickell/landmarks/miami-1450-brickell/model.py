"""1450 Brickell, the faceted glass office tower at Brickell Avenue and Broadway.

The local frame follows the Brickell front: +X faces the avenue, +Y runs north
along it. The tower leans inward on the avenue and Broadway sides. A raked bay
stands proud of each, and between them the cut corner closes to a single edge
about halfway up. Plane equations are fitted to the 2024 federal laser survey.
"""
import numpy as np
from art import (along, curtain, earcut, edges, glass, metal, pavers, warm)

PLACE = dict(name="1450 Brickell", at=[-80.193111125, 25.758736585], angle=-13.25,
             group="attraction", view=[0, 2, 70, 17.8, 60, -38], detail=95,
             anchor=[8, -34, 153],
             replace=[[(-20.1, -34.2), (12.2, -45.6), (21.2, -39), (21.2, 20.6),
                       (20, 20.6), (20, 63.9), (-19.8, 63.9), (-19.8, 20.6), (-20.1, 20.6)]],
             lot=dict(surface="plaza",
                      ground=[(-21, -35), (12.2, -47), (22.6, -39.9), (22.6, 64.8), (-20.8, 64.8)]))

FLOOR = 4.07      # drawn pitch. Survey bands repeat every 4.12 m.
DECK, ROOF, PARAPET = 39.2, 125.8, 127.6
WEST, NORTH, PODIUM = -20.23, 20.58, 63.95

BAND = curtain("3f7887")
BAY = curtain("5b98a2")
CUT = curtain("4b8995")
LOW = glass("263f4b")
DARK = metal("232d33")
GROOVE = "1c262c"
PARKING = glass("4a7f8b")
FRAME = "bccbce"
FIN = "a5bfc4"
PANEL = metal("5f7f88")
STEEL = metal("8d989b")
LOUVRE = metal("5e6563")
SLAT = metal("858b86")
COPPER = metal("83452f")
COPPER_DARK = metal("7b412d")
MEMBRANE = "cdd1cd"
GRAVEL = "b9bbb5"
PAVE = pavers("c4beb2")
HEDGE = "5d7d4a"


# Wall planes. z is metres above the plaza.
def east(z): return 21.17 - .0293*z
def main(x, z): return -36 - .296*(x+4) - 1.043*(2.93-.0288*z)
def front(x, z): return -36 - .296*(x+4) - 1.043*(4.376-.0245*z)
def bay_west(z): return -19.95 + .1159*z
def bay_north(z): return -4.8 - .1165*z
def cut_south(z): return .7 + .2*z if z < 72 else 15.1 - .029*(z-72)
def cut_east(z): return -28.3 - .178*z if z < 72 else -41.12 + .033*(z-72)
def nose(z): return min(12.3+.1*z, east(z))
def shoulder(z): return max(-39-.0965*z, front(east(z), z))
def crest_south(x): return 142.1+.178*(x+3.5) if x < 5.5 else 149.4+.232*(x-5.5)
def crest_east(y): return 142.4-.222*(y+21.4) if y > -30.5 else 149.4-.211*(y+30.5)


def south_at(x, z, d=0): return (x-.284*d, front(x, z)-.959*d, z)
def east_at(y, z, d=0): return (east(z)+d, y, z)
def bay_at(y, z, d=0): return (east(z)+1.15+d, y, z)
def main_at(x, z, d=0): return (x-.284*d, main(x, z)-.959*d, z)
def west_at(u, z, d=0): return (WEST-d, -u, z)
def north_at(u, z, d=0): return (-u, NORTH+d, z)
def pod_east_at(y, z, d=0): return (19.98+d, y, z)
def pod_north_at(u, z, d=0): return (-u, PODIUM+d, z)
def pod_west_at(u, z, d=0): return (-19.86-d, -u, z)


def facet_at(t, z, d=0):
    a, b = (nose(z), front(nose(z), z)), (east(z), shoulder(z))
    x, y = along(a, b, t)
    return (x+.6*d, y-.8*d, z)


def sheet(m, at, outline, tint, d=0, back=False):
    """A wall facet from an outline of (distance, height), seen from outside."""
    flat = np.array(outline, dtype=np.float64)
    for i, j, k in earcut.triangulate_float64(flat, np.array([len(flat)], dtype=np.uint32)).reshape(-1, 3):
        a, b, c = flat[i], flat[j], flat[k]
        turn = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if (turn < 0) != back:
            b, c = c, b
        m.tri(at(*a, d), at(*b, d), at(*c, d), tint)


def strip(m, at, a, b, z, h, tint, d=.09):
    """A horizontal rail. Close up it has a top and an underside."""
    if b-a < .15:
        return
    if not m.detail and tint == FRAME and h == .26:
        tint = "86a9b0"   # distant rails blend with the glass instead of whitening it
    p, q, r, s = at(a, z, d), at(b, z, d), at(b, z+h, d), at(a, z+h, d)
    m.quad(p, q, r, s, tint)
    if m.detail:
        m.quad(s, r, at(b, z+h), at(a, z+h), tint)
        m.quad(at(a, z), at(b, z), q, p, tint)


def fin(m, at, u, low, high, w, tint, d=.13):
    if high-low < 1:
        return
    a, b = u-w/2, u+w/2
    if not m.detail and tint == FIN:
        tint = "7fa6ae"
    m.quad(at(a, low, d), at(b, low, d), at(b, high, d), at(a, high, d), tint)
    if m.detail:
        m.quad(at(a, low), at(a, low, d), at(a, high, d), at(a, high), tint)
        m.quad(at(b, low, d), at(b, low), at(b, high), at(b, high, d), tint)


def rails(m, at, left, right, low, high, tint=FRAME):
    """Bright slab line and, near the camera, the finer sill above it."""
    for i in range(1, 38):
        z = i*FLOOR
        if low < z < high-.4:
            strip(m, at, left(z), right(z), z-.13, .26, tint)
        if m.detail and low < z+1.12 < high-.4:
            strip(m, at, left(z+1.12), right(z+1.12), z+1.07, .1, tint, .06)


def reach(inside, u, low, high):
    """The height range over which a raked bay contains one of its fins."""
    zs = [low+(high-low)*i/180 for i in range(181)]
    zs = [z for z in zs if inside(u, z)]
    return (zs[0], zs[-1]) if zs else (0, 0)


def banded_walls(m):
    # Avenue side, north of the raked bay. The entry cut slopes beneath it.
    sheet(m, east_at, [(bay_north(13.6), 13.6), (NORTH, 7.4), (NORTH, PARAPET),
                       (bay_north(PARAPET), PARAPET)], BAND)
    for i in range(1, 32):
        z = i*FLOOR
        for dz, h in ((0, .26), (1.12, .1)):
            if (dz == 0 or m.detail) and 7.6 < z+dz < PARAPET-.3:
                w = z+dz
                start = bay_north(w)
                end = NORTH
                if w < 13.6:   # only the part above the sloping soffit
                    start = NORTH-(w-7.4)*(NORTH-bay_north(13.6))/6.2
                strip(m, east_at, start, end, w-h/2, h, FRAME, .09 if h > .2 else .06)
    # Broadway side, west of its bay.
    sheet(m, main_at, [(WEST, 0), (bay_west(0), 0), (bay_west(PARAPET), PARAPET), (WEST, PARAPET)], BAND)
    rails(m, main_at, lambda z: WEST, bay_west, 3, PARAPET)
    # West and north. Neither leans.
    split = 10*FLOOR+.2
    sheet(m, west_at, [(-NORTH, 0), (-main(WEST, 0), 0), (-main(WEST, split), split), (-NORTH, split)], PARKING)
    sheet(m, west_at, [(-NORTH, split), (-main(WEST, split), split), (-main(WEST, PARAPET), PARAPET),
                       (-NORTH, PARAPET)], BAND)
    for i in range(1, 32):
        z = i*FLOOR
        runs = [(-NORTH, -main(WEST, z))]
        if z < 42.5:
            runs = [(-NORTH, 14), (28, -main(WEST, z))]
        for a, b in runs:
            strip(m, west_at, a, b, z-.13, .26, FRAME)
            if m.detail and z+1.12 < 125 and z > 42:
                strip(m, west_at, a, b, z+1.07, .1, FRAME, .06)
    sheet(m, north_at, [(-east(DECK), DECK), (-WEST, DECK), (-WEST, PARAPET), (-east(PARAPET), PARAPET)], BAND)
    rails(m, north_at, lambda z: -east(z), lambda z: -WEST, DECK+.5, PARAPET)
    # Copings.
    for at, a, b in ((east_at, bay_north(PARAPET), NORTH), (main_at, WEST, bay_west(PARAPET)),
                     (west_at, -NORTH, -main(WEST, PARAPET)), (north_at, -east(PARAPET), -WEST)):
        strip(m, at, a, b, PARAPET-.3, .32, FRAME, .11)
        m.quad(at(a, PARAPET, .1), at(b, PARAPET, .1), at(b, PARAPET, -.45), at(a, PARAPET, -.45), FRAME)
        sheet(m, at, [(a, ROOF), (b, ROOF), (b, PARAPET), (a, PARAPET)], GRAVEL, -.45, True)


def garage_side(m):
    """Copper wall and the louvred parking levels that face west."""
    sheet(m, west_at, [(14, 0), (28, 0), (28, 42.2), (14, 42.2)], COPPER, .12)
    for u in (14, 28):
        fin(m, west_at, u, 0, 42.4, .38, FRAME, .34)
    strip(m, west_at, 13.8, 28.2, 42.2, .4, FRAME, .34)
    if m.detail:
        for i in range(14):
            for j in range(6):
                if (i*7+j*5+i*j) % 3 == 0:
                    u, z = 14.35+j*2.24, .6+i*2.96
                    sheet(m, west_at, [(u, z), (u+2.1, z), (u+2.1, z+2.8), (u, z+2.8)], COPPER_DARK, .15)
    for i in range(1, 10):
        z = i*FLOOR+.2
        for a, b in ([(-NORTH+.3, 13.6)] + ([(28.4, 32.4)] if i % 2 else [])):
            sheet(m, west_at, [(a, z), (b, z), (b, z+1.92), (a, z+1.92)], LOUVRE, .05)
            if m.detail:
                for k in range(4):
                    strip(m, west_at, a, b, z+.2+k*.46, .13, SLAT, .11)
                for k in range(1, int((b-a)/3.4)):
                    fin(m, west_at, a+k*(b-a)/int((b-a)/3.4), z, z+1.92, .16, FRAME, .15)
    # Drive opening under the parking levels.
    sheet(m, west_at, [(-12, 0), (6, 0), (6, 3.75), (-12, 3.75)], GROOVE, .06)
    for u in (-6, 0):
        fin(m, west_at, u, 0, 3.75, .7, "cfd0ca", .12)


def broadway_bay(m):
    low = 4.07
    def right(z): return cut_south(z)-.9
    top = [(right(150.9), 150.9), (5.5, 149.4), (5.5, crest_south(5.49)), (bay_west(142.1), 142.1)]
    sheet(m, south_at, [(bay_west(low), low), (right(low), low), (right(72), 72), *top], BAY)
    a, b = bay_west(low), bay_west(142.1)
    m.quad(main_at(bay_west(low), low), south_at(a, low), south_at(bay_west(ROOF), ROOF),
           main_at(bay_west(ROOF), ROOF), CUT)
    def inside(x, z): return bay_west(z) < x < right(z) and z < crest_south(x)
    for i in range(18):
        x = -18.6+i*1.92
        fin(m, south_at, x, *reach(inside, x, low, 151.5), .15, FIN)
    if m.detail:
        for i in range(2, 36):
            z = i*FLOOR
            strip(m, south_at, bay_west(z), right(z), z-.05, .1, FIN, .05)
    # Bright raked outline and top edge.
    m.beam(south_at(a, low, .05), south_at(b, 142.1, .05), .17, FRAME, 4)
    m.beam(south_at(b, 142.1, .05), south_at(5.5, 143.7, .05), .17, FRAME, 4)
    m.beam(south_at(5.5, 149.4, .05), south_at(right(150.9), 150.9, .05), .17, FRAME, 4)
    # Dark reveal beside the corner.
    for z, w, deep in ((low, 72, .8), (72, 131, .8), (131, 150.9, .18)):
        p, q, r, s = right(z)-.15, cut_south(z)+.15, cut_south(w)+.15, right(w)-.15
        m.quad(south_at(p, z, -deep), south_at(q, z, -deep), south_at(r, w, -deep), south_at(s, w, -deep), GROOVE)
        m.quad(south_at(cut_south(z), z, -deep), south_at(cut_south(z), z),
               south_at(cut_south(w), w), south_at(cut_south(w), w, -deep), DARK)
        m.quad(south_at(right(z), z), south_at(right(z), z, -deep),
               south_at(right(w), w, -deep), south_at(right(w), w), DARK)


def brickell_bay(m):
    low = 3.2
    def left(z): return cut_east(z)+.9
    sheet(m, bay_at, [(left(low), low), (bay_north(low), low), (bay_north(142.4), 142.4),
                      (-30.5, crest_east(-30.49)), (-30.5, 149.4), (left(151), 151), (left(72), 72)], BAY)
    m.quad(bay_at(bay_north(low), low), east_at(bay_north(low), low, -1.6), east_at(bay_north(ROOF), ROOF, -1.6),
           bay_at(bay_north(ROOF), ROOF), CUT)
    def inside(y, z): return left(z) < y < bay_north(z) and z < crest_east(y)
    for i in range(18):
        y = -38.8+i*1.92
        fin(m, bay_at, y, *reach(inside, y, low, 151.5), .15, FIN)
    if m.detail:
        for i in range(1, 36):
            z = i*FLOOR
            strip(m, bay_at, left(z), bay_north(z), z-.05, .1, FIN, .05)
    m.beam(bay_at(bay_north(low), low, .05), bay_at(bay_north(142.4), 142.4, .05), .17, FRAME, 4)
    m.beam(bay_at(bay_north(142.4), 142.4, .05), bay_at(-30.5, 144.4, .05), .17, FRAME, 4)
    m.beam(bay_at(-30.5, 149.4, .05), bay_at(left(151), 151, .05), .17, FRAME, 4)
    for z, w, deep in ((low, 72, .7), (72, 131, .7), (131, 150.9, .18)):
        p, q, r, s = cut_east(z)-.15, left(z)+.15, left(w)+.15, cut_east(w)-.15
        m.quad(east_at(p, z, -deep), east_at(q, z, -deep), east_at(r, w, -deep), east_at(s, w, -deep), GROOVE)
        m.quad(east_at(cut_east(z), z), east_at(cut_east(z), z, -deep),
               east_at(cut_east(w), w, -deep), east_at(cut_east(w), w), DARK)
        m.quad(east_at(left(z), z, -deep), bay_at(left(z), z), bay_at(left(w), w), east_at(left(w), w, -deep), DARK)
    # Blank frame where the survey finds a panel held off the crown.
    sheet(m, bay_at, [(-32, 134.4), (-26, 134.4), (-26, 140.3), (-32, 140.3)], PANEL, .55)
    if m.detail:
        for a, z, b, w in ((-32, 134.4, -26, 134.4), (-26, 134.4, -26, 140.3),
                           (-26, 140.3, -32, 140.3), (-32, 140.3, -32, 134.4)):
            m.beam(bay_at(a, z, .55), bay_at(b, w, .55), .11, STEEL, 4)
            m.beam(bay_at(a, z), bay_at(a, z, .55), .07, STEEL, 4)


def corner(m):
    """The cut nose. Its two edges converge as they climb."""
    low = 4.07
    join = next(z/10 for z in range(400, 900) if nose(z/10) >= east(z/10)-.02)
    tip = 152
    sheet(m, south_at, [(cut_south(low), low), (nose(low), low), (nose(join), join), (east(tip), tip),
                        (cut_south(151), 151), (cut_south(72), 72)], CUT)
    sheet(m, east_at, [(shoulder(low), low), (cut_east(low), low), (cut_east(72), 72), (cut_east(151), 151.1),
                       (shoulder(tip), tip), (shoulder(join), join)], CUT)
    sheet(m, facet_at, [(0, low), (1, low), (1, join), (0, join)], curtain("3c7280"))
    rails(m, south_at, cut_south, nose, low-.1, 151)
    rails(m, east_at, shoulder, cut_east, low-.1, 151)
    rails(m, facet_at, lambda z: 0, lambda z: 1, low-.1, join-1.2)
    m.beam(south_at(east(tip), tip, .03), south_at(cut_south(151), 151, .03), .17, FRAME, 4)
    m.beam(east_at(shoulder(tip), tip, .03), east_at(cut_east(151), 151.1, .03), .17, FRAME, 4)
    if m.detail:
        m.beam(south_at(east(join), join, .03), south_at(east(tip), tip, .03), .09, FRAME, 4)
        m.beam(south_at(nose(low), low, .02), south_at(nose(join), join, .02), .08, FRAME, 4)
        m.beam(east_at(shoulder(low), low, .02), east_at(shoulder(join), join, .02), .08, FRAME, 4)


def street_level(m):
    # Recessed lobby beneath the raked walls.
    path = [(-19, main(-19, 0)-.6), (2, front(2, 0)+1), (12.1, front(12.1, 0)+.9),
            (20.4, -38.4), (20.4, bay_north(0)-.4), (18.4, bay_north(0)-.4), (18.4, NORTH)]
    m.quad((*path[0], 4.07), south_at(-19.4, 4.07), south_at(1.5, 4.07), (*path[1], 4.07), DARK)
    m.cap([(-19.4, -36), (1.5, front(1.5, 4)), (12.7, front(12.7, 4)), (21, -39.4), (22.2, -28),
           (22.2, -5.2), (18.4, -5.2)], 4.05, DARK)
    for k, (a, b) in enumerate(zip(path, path[1:])):
        wall = m.wall(a, b)
        sheet(m, lambda s, z, d=0, wall=wall: wall.pt(s, z, d),
              [(0, 0), (wall.length, 0), (wall.length, 4.2), (0, 4.2)], LOW)
        n = max(1, round(wall.length/2.3))
        for i in range(n):
            s = (i+.5)*wall.length/n
            if (i*5+k*3) % 7 < 3:
                wall.panel(s, .5, wall.length/n-.3, 3.1, warm("a99a78"), .05)
            if m.detail:
                wall.box(s+wall.length/n/2, 0, .13, .2, 4.05, FRAME, .06, False)
        if m.detail:
            wall.box(wall.length/2, 2.65, wall.length, .16, .11, FRAME, .07)
            wall.box(wall.length/2, 0, wall.length, .3, .42, "b8b5ab", .08)
    # Dark glazing framed by the sloping soffit over the entrance.
    y0 = bay_north(13.6)
    def slope(y): return 7.4+(NORTH-y)*6.2/(NORTH-y0)
    def back(y, z, d=0): return (19.55+d, y, z)
    ys = [y0-3, *(y0+2+i*3.3 for i in range(8)), NORTH]
    sheet(m, back, [(y0-3, 4.2), (NORTH, 4.2), (NORTH, 7.5), (y0-3, 14.2)], LOW)
    m.quad((18.4, y0-3, 4.2), (18.4, NORTH, 4.2), (19.6, NORTH, 4.2), (19.6, y0-3, 4.2), DARK)
    m.quad(back(y0, 13.6), back(NORTH, 7.4), east_at(NORTH, 7.4), east_at(y0, 13.6), DARK)
    m.beam(east_at(y0, 13.6, .1), east_at(NORTH, 7.4, .1), .2, FRAME, 4)
    for y in ys[1:-1]:
        fin(m, back, y, 4.2, slope(y), .15, FRAME, .1)
    for z in (4.3, 6.6, 8.14, 10.4, 12.2):
        end = NORTH if z < 7.4 else NORTH-(z-7.4)*(NORTH-y0)/6.2
        strip(m, back, y0-3, end, z, .15, FRAME)
    for y in (-2.5, 6.5, 15.5):
        m.box(19.3, y, 0, .85, .85, 4.2, "cfd0ca", top=False, bottom=False)
    for x, y in ((21.4, -20), (20.8, 4), (20.8, 13), (15, -44.5), (4, -42)):
        m.light(x, y, 2.6, 5.6, "ffd09a")


def podium(m):
    e, w, s, n = 19.98, -19.86, NORTH, PODIUM
    top = 40.6
    sheet(m, pod_east_at, [(s, 3.1), (n, 3.1), (n, top), (s, top)], BAND)
    sheet(m, pod_north_at, [(-e, 0), (-w, 0), (-w, top), (-e, top)], PARKING)
    sheet(m, pod_west_at, [(-n, 0), (-s, 0), (-s, top), (-n, top)], "a9aeac")
    rails(m, pod_east_at, lambda z: s, lambda z: n, 4, top)
    rails(m, pod_north_at, lambda z: -e, lambda z: -w, 4, top)
    for at, a, b in ((pod_east_at, s, n), (pod_north_at, -e, -w), (pod_west_at, -n, -s)):
        strip(m, at, a, b, top-.25, .27, FRAME, .12)
        m.quad(at(a, top, .1), at(b, top, .1), at(b, top, -.4), at(a, top, -.4), FRAME)
        sheet(m, at, [(a, DECK), (b, DECK), (b, top), (a, top)], GRAVEL, -.4, True)
    # Shops behind a low canopy.
    def shop(y, z, d=0): return (19.5+d, y, z)
    sheet(m, shop, [(s, 0), (n, 0), (n, 3.2), (s, 3.2)], LOW)
    for i in range(18):
        y = s+1.2+i*2.41
        if i*5 % 9 < 3:
            sheet(m, shop, [(y-1, .4), (y+1, .4), (y+1, 2.7), (y-1, 2.7)], warm("a99a78"), .04)
        if m.detail:
            fin(m, shop, y+1.2, 0, 3, .16, FRAME, .16)
    m.box(20.65, 33, 2.9, 1.5, 43.4, .2, FRAME)
    # Garden on the garage roof.
    m.cap([(w, s), (e, s), (e, n), (w, n)], DECK, PAVE)
    beds = [(-13.2, 46.5, 7.2, 32, 1.55), (.6, 61.3, 19.5, 2.8, 1.8), (9.4, 53, 5.6, 13, 1.2),
            (1.2, 30.8, 19, 7.4, 1.2), (1.8, 39.8, 4.2, 9.4, 1.35), (14, 48.2, 2.3, 22.5, 1.8)]
    for i, (x, y, dx, dy, h) in enumerate(beds):
        m.box(x, y, DECK, dx, dy, h, "c9c6bb" if m.detail else HEDGE, top=HEDGE, bottom=False)
        if m.detail:
            m.box(x, y, DECK+h, dx-.7, dy-.7, .16, "6c8c51" if i % 2 else HEDGE, bottom=False)
    m.box(1.8, 48.8, DECK, 15, 7.6, .13, "7f9c5f", bottom=False)
    palms = [(-15.4+(i % 2)*3.6, 33.4+i*3.4, 8.6+(i*5 % 4)*.5) for i in range(9)]
    palms += [(1.9, 26.6+i*3.5, 6.5+(i % 3)*.3) for i in range(5)]
    palms += [(14.4, y, 7.2) for y in (40.2, 54.4, 57.9)]
    for x, y, h in palms:
        m.tree(x, y, DECK+.9, h, "palm")
    m.box(-17.95, 27.35, DECK, 3.8, 7.3, 2.9, "d5d6d1", top=MEMBRANE, bottom=False)


def roof(m):
    e = east(ROOF)
    m.cap([(WEST, main(WEST, ROOF)), (-2, main(-2, ROOF)), (e, -36), (e, NORTH), (WEST, NORTH)], ROOF, GRAVEL)
    # Broad middle deck, long penthouse and its open plant court.
    mid = [(-15.7, -28.1), (-3.6, -31.7), (3, -31.7), (14, -20.5), (14, 9.4), (-15.7, 9.4)]
    m.prism(mid, ROOF, 131.9, "c7cbca", MEMBRANE if not m.detail else False)
    inner = [(-15.3, -27.8), (-3.6, -31.3), (2.8, -31.3), (13.6, -20.3), (13.6, 9), (-15.3, 9)]
    if m.detail:
        m.cap(inner, 130.95, MEMBRANE)
        m.sides(inner[::-1], 130.95, inner[::-1], 131.9, GRAVEL)
        for (a, b), (c, d) in zip(edges(mid), edges(inner)):
            m.quad((*a, 131.9), (*b, 131.9), (*d, 131.9), (*c, 131.9), FRAME)
    m.box(.4, -10.3, 130.9, 12.6, 17.1, 6.7, "cfd3d0", top="d6d9d5", bottom=False)
    m.box(-3.1, 3.85, 130.9, 5.6, 11.2, 6.7, "cfd3d0", top="d6d9d5", bottom=False)
    m.box(6.35, 3.85, 130.9, .7, 11.2, 6.7, "cfd3d0", bottom=False)
    m.box(2.85, 9.2, 130.9, 6.3, .5, 6.7, "cfd3d0", bottom=False)
    m.box(11.8, -8.5, 130.95, 1.5, 21, 1.45, STEEL, bottom=False)
    m.box(-8.4, -17.6, 130.95, 2.6, 5.2, 2.2, STEEL, bottom=False)
    if m.detail:
        m.box(3, 1, 130.95, 3.8, 3.6, 2, STEEL, bottom=False)
        m.box(3, 6, 130.95, 2.6, 2.6, 2.9, STEEL, bottom=False)
        for x, y in ((-8.2, -4), (-8.4, -10.5)):
            m.box(x, y, 130.95, 2.2, 2.2, 1.7, "a5adae", bottom=False)
        for i in range(9):
            m.box(11.8, -18+i*2.35, 132.4, 1.7, .16, .12, "bfc6c6", bottom=False)
        for i in range(4):
            m.box(.4, -16.5+i*4, 137.6, 11.4, .14, .13, "bfc5c3", bottom=False)


def crown(m):
    """Open plant deck and the higher court behind the raked glass."""
    zf = 133.6
    a0, a1 = south_at(bay_west(ROOF), ROOF), south_at(bay_west(142.1), 142.1)
    b0, b1 = (-.2, bay_north(ROOF), ROOF), (1.6, bay_north(142.4), 142.2)
    c0, c1 = bay_at(bay_north(ROOF), ROOF), bay_at(bay_north(142.4), 142.4)
    m.quad(b0, a0, a1, b1, BAND)
    m.quad(c0, b0, b1, c1, BAND)
    floor = [(-3.8, -36.3), (17.1, -42), (17.8, -21.6), (1.2, -21.6)]
    m.cap(floor, zf, "8f9798")
    # Inside faces and copings of the lower parapet.
    ia, ib, ic = (-2.8, -36.4), (1.95, -21.95), (17.4, -21.95)
    m.quad((*ia, zf), (*ib, zf), (*ib, 142.2), (*ia, 142.1), GRAVEL)
    m.quad((*ib, zf), (*ic, zf), (*ic, 142.4), (*ib, 142.2), GRAVEL)
    m.quad(a1, (*ia, 142.1), (*ib, 142.2), b1, FRAME)
    m.quad(b1, (*ib, 142.2), (*ic, 142.4), c1, FRAME)
    p, q = south_at(5.5, 143.7), south_at(5.5, 143.7, -.5)
    m.quad((*ia, zf), (*ia, 142.1), q, (q[0], q[1], zf), GRAVEL)
    m.quad(a1, p, q, (*ia, 142.1), FRAME)
    r, s = bay_at(-30.5, 144.4), bay_at(-30.5, 144.4, -.6)
    m.quad((*ic, zf), (s[0], s[1], zf), s, (*ic, 142.4), GRAVEL)
    m.quad(r, c1, (*ic, 142.4), s, FRAME)
    # Upper court. Walls meet the high glass along Broadway and Brickell.
    sw, nw = south_at(5.5, 149.4), (8.3, -30.5, 149.2)
    ne = bay_at(-30.5, 149.4)
    tip = south_at(east(152), 152)
    k = [(6.2, -39.2), (8.8, -31), (16.7, -31), (16.2, -42)]
    m.quad((nw[0], nw[1], zf), (sw[0], sw[1], zf), sw, nw, CUT)
    m.quad((ne[0], ne[1], zf), (nw[0], nw[1], zf), nw, ne, CUT)
    m.cap([k[0], k[3], k[2], k[1]], 142.9, GRAVEL)
    tops = [149.4, 149.2, 149.4, 151.8]
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        m.quad((*k[i], 142.8), (*k[j], 142.8), (*k[j], tops[j]), (*k[i], tops[i]), GRAVEL)
    rim = [sw, nw, ne, tip]
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        m.quad(rim[i], (*k[i], tops[i]), (*k[j], tops[j]), rim[j], FRAME)
    # Cooling towers with recessed fan openings.
    for x, y, dx, dy, turn in ((12.2, -26.4, 7.4, 5.3, 0), (1.9, -32.2, 4.3, 7.4, -.3)):
        m.box(x, y, zf, dx, dy, 7.9, "aeb5b4", turn, bottom=False)
        for i in (-1, 1):
            px, py = (x+i*1.85, y) if dx > dy else (x+i*.52, y+i*1.75)
            m.column(px, py, 141.5, 1.35, .35, STEEL, 14 if m.detail else 8, cap=DARK)
    if m.detail:
        m.box(11.8, -36.5, 142.95, 4.2, 2.6, 1.6, STEEL, .1, bottom=False)
        m.box(5.4, -26, zf, 1.6, 6.5, 6.4, STEEL, bottom=False)


def build(m):
    with_base = [(-21, -35), (12.2, -47), (22.6, -39.9), (22.6, 64.8), (-20.8, 64.8)]
    m.cap(with_base, .04, PAVE)
    street_level(m)
    podium(m)
    banded_walls(m)
    garage_side(m)
    broadway_bay(m)
    brickell_bay(m)
    corner(m)
    roof(m)
    crown(m)
