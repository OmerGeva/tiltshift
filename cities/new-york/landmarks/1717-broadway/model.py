"""Two turned glass hotel shafts and a finned plant screen over a Broadway podium.

Plan corners and roof levels follow the city's CityGML roof planes, moved
0.55 m west and 0.78 m north so the podium meets the surveyed footprint.
"""
from art import glass, glow, metal, warm, window

PLACE = dict(name="1717 Broadway", at=[-73.98269396, 40.76438586], angle=-28.660,
             group="tower", order=164, detail=84, view=[-1, 0, 112, 16.95, 55.0, -50],
             anchor=[-8, 4, 232], replace=[[-1.73, -0.67, 9, 9]])

# Surveyed levels above the sidewalk.
LOBBY, PODIUM, LOWER, UPPER, PLANT, SCREEN = 6.9, 27.2, 113.1, 208.4, 224.4, 231.9

SITE = [(-17.95, -15.21), (18.1, -15.23), (10.55, 14.96), (-11.6, 14.96),
        (-11.75, 9.7), (-17.6, 9.7)]
COURTYARD = [(-17.8, -3.4), (-12.35, -6.62), (-7.45, -8.72), (10.25, -8.92),
             (4.35, 14.96), (-11.6, 14.96), (-11.75, 9.7), (-17.6, 9.7)]
RESIDENCE = [(-17.8, -3.4), (-12.35, -6.62), (2.25, -6.72), (2.35, 14.96),
             (-11.6, 14.96), (-11.75, 9.7), (-17.6, 9.7)]
PENTHOUSE = [(-17.6, 2.85), (-6.65, -4.92), (1.15, 6.58), (-10.15, 14.28),
             (-11.72, 11.88), (-11.82, 9.4), (-13.6, 9.15)]

BRONZE = metal("6d5a4d")
DARK = metal("33475a")
LED = glow("5b78f0")


def shell(m, ring, starts, top, paint, deck, inset=.3, free=(), rim=LED):
    """Outer glass, a sunken roof and a parapet with thickness on the open edges."""
    for i, w in enumerate(m.walls(ring)):
        n = w.length
        z = starts[i] if isinstance(starts, (list, tuple)) else starts
        m.quad(w.pt(0, z), w.pt(n, z), w.pt(n, top), w.pt(0, top), paint)
        if i in free:
            m.quad(w.pt(n, deck, -inset), w.pt(0, deck, -inset),
                   w.pt(0, top, -inset), w.pt(n, top, -inset), metal("8fa3b0"))
            m.quad(w.pt(0, top), w.pt(n, top), w.pt(n, top, -inset),
                   w.pt(0, top, -inset), metal("a9b9c3"))
            w.panel(n/2, top-.22, n, .22, rim, .1)
    m.cap(ring, deck, "aaa79f")


def grid(m, ring, lows, z, top, floors, bay, tint):
    """Thin mullions and paired sill lines. Party walls start above the neighbours."""
    h = (top-z)/floors
    for w, low in zip(m.walls(ring), lows):
        if low is None:
            continue
        n = max(1, round(w.length/bay))
        for j in range(n+1):
            if m.detail or j in (0, n):
                w.panel(.07+(w.length-.14)*j/n, low, .14, top-low, tint, .09)
        if m.detail:
            for j in range(1, floors):
                if z+j*h > low+.5:
                    w.panel(w.length/2, z+j*h, w.length, .17, tint, .06)
                    w.panel(w.length/2, z+j*h+.72, w.length, .08, tint, .06)


