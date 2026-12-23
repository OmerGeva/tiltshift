"""Dual glass-and-granite tower with a cylindrical corner display, four-drum crown and broadcast mast."""
from math import cos, pi, radians, sin, tau
from art import (ashlar, brick, circle, clear_glass, curtain, curved_glass, display,
                 edges, floodlit, glass, leaf, lit, masonry, metal, rectangle, scale,
                 warm, washed, window)
from architecture import facade, mechanical

# Local axes: -X toward Broadway / Times Square, +X east toward Sixth Ave,
# -Y south toward West 42nd Street, +Y north toward West 43rd Street.
PLACE = dict(name="4 Times Square", at=[-73.9857691, 40.75601549], angle=-28.617,
             group="tower", order=88, detail=84, view=[9, -2, 158, 16.55, 54.0, 142],
             anchor=[9, -2, 340.7], replace=[[2.59, 1.76, 9, 9]])

XE = 36.92  # 8 cm inside One Bryant Park's west wall to avoid party-wall shimmer.
MX, MY = 9.36, -2.04


def arc(cx, cy, r, deg0, deg1, steps):
    return [(round(cx + r * cos(radians(deg0 + (deg1 - deg0) * i / steps)), 3),
             round(cy + r * sin(radians(deg0 + (deg1 - deg0) * i / steps)), 3))
            for i in range(steps + 1)]


def rounded_rect(x0, x1, y0, y1, r, n=5):
    return (arc(x1 - r, y0 + r, r, -90, 0, n) +
            arc(x1 - r, y1 - r, r, 0, 90, n) +
            arc(x0 + r, y1 - r, r, 90, 180, n) +
            arc(x0 + r, y0 + r, r, 180, 270, n))


def strip_ribs(m, pts, z_list, h, tint, out=0.14):
    for a, b in zip(pts, pts[1:]):
        w = m.wall(a, b)
        for z in z_list:
            w.panel(w.length * 0.5, z, w.length + 0.04, h, tint, out)


