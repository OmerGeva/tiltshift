"""55 Hawthorne Street, original geometry in metres.

Local -X faces Hawthorne Street, +X points northeast towards Second Street.
Eight office floors stand on a parking podium. See source.json for what was
measured and what was estimated.
"""
from zlib import crc32

from art import glass, metal, pavers, rectangle, warm, window
from details import shrub

PLACE = dict(
    name="55 Hawthorne Street", at=[-122.3984523, 37.7856493], angle=44.93,
    group="building", order=96, view=[0, -1, 20, 18.25, 54, 24], detail=52,
    replace=[[(-29.9, -13.9), (30.1, -13.9), (30.1, 11.3), (-4.1, 11.3), (-4.1, 15.2), (-27.0, 15.2),
              (-27.0, 11.3), (-29.9, 11.3)]],
)

W, E, S, N = -30.15, 30.35, -14.15, 11.6     # outer faces of the concrete frame
BASE, STOREY, FLOORS = 10.0, 3.72, 8
ROOF, PARAPET = 40.6, 41.7
SILL, HEAD = 1.05, 3.1                       # window opening within one storey
DECK, STRIP = 6.3, 7.5                       # parking deck and northwest podium
FACE, PANE = .16, .52                        # spandrels and glass behind the piers

FRAME, LIP, SHADE = "dcc196", "e8d2a9", "b99f78"
GREY, PALE, DARK = "a4a4a2", "b9b8b4", "3f3d3a"
ROOFING, BAR = "d9d7cf", metal("574a40")
TONES = [glass("4c5a5e"), glass("56666a"), glass("435157")]
ROOMS = [window("8a8068"), window("7f7c6c")]
BAYS = (7, 3, 7, 3)                          # southeast, northeast, northwest, Hawthorne


def inset(d):
    return [(W+d, S+d), (E-d, S+d), (E-d, N-d), (W+d, N-d)]


def hidden(face, s):
    """Parts of the frame covered by the service core or the end stair."""
    if face == 2:                            # northwest, s runs from east to west
        return -27.0 < E-s < -4.1
    return face == 1 and -3.1 < S+s < 3.0


def occupied(face, floor, half):
    """Stable, sparse late rooms, identical at both scales."""
    n = crc32(f"55/{face}/{floor}/{half}".encode())
    return (n >> 8) % 100 < 16, (n >> 20) % 3


def frame(m):
    """Continuous glass and mullions sit behind a stack of concrete bands."""
    m.prism(inset(PANE), BASE-.62, ROOF, TONES[0], ROOFING)
    outer, back = inset(FACE), inset(PANE)
    for f in range(FLOORS+1):
        z = BASE + f*STOREY
        low, high = z-(STOREY-HEAD), z+SILL if f < FLOORS else PARAPET
        m.sides(outer, low, outer, high, FRAME)
        m.cap(outer, high, LIP, [back[::-1]])
        if f == 0:
            m.cap(outer[::-1], low, DARK)
        elif m.detail:
            for a, b, c, d in zip(outer, outer[1:]+outer[:1], back[1:]+back[:1], back):
                m.quad((*d, low), (*c, low), (*b, low), (*a, low), SHADE)
        if m.detail and f < FLOORS:
            for w in m.walls(outer):
                w.box(w.length/2, high-.2, w.length, .2, .17, LIP, .02)
                w.panel(w.length/2, low+.02, w.length, .13, SHADE, .02)
    # A flush beam runs over the piers and screens the roof edge.
    rim = inset(0)
    m.sides(rim, PARAPET-.75, rim, PARAPET+.02, FRAME)
    m.cap(rim, PARAPET+.02, LIP, [back[::-1]])
    m.sides(back[::-1], ROOF, back[::-1], PARAPET+.02, SHADE)

    for face, (w, g, bays) in enumerate(zip(m.walls(rim), m.walls(back), BAYS)):
        step = w.length/bays
        foot = (DECK, DECK, STRIP, -2)[face]
        for k in range(bays+1):
            s = min(max(k*step, .55), w.length-.55)
            if not hidden(face, s):
                m.box(*w.xy(s, -.28), foot, 1.1, .56, PARAPET-.75-foot, FRAME,
                      w.angle, top=False, bottom=False)
        for b in range(bays):
            clear = step-1.1
            for h in range(2):
                s = (b+.5)*step + (h-.5)*clear/2
                if hidden(face, s):
                    continue
                for f in range(FLOORS):
                    on, tone = occupied(face, f, 2*b+h)
                    z = BASE + f*STOREY + SILL
                    if on:
                        g.panel(s-PANE, z, clear/2-.12, HEAD-SILL, ROOMS[tone & 1], .03)
                    elif m.detail and tone:
                        g.panel(s-PANE, z, clear/2, HEAD-SILL, TONES[tone], .03)
            if m.detail:
                for q in range(1, 6):
                    s = (b+.5)*step + (q/6-.5)*clear
                    if not hidden(face, s):
                        g.panel(s-PANE, BASE+SILL, .1, STOREY*(FLOORS-1)+HEAD-SILL, BAR, .07)
        if m.detail:
            for f in range(FLOORS):
                g.panel(g.length/2, BASE+f*STOREY+SILL+.62, g.length, .09, BAR, .065)


