"""Sperry Rand Building. The avenue faces local west."""
from art import glass, metal, warm

PLACE = dict(name="1290 Avenue of the Americas", at=[-73.9788831, 40.7604723],
             angle=-29.1, group="tower", anchor=[-29, 0, 174], detail=110,
             view=[-17, 0, 85, 17.48, 42, 44], replace=[[2.1, .7, 9, 9]])

# Rectified roof patches, west to east. Each strip runs out from the core.
ROOFS = [(-60, 2, -15.5, 15.5, 172.8), (2, 9, -9, 9, 172.8),
         (2, 9, -15.5, -9, 62), (2, 9, 9, 15.5, 62), (9, 69, -15.5, 15.5, 62)]
for sign, end, lip, step in [(1, 57, -5, -39), (-1, 50, -5, -39)]:
    for x, r, a, b, z in [
        (-67, -54, 15.5, 30.4, 47), (-54, step, 22.7, 30.4, 47),
        (-54, end, 15.5, 19.5, 52), (-54, step if sign > 0 else lip, 19.5, 22.7, 52),
        (step if sign > 0 else lip, end, 19.5, 22.7, 44),
        (end, 69, 15.5, 22.7, 44), (step, lip, 22.7, 30.4, 34),
        (lip, end, 22.7, 26.6, 34), (lip, end, 26.6, 30.4, 25),
        (end, 69, 22.7, 30.4, 25)
    ]:
        ROOFS.append((x, r, a if sign > 0 else -b, b if sign > 0 else -a, z))

SASH = metal("d1c6b0")
BAND = "b3a996"
PANE = glass("38546a")
LOUVRE = "273442"


def elevations():
    # Split at adjoining roof edges, then join contiguous exposed runs.
    runs = {}
    for l, r, b, t, high in ROOFS:
        for axis, fixed, start, end, normal in [
            (0, b, l, r, -1), (0, t, l, r, 1), (1, l, b, t, -1), (1, r, b, t, 1)
        ]:
            cuts = {start, end}
            neighbors = []
            for x, y, u, v, z in ROOFS:
                if axis:
                    x, y, u, v = u, v, x, y
                if (u if normal == 1 else v) == fixed and x < end and y > start:
                    cuts.update((max(x, start), min(y, end)))
                    neighbors.append((x, y, z))
            points = sorted(cuts)
            for a, c in zip(points, points[1:]):
                low = next((z for x, y, z in neighbors if x <= a and c <= y), 0)
                if high > low:
                    runs.setdefault((axis, fixed, normal, low, high), []).append((a, c))
    for (axis, fixed, normal, low, high), intervals in runs.items():
        merged = []
        for a, c in sorted(intervals):
            if merged and merged[-1][1] == a:
                merged[-1][1] = c
            else:
                merged.append([a, c])
        for a, c in merged:
            if normal == (1 if not axis else -1):
                a, c = c, a
            yield ((fixed, a), (fixed, c), low, high) if axis else (
                (a, fixed), (c, fixed), low, high)


def facade(m, w, base, top, seed):
    length = w.length
    center = length / 2
    bays = max(1, round(length / 7.6))
    pitch = length / bays
    crown = top > 160
    office = 161 if crown else top
    w.panel(center, base, length, office-base, PANE, 0)
    if crown:
        w.panel(center, office, length, top-office, LOUVRE, 0)
        if m.detail:
            w.row(bays*6, office, top-office, .14, "66717a", out=.1)
    if base == 0:
        w.panel(center, 7.4, length, .9, SASH, .12)
        if m.detail:
            w.row(bays*5, 0, 7.4, .14, SASH, out=.16)
    for floor in range(41):
        z = 8.3 + floor*3.82
        if z < base-1 or z >= office:
            continue
        h = min(office-z, 3.82)
        if crown and floor == 23:
            w.panel(center, z, length, h, LOUVRE, .1)
            if m.detail:
                for j in range(6):
                    w.panel(center, z+j*.61, length, .12, "788082", .19)
            continue
        w.panel(center, max(base, z), length, min(1.46, h), BAND, .09)
        if m.detail:
            w.panel(center, max(base, z), length, .18, SASH, .14)
        if h < 3.5:
            continue
        for bay in range(bays):
            value = (seed*997 + floor*217 + bay*61 + floor*bay*13)**2 % 1009
            if value < 194:
                width = pitch * (.36 if value < 96 else .73)
                s = (bay+.5)*pitch + (.2*pitch if value < 96 else 0)
                w.panel(s, z+1.52, width, 2.18, warm("647983"), .055)
    w.panel(center, top-.48, length, .48, SASH, .22)
    for i in range(bays+1):
        width = .86 if 0 < i < bays else .49
        s = min(length-width/2, max(width/2, pitch*i))
        if m.detail:
            w.box(s, base, width, .47, top-base, SASH, .23)
        else:
            w.panel(s, base, width, top-base, SASH, .32)
    if m.detail:
        for i in range(bays):
            for j in range(1, 5):
                w.panel((i+j/5)*pitch, max(base, 8.3), .105,
                        office-max(base, 8.3), "9a9b91", .075)


def build(m):
    for l, r, b, t, z in ROOFS:
        m.cap([(l,b), (r,b), (r,t), (l,t)], z, "918e88")
    for seed, (a, b, base, top) in enumerate(elevations()):
        facade(m, m.wall(a, b), base, top, seed)

    # Entrance under the recessed centre of the west elevation.
    m.box(-63.4, 0, .08, 6.8, 30.8, .15, "d1c9bb")
    m.box(-62, 0, 6.6, 4.8, 28, .45, metal("aa9a81"))
    for y in (-10, -5, 0, 5, 10):
        m.box(-60.65, y, .23, 1.2, 3.8, 5.9, warm("8298a1"))
        if m.detail:
            for dy in (-1.8, 0, 1.8):
                m.box(-61.3, y+dy, .23, .16, .12, 5.9, SASH)
    # Plant room above the screened mechanical floor.
    m.box(-29.3, 0, 172.8, 21.4, 12.2, 1.4, "787970", top="c3bfb0")
    if m.detail:
        for x in (-53, -47, -12, -6):
            for y in (-6, 6):
                m.box(x, y, 172.8, 4, 5, .6, "575f63")
                m.column(x, y, 173.4, 1.65, .35, "323e48", 12)
    # Interpret the landscaped roof as a meadow with paved walks and pavilion.
    m.box(38, 0, 62, 55, 27, .2, "cec5ae")
    m.box(20, 0, 62.2, 18, 24, 4, glass("547582"), top="bcbdb4")
    m.box(20, 0, 66.2, 19, 25, .35, SASH)
    for y in (-7, 7):
        m.box(47, y, 62.2, 31, 10, .28, "849856")
        if m.detail:
            for i in range(7):
                m.column(34+i*4.4, y*1.45, 62.48, 1.55, 1.1+i%3*.4,
                         "557447" if i%2 else "69854a", 7, .85)