def build_podium_and_drum(m, steel, dark, charcoal, stone):
    # 1. Broadway & West 42nd Street curved glass podium (Z = -3.0 .. 39.4 m).
    sw_arc = arc(-13.29, -16.40, 13.78, 196.1, 263.8, 6 if m.detail else 4)
    west_podium = ([(-35.65, 14.55), (-26.52, -20.23)] + sw_arc[1:] +
                   [(7.80, -30.38), (7.80, -28.34), (0.0, -28.34), (0.0, 14.55)])
    # Three-storey retail flagship base (Z = -3.0 .. 11.4 m).
    m.prism(west_podium, -3.0, 11.4, curved_glass("486980"), cap=False)
    bway_edge = [(-35.65, 14.55), (-26.52, -20.23)] + sw_arc[1:] + [(7.80, -30.38)]
    strip_ribs(m, bway_edge, (-0.2, 3.8, 7.6), 0.34, charcoal, 0.14)
    strip_ribs(m, bway_edge, (11.05,), 0.55, steel, 0.24)
    if m.detail:
        for a, b in zip(bway_edge, bway_edge[1:]):
            w = m.wall(a, b)
            n = max(1, round(w.length / 4.6))
            for i in range(n):
                s = (i + 0.5) * w.length / n
                w.panel(s, 0.25, w.length / n * 0.76, 3.35, warm("6b8296"), 0.08)
                w.panel(s, 4.2, w.length / n * 0.76, 3.15,
                        warm("5d788f") if (i % 2 == 0) else glass("4f6e86"), 0.08)
            for i in range(n + 1):
                s = 0.12 + (w.length - 0.24) * i / n
                w.panel(s, -0.2, 0.22, 11.4, charcoal, 0.18)

    # Floors 4-10 Broadway & SW curved curtain wall (Z = 11.4 .. 39.4 m).
    m.prism(west_podium, 11.4, 39.4, curved_glass("456a82"), cap="8c99a1")
    rib_zs = [11.4 + 4.0 * k for k in range(1, 7)] if m.detail else [19.4, 27.4, 35.4]
    strip_ribs(m, bway_edge, rib_zs, 0.26, steel, 0.15)
    strip_ribs(m, bway_edge, (38.35, 39.05), 0.32, steel, 0.22)

    # Projecting Broadway LED sign housings (abstract color fields, no text or logos).
    bway = m.wall((-35.65, 14.55), (-26.52, -20.23))
    boards = [
        (7.4, 12.2, 11.8, 12.6, ("2f75b8", "46a4c4", "7ad2de")),
        (7.4, 25.8, 11.8, 11.8, ("d96652", "e89458", "f0c26b")),
        (22.2, 12.4, 14.4, 24.8, ("3b539e", "5882c8", "4fb6c6", "e07a68")),
    ]
    for s, z, wid, h, shades in boards:
        bway.box(s, z, wid, 0.56, h, charcoal, 0.42)
        step = (wid - 0.36) / len(shades)
        for k, col in enumerate(shades):
            u = s - (wid - 0.36) * 0.5 + (k + 0.5) * step
            bway.panel(u, z + 0.22, step - 0.04, h - 0.44, display(col), 0.74)
            if m.detail:
                bway.panel(u, z + h * (0.22 + 0.18 * (k % 3)), step - 0.18,
                           h * 0.11, display("fff1d4"), 0.80)

    # 10th-storey planted terrace along the curved Broadway/42nd setback (Z = 39.4 m).
    terrace_arc = arc(-13.29, -16.40, 12.25, 200, 260, 5)
    for (x0, y0), (x1, y1) in zip(terrace_arc, terrace_arc[1:]):
        mx, my = (x0 + x1) * 0.5, (y0 + y1) * 0.5
        m.box(mx, my, 39.4, 2.5, 2.5, 0.55, leaf("5c8248"), bottom=False)
        if m.detail:
            m.tree(mx, my, 39.95, 3.3)
    if m.detail:
        strip_ribs(m, sw_arc, (39.4,), 1.05, clear_glass("a7cdd9"), -0.12)

    # 2. North (West 43rd Street) stepped podium (Z = -3.0 .. 43.4 m).
    north_west_pod = [(-26.8, 13.5), (4.5, 13.5), (4.5, 29.75), (-26.8, 29.75)]
    m.prism(north_west_pod, -3.0, 11.4, charcoal, cap=False)
    facade(m, north_west_pod, 11.4, 43.4, curtain("394e61"), steel,
           bay=3.8, pier=0.22, floors=8, belt=0.28, cap="86939b")
    w43_glass = m.wall((4.5, 29.75), (-25.2, 29.75))
    w43_glass.panel(w43_glass.length * 0.5, 42.75, w43_glass.length, 0.45,
                    washed("5ea6ff"), 0.18)
    for k in range(5):
        w43_glass.panel(3.5 + k * 5.6, 0.3, 4.2, 7.6, warm("5d758b"), 0.10)

    north_east_pod = [(4.5, 7.85), (XE, 7.85), (XE, 29.75), (4.5, 29.75)]
    m.prism(north_east_pod, -3.0, 43.4, stone, cap="9c9b95")
    w43_stone = m.wall((XE, 29.75), (4.5, 29.75))
    # 43rd Street secondary granite lobby entrance & upper masonry bays.
    w43_stone.panel(16.0, 0.2, 9.6, 9.2, "2f363e", 0.07)
    w43_stone.panel(16.0, 0.4, 8.8, 8.4, warm("6b8194"), 0.11)
    w43_stone.box(16.0, 9.4, 10.6, 0.85, 0.45, steel, 0.42)
    for b in range(5):
        u = 3.4 + b * 6.3
        w43_stone.panel(u, 12.6, 3.8, 28.4, curtain("496477"), 0.06)
        if m.detail:
            w43_stone.panel(u, 12.6, 0.11, 28.4, steel, 0.12)
    if m.detail:
        for fl in range(1, 7):
            w43_stone.panel(w43_stone.length * 0.5, 12.6 + fl * 4.05 - 0.65,
                            w43_stone.length - 1.2, 1.3, stone, 0.10)

    # East notch podium (Z = 43.4 .. 80.7 m, CityGML Face 19).
    east_notch = [(28.0, 7.85), (XE, 7.85), (XE, 16.75), (28.0, 16.75)]
    facade(m, east_notch, 43.4, 80.7, curtain("456275"), steel,
           bay=3.6, pier=0.22, floors=9, belt=0.28, cap="8f9ba1")

    # 3. Northwest Cylindrical MarketSite Drum (Z = -3.0 .. 47.4 m, CityGML Face 29).
    dcx, dcy, dr = -28.25, 20.65, 9.18
    n_drum = 16 if m.detail else 10
    drum_ring = circle(dcx, dcy, dr, n_drum)
    # 3-storey glazed broadcast studio at the base of the drum.
    m.prism(drum_ring, -3.0, 11.4, curved_glass("3f6884"), cap=False)
    studio_arc = arc(dcx, dcy, dr, 72, 242, 10 if m.detail else 6)
    strip_ribs(m, studio_arc, (-0.1, 3.8, 7.6), 0.30, charcoal, 0.12)
    if m.detail:
        # Interior studio monitor glow visible behind the street-level curved glass.
        inner_arc = arc(dcx, dcy, dr - 0.04, 88, 226, 7)
        strip_ribs(m, inner_arc, (1.1, 4.7), 2.1, warm("5f82a3"), 0.08)
        for deg in range(78, 241, 23):
            a = radians(deg)
            m.box(dcx + (dr + 0.11) * cos(a), dcy + (dr + 0.11) * sin(a),
                  -0.1, 0.24, 0.18, 11.4, steel, a)

    # Dark fascia band (Z = 11.4 .. 15.0 m) & upper drum body (Z = 15.0 .. 47.4 m).
    m.prism(drum_ring, 11.4, 15.0, metal("1d2635"), cap=False)
    m.prism(drum_ring, 15.0, 46.0, metal("233042"), cap=False)
    m.prism(drum_ring, 46.0, 47.4, steel, cap="8f9ea7")

    # Giant curved LED display (Z = 15.2 .. 45.8 m) standing 0.34 m proud on catwalk frame.
    n_scr = 12 if m.detail else 8
    scr_arc = arc(dcx, dcy, dr + 0.34, 74, 236, n_scr)
    back_arc = arc(dcx, dcy, dr + 0.06, 74, 236, n_scr)
    # Smooth cerulean-to-cyan abstract display bands (no lettering or trademarks).
    palette = ("1d4ca6", "2462c2", "2e7dd4", "3d9be0", "55b8ea",
               "3994dc", "2768c4", "1f51ad", "2970ca", "42a3e3",
               "62c3ee", "3c98dd")
    m.quad((*back_arc[0], 15.0), (*scr_arc[0], 15.0),
           (*scr_arc[0], 45.9), (*back_arc[0], 45.9), charcoal)
    m.quad((*scr_arc[-1], 15.0), (*back_arc[-1], 15.0),
           (*back_arc[-1], 45.9), (*scr_arc[-1], 45.9), charcoal)
    for i, (a, b) in enumerate(zip(scr_arc, scr_arc[1:])):
        w = m.wall(a, b)
        c_lo = palette[i % len(palette)]
        c_hi = palette[(i + 2) % len(palette)]
        w.panel(w.length * 0.5, 15.2, w.length + 0.02, 15.2, display(c_lo), 0.02)
        w.panel(w.length * 0.5, 30.4, w.length + 0.02, 15.3, display(c_hi), 0.02)
        if m.detail and i % 3 == 1:
            w.panel(w.length * 0.5, 19.6 + (i % 4) * 1.4, w.length * 0.86,
                    1.35, display("b9ecff"), 0.06)

    # Five rows of six square office windows puncturing the curved LED display.
    win_cols = [90 + 25.5 * c for c in range(6)]
    win_rows = (23.6, 27.8, 32.0, 36.2, 40.4)
    for c_idx, deg in enumerate(win_cols):
        if not m.detail and c_idx % 2 == 1:
            continue
        ang = radians(deg)
        wx = dcx + (dr + 0.42) * cos(ang)
        wy = dcy + (dr + 0.42) * sin(ang)
        tangent = Wall_at(m, wx, wy, ang + pi * 0.5)
        for r_idx, wz in enumerate(win_rows):
            if not m.detail and r_idx % 2 == 1:
                continue
            lit_room = (c_idx * 5 + r_idx * 3) % 7 in (1, 4)
            pane = window("5c7d99") if lit_room else glass("203245")
            tangent.panel(0, wz, 1.82, 2.05, metal("17202c"), 0.0)
            tangent.panel(0, wz + 0.16, 1.46, 1.72, pane, 0.05)

    # Luminous blue crown band around the top of the drum.
    crown_arc = arc(dcx, dcy, dr + 0.16, 72, 238, 10)
    strip_ribs(m, crown_arc, (46.35,), 0.52, washed("62adff"), 0.08)


