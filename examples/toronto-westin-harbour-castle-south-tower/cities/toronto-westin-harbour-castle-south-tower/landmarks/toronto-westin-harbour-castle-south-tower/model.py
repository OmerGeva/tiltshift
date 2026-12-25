"""Westin Harbour Castle, south tower, 1 Harbour Square, Toronto. Original interpretation.

The plan comes from the City of Toronto 3D Massing 2026 (record 2592), held
below as metres east and north of a survey corner and turned into the model's
frame. Negative Y faces Queens Quay. The podium shared with the north tower
belongs to the live map. Floor levels, facade relief and roof equipment are
estimates drawn by eye. Sign lettering is omitted.
"""
from math import cos, pi, radians, sin, tau
from zlib import crc32

from art import circle, edges, glass, metal, standing_seam, warm, window

ANGLE = 205.9
CENTRE = (81, 31.5)


def local(x, y):
    a = -radians(ANGLE)
    x, y = x-CENTRE[0], y-CENTRE[1]
    return (round(x*cos(a)-y*sin(a), 3), round(x*sin(a)+y*cos(a), 3))


# Counterclockwise from the west end of the lake front.
PLAN = [local(*p) for p in (
    (66.8, 21.8), (90.2, 13.6), (102.1, 19.4), (87.6, 49.4), (77.7, 44.5),
    (76.4, 47.2), (68.5, 43.2), (69.8, 40.6), (68.2, 39.9), (60.0, 35.9))]
CX, CY = local(76.4, 37.2)                 # the crown is off centre, to the north
OUTER, INNER = 14.4, 10.1


