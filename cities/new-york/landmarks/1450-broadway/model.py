"""1450 Broadway. Local north faces West 41st Street."""
from art import ashlar, glass, metal, window

base = [(-21.1,-12.25), (25.4,-12.25), (25.4,10.25), (-27.38,10.25)]
PLACE = dict(name="1450 Broadway", at=[-73.98627647,40.75468078],
             angle=-28.88, group="building", replace=[base],
             view=[0,0,80,17.38,40,90], detail=52)

stone = ashlar("d3c5af")
trim = "eee2ca"
roof = metal("827e76")
sash = metal("59616a")
pane = glass("426078")
occupied = window("668094")


def outline(west, corner, east, court, left=-9, right=6.2):
    # The two wings flanking the shallow street court retreat independently.
    return [(west,-12.25), (25.4,-12.25)] + east + [
        (right,court), (left,court), (left,corner[1]), corner]


def offices(m, ring, low, high, floors):
    m.prism(ring, low, high, stone, cap=roof)
    step = (high-low-.45)/floors
    for side, w in enumerate(m.walls(ring)):
        length = w.length
        if length < 2:
            continue
        n = max(1, round((length-1)/2.55))
        pitch = (length-.9)/n
        if m.detail:
            w.box(length/2, high-.38, length, .32, .31, trim)
        for i in range(n):
            s = .45 + (i+.5)*pitch
            width = pitch*.69
            # Group punched windows with a slightly recessed-looking spandrel.
            if m.detail:
                w.panel(s, low+.24, width+.16, high-low-.8, "aa9e8c", .05)
            if m.detail and i and i%3 == 0:
                w.box(s-pitch/2, low, .28, .34, high-low-.4, trim)
            for j in range(floors):
                z = low+j*step+.62
                lit = (i*31 + j*17 + side*7 + int(low) + i*j*3 + i*i*5) % 23 < 5
                if m.detail or lit:
                    w.panel(s, z, width, step*.64, occupied if lit else pane, .11)
                    if m.detail:
                        w.panel(s, z+step*.47, width, .105, sash, .16)
            if not m.detail:
                w.panel(s, low+.45, width, high-low-1.2, glass("637482"), .04)


def build(m):
    m.prism(base, 0, 10, stone, cap=False)
    for k, w in enumerate(m.walls(base)):
        n = round(w.length/5)
        span = w.length/n
        for i in range(n):
            s = span*(i+.5)
            entry = k == 3 and i == 2
            w.panel(s, .25, span-.55, 5.6, occupied if entry else pane, .08)
            w.panel(s, 6, span-.18, 3.72, glass("8099a4"), .08)
            if m.detail:
                w.panel(s, 3.8, span-.55, 1.95, metal("b6c4c5"), .16)
                for dx in (-.72,.72):
                    w.panel(s+dx, .25, .12, 3.55, sash, .18)
            if entry:
                w.box(s, 3.68, span+.32, 2.2, .2, metal("d2d4cf"), .99)
        w.box(w.length/2, 9.72, w.length, .48, .28, trim)

    offices(m, base, 10, 22.7, 3)
    offices(m, outline(-21.1,base[-1],[(25.4,10.25),(6.2,10.25)],7.05), 22.7,38.8,4)
    def terrace(y):
        return [(25.4,y),(18,y),(18,5.05),(12.6,5.05),(12.6,10.25),(6.2,10.25)]
    offices(m, outline(-21.1,base[-1],terrace(7.3),7.05),38.8,48.8,3)
    offices(m, outline(-21.1,base[-1],[(25.4,5.05)]+terrace(5)[3:],7.05),48.8,58.8,3)
    offices(m, outline(-21.1,base[-1],terrace(2.2),7.05),58.8,62.8,1)
    offices(m, outline(-19.68,(-25.46,8.51),terrace(0),7.05),62.8,69.6,2)
    shoulder = [(25.4,-2.75),(18,-2.75),(18,3.55),(7.35,3.55),
                (7.35,7.05),(-9.68,7.05),(-9.68,5)]
    offices(m, [(-16.26,-12.25),base[1]]+shoulder+[(-21,5)],69.6,80,3)
    neck = [(7.07,-12.25),(7.07,-7.9),(25.4,-7.9)]+shoulder[:3]+[(-8.73,3.55),(-8.73,5)]
    offices(m, [(-16.26,-12.25)]+neck+[(-21,5)],80,83.8,1)
    offices(m, [(-15.45,-12.25)]+neck+[(-15.45,5)],83.8,90.5,2)

    tower = [(-13.12,-12.25),(7.07,-12.25),(7.07,1.13),(-13.12,1.13)]
    offices(m, tower,90.5,141.7,15)
    offices(m, [(-10.3,-12.25),tower[1],tower[2],(-10.3,1.13)],141.7,152.85,3)
    m.box(-11.72,-5.5,141.7,2.84,6.7,3.2,stone,top=roof,bottom=False)
    crown = [(-10.3,-8.75),(-7.42,-8.75),(-4.37,-12.25),(1.53,-12.25),
             (4.3,-8.75),(7.07,-8.75),(7.07,-2.08),(5.29,-2.08),
             (2.44,1.13),(-5.14,1.13),(-7.16,-2.08),(-10.3,-2.08)]
    m.prism(crown,152.85,156,stone,cap=roof)
    for w in m.walls(crown):
        w.box(w.length/2,155.6,w.length,.44,.4,trim)
        if w.length > 4:
            w.panel(w.length/2,153.3,w.length-.9,1.9,sash,.1)
            if m.detail:
                for i in range(5):
                    w.panel(w.length/2,153.45+i*.35,w.length-.9,.09,trim,.16)
