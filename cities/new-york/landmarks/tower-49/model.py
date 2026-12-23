"""Tower 49. Offset glass wings with a recessed connecting spine."""
from art import curtain, glass, metal, window

PLACE = dict(name="Tower 49", at=[-73.9770216, 40.7572304], angle=-29,
             group="building", view=[0, 0, 107, 17.45, 51, 72],
             detail=115, replace=[[0, 2, 15, 11]])

# Walk from the 48th Street face, using the lot point as origin.
OUTER = [(-15.6, -17.3), (8, -17.3), (14.3, -10.7), (14.3, -5),
         (9.9, -5), (9.9, 9.5), (22.1, 9.5), (22.1, 15.5),
         (16, 22.45), (-8.2, 22.45), (-14.5, 16.1), (-14.5, 9.6),
         (-10, 9.6), (-10, -4.6), (-22, -4.6), (-22, -11.1)]
SILVER = metal("b9cdd1")
FRAME = metal("72969d")


def entrance(m, wall):
    mid = wall.length / 2
    wall.box(mid, 4.85, 13, 3.4, .42, SILVER, 1.6)
    for dx in (-5.6, -2.8, 2.8, 5.6):
        m.column(*wall.xy(mid+dx, 2.6), 0, .27, 4.85, SILVER, 10, cap=False)
    for dx in (-4.2, 0, 4.2):
        wall.box(mid+dx, 0, 2.65, .45, 3.6, FRAME, .21)
        for side in (-1, 1):
            wall.panel(mid+dx+side*.62, .15, 1.12, 3.22, window("719593"), .49)
        if m.detail:
            m.light(*wall.xy(mid+dx, 1.8), 4.72, 4, "ffe2b8", True)


def build(m):
    for i, wall in enumerate(m.walls(OUTER)):
        w = wall.length
        core = i in (4, 12)
        tint = "295365" if core else ("397a81" if i % 2 else "326675")
        wall.panel(w/2, 0, w, 6, glass("254756"), 0)
        wall.panel(w/2, 6, w, 177, curtain(tint), 0)
        wall.panel(w/2, 183, w, 6.7, glass(tint), 0)
        if i in (0, 8):
            entrance(m, wall)
        if core:
            wall.panel(w/2, 91, w, 4.4, metal("aebec4"), .08)
        # Continuous edge beads frame the mirror planes at either scale.
        wall.panel(.09, 6, .18, 183.7, FRAME, .1)
        if m.detail:
            bays = round(w/1.55)
            for j in range(1, bays):
                wall.panel(w*j/bays, 0, .078, 189.7, FRAME, .145)
            for z in (5.9, 93.1, 182.9, 186.2, 189.5):
                wall.panel(w/2, z, w, .16, SILVER, .11)
            for z in (184.55, 187.9):
                wall.panel(w/2, z, w, .09, FRAME, .11)

    # The curtain rises around an open service yard above the last office.
    inner = [(-15.3, -16.65), (7.7, -16.65), (13.65, -10.4), (13.65, -5.65),
             (9.25, -5.65), (9.25, 10.15), (21.45, 10.15), (21.45, 15.25),
             (15.7, 21.8), (-7.9, 21.8), (-13.85, 15.8), (-13.85, 10.25),
             (-9.35, 10.25), (-9.35, -5.25), (-21.35, -5.25), (-21.35, -10.8)]
    m.cap(inner, 183, "858e94")
    m.sides(inner[::-1], 183, inner[::-1], 189.7, metal("94a3ad"))
    m.cap(OUTER, 189.7, SILVER, holes=[inner])
    m.box(2.7, 1.1, 183, 11.3, 27.1, 6.9, "adb6bf", top="d2cdc3", bottom=False)
    m.box(.3, 17, 183, 7.6, 3.4, 8.1, "bbc3c6", top="e2ded2", bottom=False)
    if m.detail:
        for x in (-2.72, 8.12):
            m.box(x, 1.1, 189.9, .44, 27.1, .35, SILVER, bottom=False)
        for x, y in [(-6.2, 9), (-6.2, 4), (-6.2, -1), (12, 14), (16, 14)]:
            m.box(x, y, 183, 3.3, 4, 3.6, FRAME, top=SILVER, bottom=False)
            m.column(x, y, 186.6, 1.35, .34, FRAME, 12, cap="374f57")
            m.column(x, y, 186.94, .36, .15, SILVER, 8)
