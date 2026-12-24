"""505 Montgomery Street. Local measurements in metres. See source.json.

The long walls face Sacramento and Commercial, the entrance faces Montgomery.
Elevations below are laser survey values, turned into heights by up().
"""
from art import glass, lit, metal, rectangle, window

PLACE = dict(name="505 Montgomery Street", at=[-122.40334161, 37.79397429], angle=9.15,
             group="building", order=90, view=[0, 0, 62, 17.55, 56, 72], detail=54,
             replace=[[[-19.5, -18.0], [19.5, -18.0], [19.5, 18.0], [-19.5, 18.0]]])

GROUND = 6.3
HX, HY = 19.4, 17.83            # wall plane, piers stand PROUD of it
PROUD = .25
BAY, PANE, FLOOR, TALL = 3.048, 1.52, 3.81, 2.45
LEDGE, SHELF, EAVE, DECK, BOX = 19.2, 79.2, 80.1, 103.9, 104.65
FOOT, TOP = (18.55, 16.85), (13.7, 12.4)
MAST = 124.3

STONE = "c4c8c8"
PIER = "d6d9d8"
TRIM = metal("e3e7e8")
PANEL = metal("dde2e4")
DARK = glass("34475a")
CROWN = glass("3b5268")
SHOP = glass("456570")
GRILLE = metal("4a5054")
ROOF = metal("bfc3c3")


def up(z):
    return z - GROUND


def occupied(face, column, floor):
    """A fixed scatter of rooms, the same at both levels of detail."""
    n = (face * 73856093) ^ (column * 19349663) ^ (floor * 83492791)
    n = (n ^ (n >> 13)) * 1274126177 & 0xffffffff
    return (n >> 16) % 100 < 15


def slab(w, s, z, width, h, out, back=0, tint=PIER, top=True):
    """A pilaster without the hidden faces against the wall."""
    m, a, b = w.model, s-width/2, s+width/2
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), tint)
    m.quad(w.pt(a, z, back), w.pt(a, z, out), w.pt(a, z+h, out), w.pt(a, z+h, back), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z, back), w.pt(b, z+h, back), w.pt(b, z+h, out), tint)
    if top:
        m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h, back), w.pt(a, z+h, back), tint)


def shaft(m, walls):
    for face, w in enumerate(walls):
        columns = 11 if face % 2 else 12
        middle = w.length/2
        for c in range(columns):
            s = middle+(c-(columns-1)/2)*BAY
            for f in range(16):
                z = 20.4+f*FLOOR
                if face == 3 and z < 24:      # behind the terrace next door
                    continue
                pane = window("34475a") if occupied(face, c, f) else DARK
                w.panel(s, up(z-TALL/2), PANE, TALL, pane, .04)
        for c in range(columns-1):
            s = middle+(c-(columns-2)/2)*BAY
            if m.detail:
                slab(w, s, up(LEDGE), BAY-PANE, 79.7-LEDGE, PROUD, -.35)
                # The stepped tops make the serrated line below the crown.
                slab(w, s, up(79.7), 1.06, .6, PROUD, -.35)
                slab(w, s, up(80.3), .56, .5, PROUD, -.35)
            else:
                w.panel(s, up(LEDGE), BAY-PANE, 80.6-LEDGE, PIER, PROUD)
        corner = middle-(columns-1)/2*BAY-PANE/2
        for s in (corner/2-.03, w.length-corner/2+.03):
            w.panel(s, up(LEDGE), corner+.06, SHELF-LEDGE, PIER, .06)


def grade(face, s):
    """Sacramento and Commercial climb about 1.4 m toward the west."""
    if face == 0:
        return 7.0-1.35*s/(2*HX)
    if face == 2:
        return 5.65+1.35*s/(2*HX)
    return 5.6


