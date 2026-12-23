"""Salesforce Tower. Local measurements in metres. See source.json."""
from math import cos, sin, tau, copysign
from art import curtain, lit, metal, scale, silvered

PLACE = {'name': 'Salesforce Tower',
 'at': [-122.39691235, 37.78979236],
 'angle': 44.962,
 'group': 'attraction',
 'order': 2,
 'view': [0, 0, 143.4, 16.44, 54, 32],
 'detail': 54,
 'replace': [[[-29.99, 27.97], [-30.83, 10.73], [-30.43, -27.87], [30.83, -28.46], [30.24, 28.46]]]}


def build(m):

    def plan(z):
        r = 30 - 10 * (z / 326) ** 2

        def f(t):
            return copysign(abs(t) ** 0.64, t) * r
        return [(f(cos(t * tau / 32)), f(sin(t * tau / 32))) for t in range(32)]
    count = 61 if m.detail else 12
    for i in range(count):
        z, h = (i * 296 / count, (i + 1) * 296 / count)
        m.sides(plan(z), z, plan(h), h, curtain('789eb0'))
        if m.detail:
            m.sides(scale(plan(h), 1.019), h - 0.64, scale(plan(h), 1.019), h, metal('ced8db'))
    for i in range(6):
        z = 296 + i * 5
        m.sides(plan(z), z, plan(z + 5), z + 5, lit('a9d6e9') if i in (1, 4) else silvered('d5e3e9'))
    m.cap(plan(326), 326, metal('899fa8'))
    for i in range(0, 32, 2):
        x, y = plan(326)[i]
        m.wire((x, y, 326), (*plan(296)[i], 296), 0.22, metal('eff5ed'))
