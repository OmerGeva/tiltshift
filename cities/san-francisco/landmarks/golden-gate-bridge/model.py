"""Golden Gate Bridge. Local measurements in metres. See source.json."""
from art import ashlar, metal

PLACE = {'name': 'Golden Gate Bridge',
 'at': [-122.47854331, 37.81975081],
 'angle': 95.28,
 'group': 'attraction',
 'order': 1,
 'view': [0, 0, 93, 14.42, 61, 63],
 'detail': 32,
 'replace': []}


def build(m):
    red = metal('c4442a')
    for x in (-640, 640):
        m.box(x, 0, -5, 28, 54, 17, ashlar('aa9b86'))
        for s in (-1, 1):
            for i in range(5):
                m.box(x, s * 14, 12 + 43 * i, 16 - i * 1.65, 10 - i * 0.9, 43, red)
                if m.detail:
                    for dx in (-1, 1):
                        m.box(x + dx * (8 - i * 0.825), s * 14, 12 + 43 * i, 1.1, 3, 43, metal('972f22'))
            m.box(x, s * 14, 227, 9, 7, 3, red)
            m.light(x, s * 14, 231, 12, 'ff5739', True)
        for z in (20, 44, 63, 119, 155, 190, 218):
            m.box(x, 0, z, 8, 24, 7, red)
            if m.detail:
                for s in (-1, 1):
                    m.beam((x, s * 11, z - 8), (x, s * 5, z), 1.1, red)
    for s in (-1, 1):
        for lo, hi, count in ((-980, -640, 24), (-640, 640, 84), (640, 980, 24)):
            for i in range(count + 1):
                x = lo + (hi - lo) * i / count
                deck = 74 - 14 * (x / 980) ** 2
                z = 86 + 140 * (x / 640) ** 2 if abs(x) <= 640 else 226 - 158 * ((abs(x) - 640) / 340) ** 0.75
                p = (x, s * 14, z)
                q = (x, s * 14, deck)
                if i:
                    m.wire(last, p, 1.22, red)
                    m.wire(base, q, 1.25, red)
                    m.wire((base[0], base[1], base[2] - 9), (x, s * 14, deck - 9), 1, red)
                    if m.detail:
                        m.wire(base, (x, s * 14, deck - 9), 0.52, red)
                        m.wire((base[0], base[1], base[2] - 9), q, 0.52, red)
                if m.detail or i % 3 == 0:
                    m.wire(q, p, 0.28, red)
                if i % 5 == 0:
                    m.light(x, s * 14, deck + 3, 13, 'ffbb73', True)
                last, base = (p, q)
    for i in range(64):
        x = (i - 32) * 30.625
        z = 73 - 14 * (x / 980) ** 2
        b = x + 30.625
        h = 73 - 14 * (b / 980) ** 2
        m.quad((x, -14, z), (b, -14, h), (b, 14, h), (x, 14, z), metal('676364'))
        if m.detail:
            m.quad((x, -0.25, z + 0.2), (b, -0.25, h + 0.2), (b, 0.25, h + 0.2), (x, 0.25, z + 0.2), 'f4c779')

    # Side viaducts and the arch over Fort Point.
    for side in (-1, 1):
        for i in range(6):
            x = side*(980+45*i)
            z = 59-i*1.6
            m.quad((x,-14,z),(x+45*side,-14,z-1.6),(x+45*side,14,z-1.6),(x,14,z),metal('686462'))
            for y in (-13,13):
                m.beam((x,y,z-3),(x+45*side,y,z-4.6),2,red)
                if i in (0,3,5):
                    m.box(x,y,0,6,5,z-2,red)
                if m.detail:
                    m.wire((x,y,z+1),(x+45*side,y,z-.6),.46,red)
        for y in (-13,13):
            for i in range(12):
                x = 980+i*11.25
                h = 49-26*((i-6)/6)**2
                end = 49-26*((i-5)/6)**2
                m.beam((side*x,y,h),(side*(x+11.25),y,end),1.8,red)
                m.beam((side*x,y,h),(side*x,y,57-i*.4),.8,red)
