"""Transamerica Pyramid. Local measurements in metres. See source.json."""
from math import cos, sin, pi
from art import ashlar, glass, metal, rectangle, scale, window

PLACE = {'name': 'Transamerica Pyramid',
 'at': [-122.40278269, 37.79520073],
 'angle': 99.179,
 'group': 'attraction',
 'order': 3,
 'view': [0, 0, 144.1, 16.71, 44, 18],
 'detail': 54,
 'replace': [[[30.51, -25.16], [30.46, -18.44], [24.53, -18.51], [24.38, 27.03], [-29.72, 27.03],
              [-30.51, -27.03], [24.56, -26.88], [24.55, -25.16]]]}


def build(m):
    stone = ashlar('e4d6bb')
    stone = ashlar('f1ebdc')
    for i in range(4):
        a = i * pi / 2

        def point(x, y, z):
            return (x * cos(a) - y * sin(a), x * sin(a) + y * cos(a), z)
        for j in range(6):
            for s in (-1, 1):
                m.beam(point(-20 + j * 8 + s * 4, -24, 0), point(-20 + j * 7.5, -22, 15), 0.95, stone)
    m.box(0, 0, -2, 22, 22, 17, glass('465763'))

    def square(z):
        w = 48 * (265 - z) / 250
        return rectangle(0, 0, w, w)
    m.prism(square(15), 15, 204, stone, roof=square(204))
    for i in range(46):
        z = 17 + i * 4
        if m.detail or i % 3 == 0:
            m.sides(scale(square(z), 1.009), z, scale(square(z + 1.65), 1.009), z + 1.65, window('496273'))
    for s in (-1, 1):
        m.box(0, s * 10, 107, 8, 8, 57, stone)
        m.box(0, s * 10, 164, 8, 8, 7, stone)
        m.box(0, s * 14.12, 160, 7, 0.25, 5, metal('879094'))
    m.prism(square(204), 204, 259, metal('dcdcd3'), roof=rectangle(0, 0, 0.9, 0.9))
    m.light(0, 0, 260, 10, 'ffdfbe', True)
