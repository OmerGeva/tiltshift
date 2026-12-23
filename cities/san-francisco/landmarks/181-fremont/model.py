"""181 Fremont. Local measurements in metres. See source.json."""
from art import curtain, metal, rectangle, scale

PLACE = {'name': '181 Fremont',
 'at': [-122.39528311, 37.78975985],
 'angle': 44.984,
 'group': 'building',
 'order': 49,
 'view': [0, 0, 108.7, 16.87, 54, -13],
 'detail': 54,
 'replace': [[[19.85, -3.59], [19.93, 19.11], [-19.78, 18.99], [-19.93, -3.69]],
             [[10.68, -19.11], [10.68, -3.86], [-19.92, -3.86], [-19.92, -19.11]]]}


def build(m):
    trim = metal('d7d5c9')

    def plan(z):
        return rectangle(-2 - z * 0.013, 2, 33 - z * 0.046, 32 - z * 0.03)
    m.prism(plan(0), -3, 212, curtain('6593a3'), roof=plan(212), cap=trim)
    for i in range(3):
        z, h = (i * 70, (i + 1) * 70)
        for j in range(4):
            a, b = (plan(z)[j], plan(h)[(j + 1) % 4])
            m.beam((*a, z), (*b, h), 0.8, trim)
            m.beam((*a, z), (*plan(h)[j], h), 0.55, trim)
            if m.detail:
                m.beam((*plan(z)[(j + 1) % 4], z), (*plan(h)[j], h), 0.46, trim)
        m.sides(scale(plan(h), 1.05), h - 2, scale(plan(h), 1.05), h, metal('dfe3e3'))
    m.beam((*plan(212)[0], 212), (*plan(212)[0], 247), 0.8, trim, 6, 0.2)
    for p in plan(212)[1:]:
        m.beam((*p, 212), (*plan(212)[0], 241), 0.49, trim)
