"""Archbishop’s Mansion. Local measurements in metres. See source.json."""
from art import masonry, metal, rectangle, shingle, window

PLACE = {'name': 'Archbishop’s Mansion',
 'at': [-122.43297313, 37.77770265],
 'angle': 9.017,
 'group': 'attraction',
 'order': 42,
 'view': [0, 0, 10.1, 19.22, 54, 23],
 'detail': 54,
 'replace': [[[16.98, 8.18], [0.28, 7.96], [0.42, 5.26], [-7.58, 5.09], [-7.34, 7.96], [-15.75, 7.92],
              [-15.75, 8.68], [-16.97, 8.68], [-16.98, -8.68], [13.78, -8.68], [13.8, -7.95],
              [16.85, -7.97]]]}
HOUSES = [[0.0, 0.0, 33.97, 17.37, 0.0]]


def build(m):
    trim = metal('d7d5c9')
    H = 23
    paints = ['d5a074', '9bb8ad', 'ddaf94', '93a9bf', 'd3bf8d', 'b79c8f', 'adc4ce']
    for i, (x, y, w, d, base) in enumerate(HOUSES):
        w = min(w, 7.05) if len(HOUSES) > 1 else w
        h = H * 0.74
        z = base - 2.8 if len(HOUSES) > 1 else 0
        c = masonry(paints[i])
        m.box(x, y, z - 3, w, d, h + 3, c)
        m.prism(rectangle(x, y, w + 0.4, d + 0.4), z + h, z + H, shingle('786961'), roof=rectangle(x, y, 0.48, d * 0.94))
        for level in range(3):
            b = z + level * h / 3
            m.box(x, y, b, w + 0.15, d + 0.18, 0.32, trim)
            for side in (-1, 1):
                f = y + side * (d / 2 + 0.3)
                m.box(x, f, b + 0.38, w * 0.6, 1.1, h / 3 - 0.4, c)
                for dx in (-0.2, 0, 0.2):
                    m.box(x + w * dx, f + side * 0.6, b + 1, w * 0.14, 0.18, h / 3 * 0.54, window('506072'))
                if m.detail:
                    m.box(x, f, b + h / 3 - 0.2, w * 0.68, 1.6, 0.25, trim)
        if i == 0:
            m.column(x + w * 0.28, y + d * 0.35, z + h * 0.72, w * 0.136, H * 0.35, c, 8)
            m.column(x + w * 0.28, y + d * 0.35, z + h * 0.72 + H * 0.35, w * 0.165, H * 0.24, metal('62686a'), 8, 0.1)