def rooms(m, ring, lows, z, top, floors, bay, tint, share, skip=()):
    """Scattered occupied hotel rooms, one or two panes wide, at both scales."""
    h = (top-z)/floors
    for i, (w, low) in enumerate(zip(m.walls(ring), lows)):
        if low is None or w.length < 4:
            continue
        n = max(1, round(w.length/bay))
        step = (w.length-.14)/n
        for j in range(floors):
            if j in skip or z+j*h < low:
                continue
            for k in range(0, n-1, 2):
                key = (i*7919+j*104729+k*1299709+floors*31) % 1009
                key = key*key*37 % 997
                if key >= share*997:
                    continue
                wide = 2 if key % 3 else 1
                w.panel(.07+step*(k+wide/2), z+j*h+.8, step*wide, h-.8,
                        window(tint if key % 5 else "7d93a4"), .035)


def belt(m, ring, z, h, sides):
    for i, w in enumerate(m.walls(ring)):
        if i in sides:
            w.panel(w.length/2, z, w.length, h, BRONZE, .13)


def street(m):
    """Bronze columns, tall shopfronts and two glass canopies under the podium."""
    m.prism(SITE, -3.4, LOBBY, metal("4a4642"), cap=False)
    south, east = m.walls(SITE)[:2]
    for w, bays, lit_bays in ((south, 7, (2, 3, 6)), (east, 6, (0, 1, 4))):
        step = w.length/bays
        for j in range(bays):
            s = step*(j+.5)
            w.panel(s, .3, step-.7, 4.6,
                    warm("6b5f52") if j in lit_bays else glass("34404a"), .07)
            if m.detail:
                w.panel(s, 3.6, step-.7, .14, BRONZE, .12)
                for d in (-.17, .17):
                    w.panel(s+step*d, .3, .1, 4.6, BRONZE, .12)
                w.panel(s, 5.35, step-.7, .9, metal("5b4d43"), .08)
        for j in range(bays+1):
            x, y = w.xy(min(w.length-.45, max(.45, step*j)), .12)
            if m.detail:
                m.column(x, y, -3.4, .42, LOBBY+3.4, metal("9a8674"), 10, cap=False)
        w.panel(w.length/2, LOBBY-.35, w.length, .35, BRONZE, .2)
    for w, s, width in ((south, south.length*.40, 10.5), (east, east.length*.80, 6)):
        w.box(s, 4.75, width, 2.7, .2, metal("a7b6bd"), 1.5)
        if m.detail:
            for j in range(5):
                w.box(s+width*(j/4-.5)*.96, 4.95, .12, 2.7, .16, BRONZE, 1.5)
            m.light(*w.xy(s, 1.6), 4.5, 4.5, "ffc98a")


def penthouse(m):
    """An open screen of pale fins hides two cooling towers."""
    pale = metal("c3d2db")
    for i, w in enumerate(m.walls(PENTHOUSE)):
        n = w.length
        base = UPPER-1.1
        m.quad(w.pt(0, base), w.pt(n, base), w.pt(n, SCREEN-.9), w.pt(0, SCREEN-.9), pale)
        m.quad(w.pt(n, PLANT, -.25), w.pt(0, PLANT, -.25),
               w.pt(0, SCREEN-.9, -.25), w.pt(n, SCREEN-.9, -.25), metal("7d8b94"))
        m.quad(w.pt(0, SCREEN-.9), w.pt(n, SCREEN-.9),
               w.pt(n, SCREEN-.9, -.25), w.pt(0, SCREEN-.9, -.25), pale)
        for z in (213.9, 222.6):
            w.panel(n/2, z, n, .8, BRONZE, .07)
        count = max(1, round(n/1.5)) if m.detail else max(1, round(n/3.4))
        for j in range(count+1):
            w.box(.1+(n-.2)*j/count, base, .2, .42, SCREEN-base, metal("eef3f5"), .2)
    m.cap(PENTHOUSE, PLANT, "6d7478")
    turn = -.614
    for x, y in ((-10.9, 6.4), (-5.4, 2.5)):
        m.box(x, y, PLANT, 3.1, 6.0, 3.6, metal("9aa5aa"), turn, bottom=False)
        if m.detail:
            m.column(x, y, PLANT+3.6, 1.35, .7, metal("b9c2c5"), 14, cap="39434a")
            for a in (0, 1.571):
                m.box(x, y, PLANT+4.32, 2.4, .22, .06, metal("c9d0d2"), a, bottom=False)