def Wall_at(m, x, y, angle_rad):
    dx, dy = cos(angle_rad), sin(angle_rad)
    return m.wall((x - dx * 0.5, y - dy * 0.5), (x + dx * 0.5, y + dy * 0.5))


def build_masonry_shoulder(m, stone, stone_joint, steel):
    # Southeast Granite Masonry Shoulder (Z = -3.0 .. 158.3 m, CityGML Face 16).
    plan = [(0.0, -28.34), (XE, -28.34), (XE, 7.85), (0.0, 7.85)]
    m.prism(plan, -3.0, 158.3, stone, cap="9d9c96")

    south = m.wall((0.0, -28.34), (XE, -28.34))
    east = m.wall((XE, -28.34), (XE, 7.85))

    # 1. 151 West 42nd Street monumental recessed glass entrance portal (Z = 0 .. 14.8 m).
    # Centered at s = 18.6 m along the 42nd Street granite frontage.
    ps = 18.6
    south.panel(ps, -0.2, 13.8, 14.6, "2b323a", 0.06)
    south.panel(ps, 0.2, 13.0, 3.7, warm("7c8f9e"), 0.10)
    south.panel(ps, 3.9, 13.0, 10.1, glass("58758c"), 0.10)
    # Projecting brushed-steel lintel beam at Z = 14.4 m and ground vestibule canopy.
    south.box(ps, 14.35, 15.4, 1.05, 0.58, steel, 0.52)
    south.box(ps, 3.55, 9.8, 1.35, 0.34, steel, 0.68)
    for dx in (-2.6, 2.6):
        m.light(*south.xy(ps + dx, 0.9), 3.1, 3.2, "ffc987", True)
    if m.detail:
        for k in range(-2, 3):
            south.panel(ps + k * 2.18, 0.2, 0.11, 13.8, metal("3c454e"), 0.15)
        for z_bar in (3.85, 7.25, 10.65):
            south.panel(ps, z_bar, 13.0, 0.10, metal("89969e"), 0.15)
        # Flanking street-level granite base band & west/east retail/service bays.
        south.panel(4.6, 0.25, 6.2, 7.4, warm("5f788c"), 0.08)
        south.panel(4.6, 8.2, 6.2, 5.4, glass("4d687d"), 0.08)
        # Terracotta-framed annex bay at the east edge adjoining Sondheim Theatre.
        south.box(34.6, -0.2, 4.4, 0.36, 15.0, brick("a55a46"), 0.18)
        south.panel(34.6, 5.2, 3.3, 8.6, metal("30373f"), 0.38)
        south.panel(34.6, 0.2, 3.1, 4.5, warm("5c4f47"), 0.22)

    # Ground/podium base belt course across South and East granite walls.
    for w in (south, east):
        w.box(w.length * 0.5, 15.15, w.length + 0.16, 0.36, 0.48, stone_joint, 0.18)

    # 2. Punched double-window granite grid (Z = 16.0 .. 138.0 m, 30 office floors).
    # Six 3.85 m window columns per face with thin silver center mullions, crossed
    # by granite spandrels so night lighting appears strictly inside window openings.
    for face_idx, w in enumerate((south, east)):
        n_bays = 6
        margin = 1.4
        span = (w.length - 2 * margin) / n_bays
        for b in range(n_bays):
            u = margin + (b + 0.5) * span
            w.panel(u, 16.0, 3.86, 121.6, curtain("4a687c"), 0.055)
            if m.detail:
                # Signature thin silver center mullion dividing each granite window bay.
                w.panel(u, 16.0, 0.12, 121.6, steel, 0.13)
        if m.detail:
            # Raised vertical granite piers between window bays.
            for b in range(n_bays + 1):
                p_u = 0.65 + (w.length - 1.3) * b / n_bays
                w.panel(p_u, 15.6, 1.35 if b in (0, n_bays) else 1.75,
                        142.4, stone, 0.14)
            # Horizontal ashlar spandrel bands across all 30 stories.
            pitch = 121.6 / 30.0
            for fl in range(1, 30):
                z_sp = 16.0 + fl * pitch - 0.68
                w.panel(w.length * 0.5, z_sp, w.length - 0.4, 1.36, stone, 0.10)
                if fl % 6 == 0:
                    w.panel(w.length * 0.5, z_sp + 0.62, w.length, 0.16, stone_joint, 0.16)

        # 3. Top 4-storey double-height colonnade crown of the granite shoulder (Z = 138.0 .. 158.3 m).
        w.box(w.length * 0.5, 137.8, w.length + 0.24, 0.42, 0.65, stone_joint, 0.21)
        n_col = 12
        c_span = (w.length - 2.2) / n_col
        for c in range(n_col):
            cu = 1.1 + (c + 0.5) * c_span
            w.panel(cu, 138.6, c_span * 0.62, 16.4, curtain("466377"), 0.06)
            if m.detail and c > 0:
                w.box(1.1 + c * c_span, 138.4, 0.78, 0.46, 17.2, stone, 0.22)
        w.box(w.length * 0.5, 155.4, w.length + 0.22, 0.38, 2.9, stone, 0.19)
        w.box(w.length * 0.5, 157.85, w.length + 0.42, 0.58, 0.52, stone_joint, 0.29)

    # Planted setback terrace atop the 158.3 m granite shoulder (visible from South & West).
    for k in range(5):
        tx = 4.2 + k * 6.8
        m.box(tx, -26.4, 158.3, 4.6, 2.2, 0.55, leaf("627f48"), bottom=False)
        if m.detail and k % 2 == 0:
            m.tree(tx, -26.3, 158.85, 2.9)