def street(m, walls):
    for face, w in enumerate(walls[:3]):
        middle = w.length/2
        bays = [-15.24, -9.144, -3.048, 3.048, 9.144, 15.24]
        if face == 1:
            bays = [-13.4, -7.62, 7.62, 13.4]
        for i, offset in enumerate(bays):
            s = middle+offset
            floor = grade(face, s)+.55
            width = 4.35 if face != 1 else 4.0
            tint = window("5c6f73") if (i+face) % 3 == 0 else SHOP
            w.panel(s, up(floor), width, 13.5-floor, SHOP, .05)
            # A few shopfronts stay on after dark, in the street-level pane only.
            w.panel(s, up(floor), width, 3.1, tint, .08)
            w.panel(s, up(15.35), 3.0, 2.9, GRILLE, .05)
            if m.detail:
                slab(w, s, up(floor+3.1), width, .75, .16, tint=metal("3e494d"))
                for k in (-1, 0, 1):
                    slab(w, s+k*width/4, up(floor), .09, 13.5-floor, .14, tint=metal("59656a"), top=False)
                for k in range(-3, 4):
                    slab(w, s+k*.42, up(15.35), .1, 2.9, .13, tint=TRIM, top=False)
        # Pilasters between the wide lower bays, with shaded lamps.
        if face == 1:
            posts = [-17.0, -10.55, -5.1, 5.1, 10.55, 17.0]
        else:
            posts = [-18.5, -12.19, -6.1, 0, 6.1, 12.19, 18.5]
        for p in posts:
            s = middle+p
            width = 1.5 if abs(p) < 17 else 1.7
            if abs(p) == 5.1:
                width = 1.0
            slab(w, s, up(4), width, LEDGE-4, .3)
            if m.detail:
                slab(w, s, up(LEDGE+.55), .8, 2.1, .42, tint=TRIM)
                slab(w, s, up(13.2), .44, 1.1, .75, .3, metal("747d80"))
                w.panel(s, up(14.32), .5, .1, lit("ffd49a"), .78)
    if m.detail:
        for z in (14.55, 14.95):
            for face, w in enumerate(walls[:3]):
                slab(w, w.length/2, up(z), w.length+.76, .16, .38, tint=TRIM)


def entrance(m):
    """The recessed porch on Montgomery, three window bays wide."""
    x = HX-2.6
    w = m.wall((x, -4.57), (x, 4.57))
    w.panel(4.57, up(5.7), 7.9, 7.9, SHOP, .05)
    w.panel(4.57, up(5.7), 3.4, 3.0, window("6a6a5e"), .09)
    if m.detail:
        for k in range(-3, 4):
            slab(w, 4.57+k*1.12, up(5.7), .11, 7.9, .16, tint=TRIM, top=False)
        slab(w, 4.57, up(8.8), 7.9, .3, .22, tint=TRIM)
        # Ribbed jambs and lintel around the opening.
        for a, b in (((HX-2.6, -4.57), (HX, -4.57)), ((HX, 4.57), (HX-2.6, 4.57))):
            jamb = m.wall(b, a)
            for k in range(5):
                slab(jamb, .3+k*.5, up(5.5), .2, 9.1, .1, tint=TRIM, top=False)
        front = m.wall((HX, -4.57), (HX, 4.57))
        for k in range(4):
            slab(front, 4.57, up(15.45+k*.75), 9.1, .3, .12+.05*k, tint=TRIM)


