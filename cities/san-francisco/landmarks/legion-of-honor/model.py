"""Legion of Honor. Local measurements in metres. See source.json."""
from art import ashlar, metal

PLACE = {'name': 'Legion of Honor',
 'at': [-122.50067751, 37.78456817],
 'angle': 40,
 'group': 'attraction',
 'order': 39,
 'view': [0, 0, 7.9, 18.15, 54, 145],
 'detail': 54,
 'replace': []}


def build(m):
    stone = ashlar('e4d6bb')
    trim = metal('d7d5c9')
    for s in (-1, 1):
        m.box(s * 42, 0, -2, 17, 71, 16, stone)
        m.box(s * 42, 0, 14, 18, 72, 1, trim)
    m.box(0, -15, -2, 67, 41, 18, stone)
    m.box(0, -15, 16, 68, 42, 1, trim)
    m.box(0, 31, 12, 68, 8, 2, stone)
    for x in range(-32, 33, 4):
        m.column(x, 31, 0, 0.95, 12, stone)
        if m.detail:
            m.column(x, 31, 11, 1.4, 1, trim)
    m.dome(0, -15, 17, 9, 4, metal('83958d'))

    m.box(0,5,0,30,10,15,stone)
    for u in range(-12,13,4):
        m.column(u,12,0,1.2,14,stone)
    m.box(0,11,14,31,6,2,trim)
    m.tri((-16,14.1,16),(0,14.1,21),(16,14.1,16),stone)
