"""Sutro Tower. Local measurements in metres. See source.json."""
from math import cos, sin, tau
from art import metal

PLACE = {'name': 'Sutro Tower',
 'at': [-122.45281498, 37.75520439],
 'angle': 29.947,
 'group': 'attraction',
 'order': 8,
 'view': [0, 0, 131.1, 16.58, 54, 24],
 'detail': 32,
 'replace': [[[16.44, 14.11], [24.19, 27.64], [22.2, 28.78], [13.8, 14.13], [-13.86, 14.29],
              [-22.27, 28.78], [-24.4, 27.55], [-16.71, 14.3], [-31.41, 14.39], [-31.43, 12.22],
              [-15.45, 12.13], [-1.31, -12.24], [-9.64, -26.76], [-7.64, -27.91], [0.02, -14.54],
              [4.03, -21.45], [7.99, -23.38], [1.43, -12.07], [15.21, 11.96], [31.41, 11.86],
              [31.43, 14.03]],
             [[0.1, -9.77], [12.56, 11.97], [-12.6, 12.11]],
             [[7.99, -23.38], [4.03, -21.45], [8.28, -28.78], [10.41, -27.55]]]}


def build(m):
    trim = metal('d7d5c9')
    red = metal('cc4635')
    for i in range(3):
        a, b = (i * tau / 3, (i + 1) * tau / 3)

        def pt(t, z):
            r = 8 + abs(z - 125) * 0.146
            return (r * cos(t), r * sin(t), z)
        for j in range(12):
            z, h = (j * 18, (j + 1) * 18)
            c = red if j // 2 % 2 else trim
            m.beam(pt(a, z), pt(a, h), 1.42, c, 6)
            m.beam(pt(a, h), pt(b, h), 0.8, c, 5)
            m.wire(pt(a, z), pt(b, h), 0.58, c)
            m.wire(pt(b, z), pt(a, h), 0.58, c)
            if m.detail and j in (3, 8, 11):
                m.beam(pt(a, h - 3), pt(b, h - 3), 1.2, c, 6)
        x, y, _ = pt(a, 216)
        for j in range(6):
            m.column(x, y, 216 + j * 13.6, 1.6 - j * 0.21, 13.6, red if j % 2 else trim)
        m.light(x, y, 298, 13, 'ff3526', True)