def crown(m):
    m.sides(rectangle(0, 0, 2*FOOT[0], 2*FOOT[1]), up(EAVE),
            rectangle(0, 0, 2*TOP[0], 2*TOP[1]), up(DECK), CROWN)
    rise = DECK-EAVE
    # (normal, foot, top, half length at foot and top, half width of the raised bay)
    sides = [((0, -1), FOOT[1], TOP[1], FOOT[0], TOP[0], 6.1),
             ((1, 0), FOOT[0], TOP[0], FOOT[1], TOP[1], 4.55),
             ((0, 1), FOOT[1], TOP[1], FOOT[0], TOP[0], 6.1),
             ((-1, 0), FOOT[0], TOP[0], FOOT[1], TOP[1], 4.55)]
    for face, ((nx, ny), r0, r1, l0, l1, half) in enumerate(sides):
        def at(s, z, out=0.):
            r = r0+(r1-r0)*(z-EAVE)/rise+out
            return (nx*r-ny*s, ny*r+nx*s, up(z))

        def flat(s, z, r):
            return (nx*r-ny*s, ny*r+nx*s, up(z))

        def strip(s, z0, z1, width, out):
            a, b = s-width/2, s+width/2
            m.quad(at(a, z0, out), at(b, z0, out), at(b, z1, out), at(a, z1, out), TRIM)
            m.quad(at(a, z0), at(a, z0, out), at(a, z1, out), at(a, z1), TRIM)
            m.quad(at(b, z0, out), at(b, z0), at(b, z1), at(b, z1, out), TRIM)

        def block(z0, z1, r, paint, inner=None, foot=None):
            """One storey of the raised bay, with its cheeks and its ledge."""
            back = r1-1 if inner is None else inner
            low = r if foot is None else foot
            m.quad(flat(-half, z0, low), flat(half, z0, low), flat(half, z1, r), flat(-half, z1, r), paint)
            m.quad(flat(-half, z0, back), flat(-half, z0, low), flat(-half, z1, r), flat(-half, z1, back), PANEL)
            m.quad(flat(half, z0, low), flat(half, z0, back), flat(half, z1, back), flat(half, z1, r), PANEL)
            # The ledge reaches past the fins and closes their tops.
            lip = r if paint is PANEL else r+.2
            m.quad(flat(-half, z1, lip), flat(half, z1, lip), flat(half, z1, back), flat(-half, z1, back), PANEL)
            if lip > r and m.detail:
                m.quad(flat(-half, z1-.22, lip), flat(half, z1-.22, lip), flat(half, z1, lip), flat(-half, z1, lip), PANEL)

        if face % 2:
            tiers = [(EAVE, 83.9, 18.7, 18.7), (83.9, 87.7, 17.85, 17.85), (87.7, 91.5, 17.1, 17.1),
                     (91.5, 95.3, 16.25, 16.25), (95.3, 99.1, 15.5, 15.5)]
            crest, front = 99.1, 15.05
        else:
            tiers = [(EAVE, 83.9, 17.3, 17.3), (83.9, 87.7, 16.45, 16.45), (87.7, 97.0, 13.75, 15.75)]
            crest, front = 97.0, 13.65
        for z0, z1, r, foot in tiers:
            block(z0, z1, r, CROWN, foot=foot)
            if m.detail:
                for k in range(-7 if half > 5 else -5, 8 if half > 5 else 6):
                    s = k*.762
                    a, b, o = s-.07, s+.07, .14
                    m.quad(flat(a, z0, foot+o), flat(b, z0, foot+o), flat(b, z1, r+o), flat(a, z1, r+o), TRIM)
                    m.quad(flat(a, z0, foot), flat(a, z0, foot+o), flat(a, z1, r+o), flat(a, z1, r), TRIM)
                    m.quad(flat(b, z0, foot+o), flat(b, z0, foot), flat(b, z1, r), flat(b, z1, r+o), TRIM)
        block(crest, BOX, front, PANEL, inner=front-2)
        m.quad(flat(half, DECK-1, front-2), flat(-half, DECK-1, front-2),
               flat(-half, BOX, front-2), flat(half, BOX, front-2), PANEL)

        # White ribs beside the raised bay, then slender fins across the glass.
        for side in (-1, 1):
            strip(side*(half+.3), EAVE, DECK, .55, .3)
        for floor in range(6):
            z0, z1 = EAVE+floor*rise/6+.55, EAVE+(floor+1)*rise/6-.75
            for k in range(3):
                for side in (-1, 1):
                    s = side*(half+1.75+k*2.286)
                    if occupied(face+4, k*2+(side > 0), floor) and abs(s)+1.1 < l0+(l1-l0)*(z1-EAVE)/rise:
                        m.quad(at(s-.72, z0, .04), at(s+.72, z0, .04), at(s+.72, z1, .04), at(s-.72, z1, .04),
                               window("3b5268"))
        if m.detail:
            k = 1
            while half+.6+k*.762 < l0-.3:
                s = half+.6+k*.762
                end = DECK if s < l1-.2 else EAVE+rise*(l0-s-.2)/(l0-l1)
                for side in (-1, 1):
                    strip(side*s, EAVE, end, .13, .15)
                k += 1
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        m.beam((sx*FOOT[0], sy*FOOT[1], up(EAVE)), (sx*TOP[0], sy*TOP[1], up(DECK)),
               .3, TRIM, 6 if m.detail else 4)


