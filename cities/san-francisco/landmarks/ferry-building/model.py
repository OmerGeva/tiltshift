"""Ferry Building. Local measurements in metres. See source.json."""
from math import cos, sin, pi
from art import ashlar, brass, glass, lit, metal, rectangle, window

PLACE = {'name': 'Ferry Building',
 'at': [-122.39346102, 37.79552757],
 'angle': 126.193,
 'group': 'attraction',
 'order': 6,
 'view': [0, 0, 33.0, 16.93, 54, 39],
 'detail': 54,
 'replace': [[[101.21, -28.9], [101.58, 10.08], [100.83, 10.08], [100.74, 19.91], [22.38, 19.85],
              [22.34, 28.9], [2.67, 28.2], [-22.71, 28.74], [-22.68, 19.86], [-101.12, 19.74],
              [-101.41, 18.85], [-101.41, -28.9]]]}


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    m.box(0, -4, -2, 202, 48, 18, stone)
    m.box(0, -4, 16, 203, 49, 1.2, trim)
    m.prism(rectangle(0, -5, 202, 26), 17.2, 23, metal('879491'), roof=rectangle(0, -5, 198, 3))
    for s in (-1, 1):
        for x in range(-96, 97, 6):
            m.box(x, -4 + s * 24.2, 2, 4.5, 0.6, 10, glass('455868'))
            if m.detail:
                m.box(x, -4 + s * 24.2, 13, 3, 0.6, 2, window('8aa2ab'))
    for z, w, h, c in [(0, 20, 23, stone), (23, 13, 28, stone), (51, 15, 2, trim), (53, 11, 10, stone), (63, 13, 1, trim)]:
        m.box(0, 16, z, w, w, h, c)
    for i in range(4):
        a = i * pi / 2
        x, y = (cos(a), sin(a))
        m.beam((6.5 * x, 16 + 6.5 * y, 44), (6.9 * x, 16 + 6.9 * y, 44), 4.6, lit('fff2cc'), 24)
        m.wire((7 * x, 16 + 7 * y, 44), (7 * x, 16 + 7 * y, 47), 0.21, '302f33')
        m.wire((7 * x, 16 + 7 * y, 44), (7 * x - 2 * y, 16 + 7 * y + 2 * x, 43), 0.23, '302f33')
        for v in (-3, 0, 3):
            m.box(x * 5.6 - y * v, 16 + y * 5.6 + x * v, 54, 2, 0.3, 7, glass('384448'), a + pi / 2)
    m.prism(rectangle(0, 16, 11, 11), 64, 73, metal('708279'), roof=rectangle(0, 16, 1, 1))
    m.column(0, 16, 73, 0.2, 4, brass('eac47d'))