def build_tower_shaft(m, steel, dark, silver_glass):
    # 1. Stepped North/West mid-rise tiers (CityGML Faces 18 & 15).
    # Tier A: Z = 39.4 .. 76.0 m (projects to X = -25.3 on Broadway and Y = 27.6 on 43rd).
    tier_a = [(-25.3, -2.6), (23.6, -2.6), (23.6, 27.6), (-25.3, 27.6)]
    facade(m, tier_a, 39.4, 76.0, curtain("364a5b"), dark,
           bay=2.6, pier=0.18, floors=9, belt=0.28, rail=steel, cap="7f8c94")

    # Tier B: Z = 43.4 .. 116.3 m (bright reflective blue-teal on Broadway/east, dark bronze on north).
    tier_b = [(-20.4, -11.7), (28.5, -11.7), (28.5, 24.2), (-20.4, 24.2)]
    facade(m, tier_b, 43.4, 116.3, curtain("4b758d"), steel,
           bay=2.8, pier=0.18, floors=18, belt=0.26, cap="86949c")
    north_b = m.wall((28.5, 24.2), (-20.4, 24.2))
    north_b.panel(29.8, 43.4, 38.2, 72.9, curtain("344655"), 0.05)
    if m.detail:
        for k in range(15):
            north_b.panel(12.0 + k * 2.5, 43.4, 0.18, 72.9, dark, 0.16)
        # Signature projecting triangular steel outrigger fins at the Z = 116.3 m Broadway setback.
        west_b = m.wall((-20.4, 24.2), (-20.4, -11.7))
        for k in range(7):
            u = 2.6 + k * (west_b.length - 5.2) / 6
            m.beam(west_b.pt(u, 113.6, 0.16), west_b.pt(u, 116.8, 1.05), 0.15, steel, 4)
            m.beam(west_b.pt(u, 116.2, 0.16), west_b.pt(u, 116.8, 1.05), 0.13, steel, 4)

    # 2. Main Tower Shaft with continuous curved Southwest glass corner (Z = 39.4 .. 197.5 m, Face 17).
    # X = [-15.86, 34.45], Y = [-24.43, 20.65], SW corner arc center (-6.94, -15.51), R = 8.92 m.
    sw_corner = arc(-6.94, -15.51, 8.92, 180, 270, 6 if m.detail else 4)
    shaft = sw_corner + [(34.45, -24.43), (34.45, 20.65), (-15.86, 20.65)]

    # Build lower shaft (39.4 .. 191.5 m) with curved reflective blue-teal glass on SW/West/South/East
    # and two-tone dark charcoal + silver-blue curtain wall on North (matching 43rd St views).
    m.prism(shaft, 39.4, 191.5, curved_glass("4e7890"), cap=False)

    # Continuous horizontal aluminum spandrel arcs wrapping the soaring curved SW glass corner.
    sw_wrap = [(-15.86, 20.65)] + sw_corner + [(0.1, -24.43)]
    low_ribs = [39.4 + 8.0 * k for k in range(1, 15)] if m.detail else [63.4, 95.4, 127.4]
    hi_ribs = [159.5 + 4.0 * k for k in range(8)] if m.detail else [167.5, 179.5]
    strip_ribs(m, sw_wrap, low_ribs, 0.24, steel, 0.12)
    strip_ribs(m, shaft + [shaft[0]], hi_ribs, 0.24, steel, 0.12)

    # North elevation (Y = 20.65) two-tone treatment above Z = 116.3 m:
    # east quarter bright silver-blue glass, central/west three-quarters dark bronze-charcoal with fins.
    north_w = m.wall((34.45, 20.65), (-15.86, 20.65))
    north_w.panel(6.8, 116.3, 13.6, 75.2, silver_glass, 0.05)
    north_w.panel(31.9, 116.3, 36.6, 75.2, curtain("31404d"), 0.06)
    if m.detail:
        for k in range(15):
            north_w.panel(14.2 + k * 2.5, 116.3, 0.18, 75.2, dark, 0.16)
        # Four double-height dark mechanical intake bays at top of dark north curtain wall.
        for k in range(4):
            north_w.panel(19.2 + k * 7.4, 183.2, 4.2, 7.6, metal("222b34"), 0.12)

    # South & East upper glass curtain wall above the 158.3 m granite setback (stories 37-47):
    # 7 structural silver vertical mullions + darker BIPV photovoltaic spandrel bands.
    south_hi = m.wall((-6.94, -24.43), (34.45, -24.43))
    east_hi = m.wall((34.45, -24.43), (34.45, 20.65))
    west_hi = m.wall((-15.86, 20.65), (-15.86, -15.51))
    for w, z0 in ((south_hi, 158.3), (east_hi, 158.3), (west_hi, 116.3)):
        n_b = 7
        for b in range(n_b + 1):
            if not m.detail and b not in (0, n_b):
                continue
            u = 0.15 + (w.length - 0.3) * b / n_b
            w.panel(u, z0, 0.24, 197.0 - z0, steel, 0.16)
        if m.detail and z0 > 150:
            # BIPV dark blue-slate photovoltaic spandrels on stories 37-43 of South & East faces.
            for fl in range(6):
                w.panel(w.length * 0.5, 165.8 + fl * 4.0, w.length - 0.5,
                        1.05, metal("283e4f"), 0.09)

    # 3. 48th-Storey Bright Silver Glass Band & Flared Cavetto Cornice (Z = 191.5 .. 197.5 m).
    m.prism(shaft, 191.5, 196.7, silver_glass, cap=False)
    strip_ribs(m, shaft + [shaft[0]], (191.35, 194.1), 0.26, steel, 0.18)
    cornice = scale(shaft, 1.018, MX, MY)
    m.prism(shaft, 196.7, 197.5, steel, cap="9aa7af", roof=cornice)