def roof(m):
    outer = rectangle(0, 0, 2*TOP[0], 2*TOP[1])
    inner = rectangle(0, 0, 2*TOP[0]-2.2, 2*TOP[1]-2.2)
    m.cap(outer, up(DECK), TRIM, [inner[::-1]])
    m.sides(inner[::-1], up(103), inner[::-1], up(DECK), PANEL)
    m.cap(inner, up(103), ROOF)
    # Raised platforms north and south, the penthouse, then the spire's plinths.
    m.box(0, 6.55, up(103), 19.7, 3.7, 1.5, PANEL, top=metal("d4d8d8"), bottom=False)
    m.box(0, -6.35, up(103), 19.7, 4.5, 1.5, PANEL, top=metal("d4d8d8"), bottom=False)
    m.box(0, 0, up(103), 12.1, 9.1, 4.5, PANEL, bottom=False)
    m.box(0, .1, up(107.5), 6, 6, 1.8, TRIM, bottom=False)
    n = 12 if m.detail else 8
    m.column(0, .1, up(109.3), 2.25, 2.1, TRIM, n)
    m.column(0, .1, up(111.4), 1.05, MAST-111.4, metal("cfd6d9"), 8)
    for z, r, h in ((MAST, .92, 1.3), (125.6, .68, 1.9), (127.5, .42, 1.6)):
        m.column(0, .1, up(z), r, h, TRIM, 8)
    m.column(0, .1, up(129.1), .13, 4.8, TRIM, 5, .05)
    if m.detail:
        # Upright wings give the spire its fluted outline.
        for x, y, w, d in ((0, .1, 2.6, .5), (0, .1, .5, 2.6)):
            m.box(x, y, up(111.4), w, d, 11.6 if w > d else 11.5, TRIM, bottom=False)
        for a in (.785398, -.785398):
            m.box(0, .1, up(111.4), 2.35, .26, 10.2 if a > 0 else 10.1, TRIM, a, bottom=False)
        # Low plant beside the penthouse. The exact units are estimated.
        for x, y, w, d, h in ((4.6, 2.6, 1.9, 2.1, 1.4), (4.3, -2.9, 2.1, 1.9, 1.9)):
            m.box(x, y, up(107.5), w, d, h, metal("9ba3a5"), bottom=False)
        m.box(7.9, 0, up(103), 1.2, 5.6, 1.1, metal("a8afb0"), bottom=False)
        m.box(-8, 2.6, up(103), 3.8, .7, 2.6, metal("c3c8c9"), bottom=False)


def build(m):
    plan = rectangle(0, 0, 2*HX, 2*HY)
    notch = [(-HX, -HY), (HX, -HY), (HX, -4.57), (HX-2.6, -4.57),
             (HX-2.6, 4.57), (HX, 4.57), (HX, HY), (-HX, HY)]
    m.sides(notch, up(3.3), notch, up(14.6), STONE)
    m.quad((HX-2.6, 4.57, up(14.6)), (HX, 4.57, up(14.6)),
           (HX, -4.57, up(14.6)), (HX-2.6, -4.57, up(14.6)), STONE)
    m.prism(plan, up(14.6), up(SHELF), STONE)
    m.prism(rectangle(0, 0, 37.9, 34.8), up(SHELF), up(EAVE), PIER)
    walls = m.walls(plan)
    for w in walls[:3]:
        slab(w, w.length/2, up(LEDGE-.15), w.length+.9, .6, .45, tint=TRIM)
    shaft(m, walls)
    street(m, walls)
    entrance(m)
    crown(m)
    roof(m)