def core(m):
    """Lift and stair core on the northwest, rising through the penthouse."""
    m.prism([(-27.2, N-.3), (-3.95, N-.3), (-3.95, 15.4), (-27.2, 15.4)], -2, ROOF, FRAME, False)
    top = [(-23.4, 2.9), (-3.95, 2.9), (-3.95, 15.4), (-27.2, 15.4), (-27.2, 11.3), (-23.4, 11.3)]
    m.prism(top, ROOF, 45.85, "d9c39d", "cfccc2")
    m.box(-16.8, 13.5, 45.85, 8.4, 1.6, 1.1, "cdb995", bottom=False)
    front = m.wall(top[0], top[1])
    for s, width in ((3.2, 2.4), (9.2, 3.0), (15.2, 1.3)):
        front.panel(s, ROOF+.35, width, 2.5, "8d8c86" if width > 2 else "c7c4bb", .05)
    # Small open landings beside the street front.
    for f in range(FLOORS):
        z = BASE+f*STOREY
        m.box(-28.0, 13.4, z-.2, 1.6, 3.4, .22, FRAME)
        if m.detail:
            for h in (.5, 1.0):
                m.beam((-28.75, 11.7, z+h), (-28.75, 15.05, z+h), .035, BAR, 4)
            m.quad((-27.26, 14.0, z+.05), (-27.26, 12.9, z+.05), (-27.26, 12.9, z+2.2),
                   (-27.26, 14.0, z+2.2), "8b7a60")
    # Exit stair against the northeast end.
    m.prism([(E-.6, -3.2), (32.6, -3.2), (32.6, 3.1), (E-.6, 3.1)], -2, 43.45, FRAME, ROOFING)
    if m.detail:
        end = m.wall((32.6, -3.2), (32.6, 3.1))
        for f in range(FLOORS+1):
            end.panel(3.15, BASE+f*STOREY-.45, 6.3, .1, SHADE, .03)


