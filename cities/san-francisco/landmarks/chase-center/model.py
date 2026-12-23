"""Chase Center. Local measurements in metres. See source.json."""
from art import circle, edges, glass, lit, metal

PLACE = {'name': 'Chase Center',
 'at': [-122.3873731, 37.76780123],
 'angle': 4,
 'group': 'attraction',
 'order': 10,
 'view': [0, 0, 21.6, 17.33, 54, -17],
 'detail': 54,
 'replace': []}


def build(m):
    trim = metal('d7d5c9')

    def oval(r):
        return [(x, y * 0.92) for x, y in circle(0, 0, r, 48)]
    for z, h, r, s, c in [(-2, 9, 74, 76, glass('556d82')), (9, 24, 76, 81, metal('c8cfd4')), (24, 29, 81, 81, glass('8298a8')), (29, 42, 81, 75, trim), (42, 46, 75, 65, metal('dae0e1'))]:
        m.sides(oval(r), z, oval(s), h, c)
    m.cap(oval(65), 46, metal('a6b2ba'))
    if m.detail:
        for a, b in edges(oval(81.1)):
            m.wire((*a, 28), (*b, 28), 0.46, lit('ffebcc'))
            m.beam((*a, 24), (*a, 29), 0.42, trim)