def build_crown_and_mast(m, steel, dark, charcoal, white_glow):
    # 1. Recessed warm-lit glass gallery at base of crown (Z = 197.5 .. 201.6 m).
    gallery = rounded_rect(-12.2, 31.1, -21.5, 17.4, 5.2, 3 if m.detail else 2)
    m.prism(gallery, 197.5, 201.6, curtain("5b7e94"), cap=False)
    if m.detail:
        for w in m.walls(gallery):
            if w.length > 8:
                w.panel(w.length * 0.5, 198.0, w.length * 0.82, 2.9, warm("728ea1"), 0.06)

    # 2. Four Curved Horizontally-Ribbed Metallic Corner Drums + Crown Core (Z = 201.6 .. 215.4 m, Face 22).
    n_arc = 5 if m.detail else 3
    drums = rounded_rect(-12.6, 31.5, -21.9, 17.7, 6.0, n_arc)
    pewter = metal("6a7680")
    m.prism(drums, 201.6, 215.4, pewter, cap="828e96", bottom=True)

    # Horizontal silver louver bands wrapping the four curved corner drums (subtle night rim wash).
    drum_ribs = [202.4 + 2.15 * k for k in range(6)] if m.detail else [204.4, 209.8]
    strip_ribs(m, drums + [drums[0]], drum_ribs, 0.25, steel, 0.12)
    strip_ribs(m, drums + [drums[0]], (215.02,), 0.42, washed("a6beca"), 0.18)

    # Curved silver roof pipe arches crowning the four rounded corner drums.
    if m.detail:
        for (cx, cy, a0, a1) in ((25.5, 11.7, 0, 90), (-6.6, 11.7, 90, 180),
                                 (-6.6, -15.9, 180, 270), (25.5, -15.9, 270, 360)):
            hoop = arc(cx, cy, 5.5, a0 + 12, a1 - 12, 3)
            for p, q in zip(hoop, hoop[1:]):
                m.beam((*p, 217.8), (*q, 217.8), 0.24, steel, 4)
            m.beam((*hoop[0], 215.4), (*hoop[0], 217.8), 0.24, steel, 4)
            m.beam((*hoop[-1], 215.4), (*hoop[-1], 217.8), 0.24, steel, 4)

    # 3. Four Cantilevered Blank Steel Sign-Truss Armatures on S, E, N, W (Z = 199.4 .. 219.2 m).
    # Surveyed 20.8 m projection bays from CityGML Face 22; strictly free of logos or lettering.
    sign_walls = [
        m.wall((-1.0, -21.9), (19.8, -21.9)),   # South (42nd St)
        m.wall((31.5, -12.5), (31.5, 8.3)),     # East (Bryant Park)
        m.wall((19.8, 17.7), (-1.0, 17.7)),     # North (43rd St)
        m.wall((-12.6, 8.3), (-12.6, -12.5)),   # West (Broadway)
    ]
    z_lo, z_hi = 199.5, 219.1
    sh = z_hi - z_lo
    for w in sign_walls:
        sw = w.length  # 20.8 m
        mid = sw * 0.5
        # Recessed lit mechanical windows on the crown wall behind the sign truss.
        for side in (1.4, sw - 1.4):
            w.panel(side, 202.8, 1.4, 10.6, window("638299"), 0.08)
        # Main cantilevered dark-charcoal sign truss frame standing 2.25 m proud of the drum wall.
        w.box(mid, z_lo, sw, 0.45, sh, charcoal, 2.15)
        w.panel(mid, z_lo + 0.35, sw - 0.7, sh - 0.7, metal("222a34"), 2.42)
        w.box(mid, z_hi - 0.38, sw + 0.2, 0.58, 0.38, steel, 2.18)
        w.box(mid, z_lo, sw + 0.2, 0.58, 0.38, dark, 2.18)
        # Restrained architectural rim wash along the upper catwalk hood (blank sign board, zero logos).
        w.panel(mid, z_hi - 0.72, sw - 0.8, 0.24, washed("89a5b8"), 2.50)
        # Horizontal catwalk louver bars & vertical truss posts across the blank sign matrix.
        n_rows = 7 if m.detail else 4
        for r in range(1, n_rows):
            rz = z_lo + sh * r / n_rows
            w.panel(mid, rz - 0.11, sw - 0.5, 0.22, metal("465462"), 2.47)
        if m.detail:
            for c in range(6):
                cu = 0.4 + (sw - 0.8) * c / 5
                w.panel(cu, z_lo + 0.2, 0.22, sh - 0.4, metal("42505d"), 2.49)
                for sz in (202.2, 215.0):
                    m.beam(w.pt(cu, sz, 0.05), w.pt(cu, sz, 2.15), 0.13, dark, 4)
        # Bright silver raking diagonal tie-struts anchoring top of sign frame back to penthouse.
        for u_tie in (1.4, mid - 3.5, mid + 3.5, sw - 1.4):
            m.beam(w.pt(u_tie, z_hi - 0.3, 2.15), w.pt(u_tie, 215.4, -2.2), 0.20, steel, 4)

    # 4. Central Mechanical Penthouse (Z = 215.4 .. 225.2 m, CityGML Face 0) & Three Cooling Units.
    mechanical(m, MX, MY, 215.4, 19.0, 19.2, 9.8, metal("6d7c86"), steel, vents=0)
    for cx, cy, cw, cd in ((-7.7, -6.1, 6.2, 6.6), (25.8, -6.3, 5.8, 6.4), (26.1, 2.1, 5.8, 6.4)):
        mechanical(m, cx, cy, 215.4, cw, cd, 3.8, metal("5a6872"), steel, vents=1 if m.detail else 0)

    # 5. 45-Degree White Steel X-Braced Portal Cage (Z = 225.2 .. 247.2 m, 809 ft architectural top, Face 1).
    cage = circle(MX, MY, 7.66, 4)
    z_c0, z_c1 = 225.2, 247.2
    m.edge(cage, z_c1, 0.42, white_glow, 4)
    m.edge(cage, 236.2, 0.24, white_glow, 4)
    for (p, q) in edges(cage):
        m.beam((*p, z_c0), (*p, z_c1), 0.42, white_glow, 4)
        m.beam((*p, z_c0 + 0.3), (*q, z_c1 - 0.3), 0.25, white_glow, 4)
        m.beam((*q, z_c0 + 0.3), (*p, z_c1 - 0.3), 0.25, white_glow, 4)
    if m.detail:
        m.beam((*cage[0], z_c1), (*cage[2], z_c1), 0.24, white_glow, 4)
        m.beam((*cage[1], z_c1), (*cage[3], z_c1), 0.24, white_glow, 4)
        m.column(MX - 4.4, MY - 4.1, 226.4, 1.15, 0.55, washed("eef3f5"), 8)
        m.column(MX - 2.1, MY - 2.2, 248.6, 1.05, 0.50, washed("eef3f5"), 8)

    # 6. Multi-Tiered Broadcast Mast (Z = 225.2 .. 340.7 m, CityGML Faces 2, 3, 12, 11, 10, 5).
    mast_steel = metal("4b5864")
    mast_glow = floodlit("78dea8")
    # Tier 1 & 2: 4-legged diamond lattice spine from 225.2 m through the white cage up to 275.1 m.
    tiers = [
        (225.2, 247.2, 2.30, 2.05, 4),
        (247.2, 260.0, 2.05, 1.80, 3),
        (260.5, 275.1, 1.65, 1.42, 3),
        (275.7, 289.6, 1.24, 1.08, 3),
    ]
    for za, zb, r0, r1, steps in tiers:
        dz = (zb - za) / steps
        for s in range(steps):
            a0, a1 = za + s * dz, za + (s + 1) * dz
            ra = r0 + (r1 - r0) * (s / steps)
            rb = r0 + (r1 - r0) * ((s + 1) / steps)
            lo, hi = circle(MX, MY, ra, 4), circle(MX, MY, rb, 4)
            for k in range(4):
                m.beam((*lo[k], a0), (*hi[k], a1), 0.24, mast_steel, 4)
                if m.detail or s % 2 == 0:
                    m.beam((*lo[k], a0), (*hi[(k + 1) % 4], a1), 0.13, mast_glow, 4)
                if m.detail:
                    m.beam((*lo[(k + 1) % 4], a0), (*hi[k], a1), 0.13, mast_steel, 4)
            m.edge(hi, a1, 0.15, mast_glow if s == steps - 1 else mast_steel, 4)

    # Central illuminated mast core up to 305.2 m (subtle night architectural glow).
    m.column(MX, MY, 225.2, 0.62, 80.0, mast_glow, 8, upper=0.48)

    # Six horizontal FM / Low-VHF dipole antenna rings (Z = 262 .. 274 m).
    if m.detail:
        for kz in range(6):
            fz = 262.2 + kz * 2.15
            m.edge(circle(MX, MY, 2.35, 8, pi / 8), fz, 0.08, white_glow, 4)
            for d in range(4):
                ang = d * pi * 0.5
                m.beam((MX, MY, fz), (MX + 2.35 * cos(ang), MY + 2.35 * sin(ang), fz),
                       0.07, steel, 4)

    # Three flared octagonal maintenance catwalk platforms (Z = 260.0, 289.6 and 304.6 m).
    for pz, pr, ph in ((259.9, 2.45, 0.65), (289.6, 2.70, 0.95), (304.6, 2.12, 0.72)):
        deck = circle(MX, MY, pr * 0.88, 8, pi / 8)
        rim = circle(MX, MY, pr, 8, pi / 8)
        m.prism(deck, pz, pz + ph * 0.45, dark, cap="6c7a86", bottom=True)
        m.edge(rim, pz + ph, 0.13, steel, 4)
        if m.detail:
            m.edge(deck, pz, 0.11, dark, 4)
            for p_lo, p_hi in zip(deck, rim):
                m.beam((*p_lo, pz), (*p_hi, pz + ph), 0.09, steel, 4)

    # Upper UHF panel spine between middle and top octagonal platforms (Z = 290.5 .. 304.6 m).
    for ang in (0, pi * 0.5, pi, pi * 1.5):
        px, py = MX + 0.92 * cos(ang), MY + 0.92 * sin(ang)
        m.beam((px, py, 290.5), (px, py, 304.6), 0.18, mast_glow, 4)
    if m.detail:
        for z_ring in (294.0, 297.5, 301.0):
            m.edge(circle(MX, MY, 1.02, 8, pi / 8), z_ring, 0.10, mast_steel, 4)

    # Smooth White Cylindrical UHF Radome (Z = 305.3 .. 328.8 m, CityGML Faces 10 & 5)
    # divided by a dark mid-collar and capped by an FAA beacon housing.
    radome_paint = floodlit("98ecc2")
    m.column(MX, MY, 305.3, 0.90, 11.2, radome_paint, 12, upper=0.84)
    m.column(MX, MY, 316.5, 0.87, 1.7, charcoal, 12, upper=0.85)
    m.column(MX, MY, 318.2, 0.83, 10.1, radome_paint, 12, upper=0.75)
    m.column(MX, MY, 328.3, 0.92, 0.75, lit("ff6a52"), 10, upper=0.68)

    # Top VHF Whip Antenna Spire (Z = 329.05 .. 340.7 m) & FAA Red Aviation Obstruction Beacons.
    m.column(MX, MY, 329.05, 0.32, 11.25, steel, 8, upper=0.14)
    m.column(MX, MY, 340.3, 0.20, 0.40, lit("ff5e47"), 8)
    if m.detail:
        for kz in range(6):
            wz = 330.6 + kz * 1.65
            span = 0.85 - kz * 0.07
            m.beam((MX - span, MY, wz), (MX + span, MY, wz), 0.055, steel, 4)
            m.beam((MX, MY - span, wz), (MX, MY + span, wz), 0.055, steel, 4)

    m.light(MX, MY, 290.6, 3.2, "ff664e", True)
    m.light(MX, MY, 328.9, 3.8, "ff664e", True)
    m.light(MX, MY, 340.7, 5.2, "ff6850", True)


def build(m):
    steel = metal("a7b5bd")
    dark = metal("4b5762")
    charcoal = metal("262f38")
    stone = ashlar("c7c5bf") if m.detail else masonry("c7c5bf")
    stone_joint = "9e9d97"
    silver_glass = curtain("7aa3b8")
    white_glow = floodlit("8ee8ba")

    build_podium_and_drum(m, steel, dark, charcoal, stone)
    build_masonry_shoulder(m, stone, stone_joint, steel)
    build_tower_shaft(m, steel, dark, silver_glass)
    build_crown_and_mast(m, steel, dark, charcoal, white_glow)