def podium(m):
    """Set-back garage walls, the raised parking deck and its low parapets."""
    m.prism([(-28.6, S+1.5), (E-1.3, S+1.5), (E-1.3, N-1.3), (-28.6, N-1.3)], -2, BASE-.6, DARK, False)
    south, east, north = -19.55, 38.6, 3.45
    deck = [(W, south), (east, south), (east, north), (E-.5, north), (E-.5, S+1.6), (W, S+1.6)]
    m.prism(deck, -3, DECK, GREY, "85888a")
    m.prism([(-3.95, 9.8), (E, 9.8), (E, 13.45), (5, 13.0), (5, 15.0), (-3.95, 15.0)],
            -2, STRIP, PALE, "9b9b97")
    # Solid garage wall over the yard beside the end stair.
    m.box(E-.7, 6.5, -2, 1.3, 6.8, DECK+2, GREY, top=PALE, bottom=False)
    # Upstands around the deck. The tower closes its fourth side.
    for x, y, w, d in ((4.225, south+.14, 68.75, .28), (W+.14, -16.9, .28, 4.95),
                       (east-.14, -7.9, .28, 22.7), (34.5, north-.14, 7.7, .28)):
        m.box(x, y, DECK, w, d, 1.15, GREY, top=PALE, bottom=False)
    m.box(34.6, -1.7, DECK, 2.7, 6.6, 2.45, PALE, top="a7a6a1", bottom=False)
    if not m.detail:
        return
    for k in range(24):
        m.quad(*[(x, y, DECK+.03) for x, y in rectangle(-26+k*2.6, -17.1, .1, 4.3)], "d5d5cf")
    for k, paint in ((1, "d9dcdb"), (4, "46515a"), (5, "8b3f3a"), (9, "c9ccca"), (13, "53606b"),
                     (14, "e4e3dd"), (19, "3f454a")):
        x = -24.7+k*2.6
        m.box(x, -17.0, DECK+.25, 1.75, 4.1, .6, paint)
        m.box(x, -16.9, DECK+.85, 1.5, 2.2, .5, glass("3d4a50"), top=paint, bottom=False)
    street = m.wall((W, S), (W, south))
    street.panel(2.7, 3.1, 5.2, .1, "858583", .03)


def entrance(m):
    """Blank grey canopy panels span between the piers on Hawthorne Street."""
    x = W-.55
    for y, width in ((7.0, 7.7), (-1.3, 7.7), (-7.8, 3.9), (-11.8, 3.7)):
        m.box(x, y, 4.25, 1.15, width, 3.3, "9a9b9d", top="b2b1ad")
    # Lobby at the north bay, a shuttered bay, then the garage portal.
    back = m.wall((-28.6, 11.0), (-28.6, S+.6))
    back.panel(4.0, .1, 7.0, 3.9, warm("b9875a"), .06)
    m.box(-29.2, -1.3, -2, 1.0, 7.5, 6.3, "c2ad89", top=False, bottom=False)
    shut = m.wall((-29.7, 2.4), (-29.7, -5.0))
    shut.panel(3.7, .05, 5.2, 3.5, PALE, .05)
    for s in (17.5, 22.2):
        back.panel(s, .05, 3.8, 3.7, "2f3031", .06)
        back.panel(s, 3.3, 1.4, .16, warm("f0d6a5"), .1)
    # Garden wall in front of the open landings.
    m.box(W+.4, 13.4, -2, .5, 3.6, 9.5, PALE, bottom=False)
    m.light(-31.2, 7.0, 3.6, 7, "ffc890")
    if m.detail:
        m.box(W-.9, 7.0, 3.75, 2.2, 7.3, .18, "c8c7c2")
        for s in (.6, 2.2, 4.0, 5.8, 7.4):
            back.panel(s, .1, .1, 3.9, "e2dfd6", .1)
        back.panel(4.0, 2.55, 7.0, .1, "e2dfd6", .1)
        for k in range(1, 7):
            shut.panel(3.7, .05+k*.5, 5.2, .05, "8f8f8b", .07)
        for y in (3.0, -5.5):
            m.box(W-.12, y, 1.8, .2, .3, .5, warm("ffd9a0"))
        for k in range(18):
            m.box(-29.0, 10.4-k*.42, STRIP-.4, .12, .16, 2.3, "9b7048")
        door = m.wall((W+.15, 15.2), (W+.15, 11.6))
        door.panel(1.3, 0, 1.2, 2.4, "74777a", .05)