def build(m):
    lobby_glass = glass("4a5f70")
    street(m)
    shell(m, SITE, LOBBY, PODIUM, lobby_glass, PODIUM-1.1, free=(0, 1))
    grid(m, SITE, [LOBBY, LOBBY, None, None, None, None], LOBBY, PODIUM-1, 5, 3.0, DARK)
    rooms(m, SITE, [LOBBY, LOBBY, None, None, None, None], LOBBY, PODIUM-1, 5, 3.0,
          "61707a", .3)
    south = m.walls(SITE)[0]
    for z in (11.3, 15.9, 20.6):
        south.panel(5.6, z, 10.4, 1.05, BRONZE, .14)

    # Dark stucco on the 54th Street party wall. Glass bay at the Broadway end.
    m.prism([(-17.8, -13.4), (-12.35, -13.4), (-12.35, -6.62), (-17.8, -3.4)],
            PODIUM-1.1, 30, "59636a", "8b8f8f")
    bay = [(5.65, 9.68), (10.1, 10.75), (9.05, 14.96), (4.35, 14.96)]
    m.prism(bay, PODIUM-1.1, 33.7, glass("587790"), "a6aaa8")
    grid(m, bay, [PODIUM, PODIUM, None, None], PODIUM, 33.7, 2, 2.2, DARK)

    # The Courtyard shaft follows Broadway. The Residence Inn above turns square
    # to 54th Street, leaving a wedge-shaped terrace.
    deck = LOWER-1.1
    shell(m, COURTYARD, [PODIUM-1.1]*4+[PODIUM]*4, LOWER, glass("52789a"), deck,
          free=(1, 2, 3))
    grid(m, COURTYARD, [30, PODIUM, PODIUM, PODIUM, 89.5, 89.5, 89.5, 105.5],
         PODIUM, LOWER-5.5, 26, 2.1, DARK)
    rooms(m, COURTYARD, [30, PODIUM, PODIUM, PODIUM, 89.5, None, 89.5, 105.5],
          PODIUM, LOWER-5.5, 26, 2.1, "708ba0", .24, skip=(0,))
    front = (0, 1, 2, 3)
    belt(m, COURTYARD, PODIUM+.4, 1.7, front)
    belt(m, COURTYARD, LOWER-5.7, 1.6, front)
    shell(m, RESIDENCE, [LOWER, deck, deck, LOWER, LOWER, LOWER, LOWER], UPPER,
          glass("6890ae"), UPPER-1.1, free=range(7))
    grid(m, RESIDENCE, [LOWER, LOWER, LOWER, LOWER, LOWER, LOWER, LOWER],
         LOWER, UPPER-5, 30, 1.85, metal("48647c"))
    rooms(m, RESIDENCE, [LOWER]*7, LOWER, UPPER-5, 30, 1.85, "7f9bb0", .24, skip=(0, 1))
    belt(m, RESIDENCE, LOWER+4.6, 1.6, range(7))
    belt(m, RESIDENCE, UPPER-5.2, 1.5, range(7))
    m.prism([(-17.6, 9.7), (-11.75, 9.7), (-11.6, 14.96), (-17.6, 14.96)],
            -3.4, 5.9, "6a7074", "8f918e")
    penthouse(m)
    if m.detail:
        for x, y, w, d in ((-1.2, -4.2, 2.2, 1.1), (-13.2, -3.2, 1.6, 1.2), (0.2, 12.2, 1.4, 2.2)):
            m.box(x, y, UPPER-1.1, w, d, 1.0, metal("8d989d"), bottom=False)
        for j in range(4):
            m.box(-7+j*4.2, -12.1, PODIUM-1.1, 1.5, 1.0, .8, "d3d1c8", bottom=False)