def inset(ring, d):
    """Move every edge of a counterclockwise ring inwards by d metres."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        u, v = (b[0]-a[0], b[1]-a[1]), (c[0]-b[0], c[1]-b[1])
        lu, lv = (u[0]**2+u[1]**2)**.5, (v[0]**2+v[1]**2)**.5
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((b[0]+(p[0]+q[0])*k, b[1]+(p[1]+q[1])*k))
    return out


PLACE = dict(name="Westin Harbour Castle South Tower", at=[-79.37519454, 43.64078345], angle=ANGLE,
             group="building", view=[0, 0, 58, 17.8, 60, -50], detail=60,
             anchor=[CX, CY, 119], replace=[PLAN],
             lot=dict(ground=inset(PLAN, -1), surface="plaza"))

ROOMS, RISE, FLOORS = 20.1, 2.75, 30       # first room floor above the podium
LOW = ROOMS-2*RISE                         # two more rows on the harbour front
HEAD = ROOMS+FLOORS*RISE                   # 102.6, top of the highest windows
PARAPET, DECK = 103.6, 103.05
DRUM, SILL, LINTEL, LEDGE, TOP = 104.9, 107.1, 110.1, 112.0, 117.6
SPANDREL = 1.18

CONCRETE, PANEL, JOINT, PIER = "b3aa9b", "bdb4a5", "948c80", "a39a8c"
ROOF, COPING = "57565a", "c4bcad"
BRONZE, SEAM, SOFFIT = metal("7d746b"), standing_seam("766d5c"), "47433f"
PANE, CURTAINED, FRAME = glass("40535f"), glass("8297a0"), metal("4c4a48")
ROOM = (window("5d7382"), warm("566d7e"))


def pane(face, bay, floor):
    """The same scattered rooms are occupied at either level of detail."""
    def mix(b):
        return crc32(f"{face}/{b}/{floor}".encode()) % 100
    k = mix(bay)
    if k < 21 and not (bay and mix(bay-1) < 21):       # no long glowing rows
        return ROOM[k % 2]
    return CURTAINED if k < 52 else None


def rooms(m, w, face, start, end, bays, low=0):
    """Ribbon windows between projecting precast spandrels."""
    mid, width, step = (start+end)/2, end-start, (end-start)/bays
    foot = ROOMS+low*RISE
    w.panel(mid, foot, width, HEAD-foot, PANE, 0)
    for i in range(low, FLOORS):
        z = ROOMS+i*RISE
        for j in range(bays):
            tint = pane(face, j, i)
            if tint:
                w.panel(start+(j+.5)*step, z+SPANDREL, step-.36, RISE-SPANDREL, tint, .04)
        if m.detail:
            a, b = start+.03, end-.03
            z1 = z+SPANDREL
            w.panel(mid, z, b-a, SPANDREL, PANEL, .42)
            m.quad(w.pt(a, z1, .42), w.pt(b, z1, .42), w.pt(b, z1), w.pt(a, z1), COPING)
            m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, .42), w.pt(a, z, .42), JOINT)
            for j in range(bays):
                w.panel(start+(j+.34)*step, z1, .09, RISE-SPANDREL, FRAME, .08)
        else:
            w.panel(mid, z, width, SPANDREL, PANEL, .1)
    for j in range(bays+1):
        s = min(max(start+j*step, start+.16), end-.16)
        if m.detail:
            w.box(s, foot, .3, .3, HEAD-foot, PIER, .15, top=False)
            w.panel(s, foot, .07, HEAD-foot, JOINT, .45)
        else:
            w.panel(s, foot, .3, HEAD-foot, PIER, .13)


def blank(m, w, start, end):
    """Plain precast, scored where the panels meet."""
    w.panel((start+end)/2, ROOMS, end-start, HEAD-ROOMS, CONCRETE, 0)
    if m.detail:
        for i in range(3, FLOORS, 3):
            w.panel((start+end)/2, ROOMS+i*RISE, end-start, .08, JOINT, .025)
        n = max(1, round((end-start)/2.8))
        for i in range(1, n):
            w.panel(start+(end-start)*i/n, ROOMS, .07, HEAD-ROOMS, JOINT, .03)


def slot(m, w, face, start, end):
    """A narrow stack of corridor windows beside the lift core."""
    mid, width = (start+end)/2, end-start
    w.panel(mid, ROOMS, width, HEAD-ROOMS, PANE, 0)
    for i in range(FLOORS):
        z = ROOMS+i*RISE
        if (i*17+face*5) % 11 == 0:
            w.panel(mid, z+.7, width-.2, RISE-.7, ROOM[1], .04)
        if m.detail:
            w.panel(mid, z, width, .7, PIER, .07)


def tower(m):
    walls = m.walls(PLAN)
    for w in walls:                        # plain shaft, mostly inside the podium
        foot = LOW if w is walls[1] else ROOMS
        w.panel(w.length/2, 0, w.length, foot, CONCRETE, 0)
        for z in (5.5, 11, 16.5) if m.detail else ():
            if z < foot:
                w.panel(w.length/2, z, w.length, .1, JOINT, .025)
        w.panel(w.length/2, HEAD, w.length, PARAPET-HEAD, PANEL, 0)
    south, east, bay, north, step, core, back, notch, west, park = walls
    rooms(m, south, 0, 0, south.length, 6)
    rooms(m, east, 1, 0, 12.1, 3, low=-2)
    east.panel((12.1+east.length)/2, LOW, east.length-12.1, ROOMS-LOW, CONCRETE, 0)
    blank(m, east, 12.1, east.length)
    blank(m, bay, 0, 8.1)
    rooms(m, bay, 2, 8.1, bay.length, 6)
    blank(m, north, 0, north.length-1.5)
    slot(m, north, 4, north.length-1.5, north.length)
    for w in (step, core, back, west):
        blank(m, w, 0, w.length)
    slot(m, notch, 5, 0, notch.length)
    rooms(m, park, 3, 0, park.length, 4)
    inner = inset(PLAN, .45)
    m.cap(PLAN, PARAPET, COPING, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, PANEL)
    m.cap(inner, DECK, ROOF)


def crown(m):
    n = 48 if m.detail else 24
    outer, neck, upper = (circle(CX, CY, r, n) for r in (OUTER, 12.6, INNER))
    m.sides(circle(CX, CY, 10.6, n), DECK, circle(CX, CY, 10.6, n), DRUM, SOFFIT)
    m.cap(neck[::-1], DRUM, SOFFIT)
    m.sides(neck, DRUM, outer, DRUM+.55, SOFFIT)
    m.sides(outer, DRUM+.55, outer, SILL, BRONZE)
    glazing = circle(CX, CY, OUTER-.12, n)
    m.sides(glazing, SILL, glazing, LINTEL, PANE)
    m.sides(outer, LINTEL, outer, LEDGE, BRONZE)
    # Restaurant bays: a few warm tables, never one continuous glowing ring.
    face = circle(CX, CY, OUTER-.07, 48)
    for i, (a, b) in enumerate(edges(face)):
        k = crc32(f"table {i}".encode()) % 23
        if k < 12:
            m.wall(a, b).panel(.94, SILL+.08, 1.66, LINTEL-SILL-.16,
                               ROOM[1] if k < 6 else CURTAINED, .02)
    m.cap(outer, LEDGE, "625e5a", holes=[upper[::-1]])
    m.sides(upper, LEDGE, upper, TOP, SEAM)
    lip = circle(CX, CY, INNER-.3, n)
    m.cap(upper, TOP, metal("8d8574"), holes=[lip[::-1]])
    m.sides(lip[::-1], TOP-.5, lip[::-1], TOP, SOFFIT)
    m.cap(lip, TOP-.5, ROOF)
    for i in range(24):                    # maintenance arms on the ring roof
        a = tau*(i+.5)/24
        x, y = CX+12.6*cos(a), CY+12.6*sin(a)
        if m.detail:
            m.box(x, y, LEDGE, 3.3, .42, .2, COPING, a, bottom=False)
            m.box(CX+12.6*cos(a+pi/24), CY+12.6*sin(a+pi/24), LEDGE, .7, 2.9, .1,
                  "a98f80", a+pi/24, bottom=False)
            m.wall(outer[2*i], outer[2*i+1]).panel(0, DRUM+.55, .12, LEDGE-DRUM-.55, FRAME, .03)
            m.wall(outer[2*i+1], outer[(2*i+2) % n]).panel(0, DRUM+.55, .12, LEDGE-DRUM-.55, FRAME, .03)
        else:
            m.quad(*[(CX+r*cos(t), CY+r*sin(t), LEDGE+.06) for r, t in
                     ((10.95, a-.019), (14.2, a-.015), (14.2, a+.015), (10.95, a+.019))], COPING)


def equipment(m):
    """Four air handlers and a slim mast, arranged by eye."""
    base = TOP-.5
    a = -radians(ANGLE)
    for east, north, w, d, h, tint in ((.4, 5.2, 2.6, 3.2, 2.0, "cfc8b8"), (5.7, .8, 2.7, 3.0, 1.9, "b9bfc1"),
                                       (-6.0, .2, 2.4, 3.2, 1.9, "cfc3ae"), (-2.7, -4.3, 2.5, 3.2, 1.9, "b3babd")):
        x, y = CX+east*cos(a)-north*sin(a), CY+east*sin(a)+north*cos(a)
        m.box(x, y, base, w, d, h, tint, a+radians(18), bottom=False)
        if m.detail:
            for s in (-.62, .62):
                m.column(x+s*cos(a+.314), y+s*sin(a+.314), base+h, .46, .12, "3f4144", 8)
    x, y = CX+(-7.2)*cos(a)+3.4*sin(a), CY+(-7.2)*sin(a)-3.4*cos(a)
    m.beam((x, y, base), (x, y, 125.4), .09, metal("a9adb0"), 4, r2=.045)
    m.box(x, y, 118.6, 2.3, .12, .12, metal("a9adb0"), a)
    for s in (-1.1, 1.1):
        m.box(x+s*cos(a), y+s*sin(a), 118.2, .32, .22, 2.2, "d9dbda", a)


def build(m):
    tower(m)
    crown(m)
    equipment(m)