def terrace(m):
    """Raised roof deck, its umbrella and the visible plant."""
    z = ROOF
    deck = [(1.6, -6.6), (26.8, -6.6), (26.8, 3.4), (21.9, 3.4), (21.9, 10.3), (4.2, 10.3),
            (4.2, 2.6), (1.6, 2.6)]
    m.prism(deck, z, z+1.05, "b9b6ae", pavers("a7a49e"))
    m.quad(*[(x, y, z+1.09) for x, y in rectangle(13.6, 1.4, 6.6, 9.6)], pavers("bd8d80"))
    m.quad(*[(x, y, z+1.1) for x, y in rectangle(20.0, -3.8, 4.2, 2.4)], "6f9950")
    # Plant, duct runs and cooling units.
    unit, pale = metal("aeb3b2"), "cdcbc3"
    m.box(-.45, 3.0, z, 3.6, 7.0, 4.75, "d2bf9b", top="c5c2b8", bottom=False)
    m.box(2.8, 5.0, z, 2.8, 3.0, 4.4, pale, bottom=False)
    for x in (-22.0, -18.5, -15.6):
        m.box(x, -.9, z, 1.9, 3.6, 2.8, unit, top="4d5355", bottom=False)
    m.box(-14, -5.7, z, 16.5, 1.2, 1.1, unit, bottom=False)
    m.box(-4.3, -1.8, z, 1.3, 7.4, 1.5, unit, bottom=False)
    m.box(11.2, -6.0, z+1.05, 7.4, 1.6, .75, unit, bottom=False)
    m.box(-.2, -12.2, z, 4.0, 2.0, 2.1, pale, bottom=False)
    # Square canopy, set diagonally as in the survey.
    c = rectangle(12.7, 5.2, 3.3, 3.3, .72)
    top = (12.7, 5.2, z+3.75)
    for a, b in zip(c, c[1:]+c[:1]):
        m.tri((*a, z+3.2), (*b, z+3.2), top, "d8cdb8")
        m.tri((*b, z+3.18), (*a, z+3.18), top, "b8ad99")
    m.column(12.7, 5.2, z+1.05, .08, 2.6, BAR, 5, cap=False)
    m.light(12.7, 3.0, z+3.0, 5, "ffcf9a")
    if not m.detail:
        return
    edge = [(4.4, 10.1), (4.4, 2.9), (4.4, -6.3), (26.6, -6.3), (26.6, 3.2), (21.7, 3.2), (21.7, 10.1)]
    for h in (1.6, 2.1):
        m.rail([(x, y, z+h) for x, y in edge + edge[:1]], .035, metal("a9aeae"), 4)
    for x, y in ((7, 9.5), (10, 9.5), (18, 9.5), (20.9, 7), (25.8, 1), (25.8, -3), (5.2, -2)):
        m.box(x, y, z+1.05, 1.7, .7, .55, "4b4b49", bottom=False)
        shrub(m, x, y, z+1.85, .5, "628a4d", 6)
    for x, y, w, d in ((8.0, 6.2, 3.0, 1.0), (13.4, -1.4, 1.0, 3.2), (17.6, 4.6, 3.0, 1.0),
                       (8.2, -1.2, 1.0, 3.0), (17.8, 7.6, 2.6, .8)):
        m.box(x, y, z+1.7, w, d, .1, "8c8272")
        m.box(x, y, z+1.05, w*.6, d*.5, .65, "5b5a56", top=False, bottom=False)
        for side in (-1, 1):
            m.box(x+(side*.95 if d > w else 0), y+(0 if d > w else side*.95), z+1.05,
                  .5 if d > w else w*.8, d*.8 if d > w else .5, .45, "e8e6df", bottom=False)
    for x in (-22.0, -18.5, -15.6):
        for y in (-1.8, 0):
            m.column(x, y, z+2.8, .65, .22, "747b7c", 8)
    for x in (-9.5, -6.5):
        m.box(x, 1.6, z, 1.6, 1.3, 1.6, unit, bottom=False)


def build(m):
    podium(m)
    frame(m)
    core(m)
    entrance(m)
    terrace(m)
