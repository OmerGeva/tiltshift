"""Keep markings and illustrative street furniture out of the centre of junctions."""
import math

import shapely as sh
from shapely.ops import substring

from store import lines


def bench_angle(point, direction, footways):
    """The backrest is on local +Y, so the seat faces local -Y."""
    compass = "N NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW".split()
    tag = direction.upper().strip()
    try:
        bearing = 22.5 * compass.index(tag) if tag in compass else float(tag)
        if math.isfinite(bearing):
            return math.radians(180 - bearing)
    except ValueError:
        pass
    # Follow a nearby path even if it curves around a plaza. The short
    # chord straddling the closest point is more stable at a sharp join.
    nearest = footways.nearest(point)
    if nearest is None:
        return 0.
    line = footways.geometries[nearest]
    if point.distance(line) > 12:
        return 0.
    d = line.project(point)
    a = line.interpolate(max(0, d-1.9))
    b = line.interpolate(min(line.length, d+1.9))
    dx, dy = b.x-a.x, b.y-a.y
    angle = math.atan2(dy, dx)
    return angle if (point.y-a.y)*dx > (point.x-a.x)*dy else angle+math.pi


def crossings(g, width):
    """Turn a way around an intersection into individual straight bars.

    A single mapped crossing can be the closed pedestrian route around a city
    block. A mitred stroke would rotate dozens of stripes into each corner.
    Trim the paint by half its width where two legs join.
    """
    path = list(g.simplify(.24).coords)
    if len(path) < 3:
        yield g
        return

    def bend(a, b, c):
        x, y = b[0]-a[0], b[1]-a[1]
        dx, dy = c[0]-b[0], c[1]-b[1]
        return x*dx+y*dy < .78*math.hypot(x,y)*math.hypot(dx,dy)

    loop = path[0] == path[-1]
    if loop:
        path.pop()
        turn = next((i for i in range(len(path))
                     if bend(path[i-1],path[i],path[(i+1)%len(path)])),0)
        path = path[turn:] + path[:turn+1]
    start = 0
    for i in range(1,len(path)):
        end = i==len(path)-1
        if not end and not bend(*path[i-1:i+2]):
            continue
        leg = sh.LineString(path[start:i+1])
        a = width*.62 if loop or start else 0.
        b = leg.length - (width*.62 if loop or not end else 0.)
        if b-a > 1.2:
            yield substring(leg,a,b) if a or b < leg.length else leg
        start = i


def on_road(leg, curbs):
    """Limit stripes to the street where we have actual surveyed roadbeds."""
    indices = curbs.query(leg, predicate='intersects')
    if not indices.size:
        return [leg]
    street = sh.union_all(curbs.geometries[indices])
    if street.contains(leg):
        return [leg]
    pieces = [l for l in lines(leg.intersection(street)) if l.length>1.8]
    return pieces if sum(g.length for g in pieces) > .33*leg.length else [leg]


class Junctions:
    def __init__(self, features):
        self.signals = sh.STRtree([p for k,t,p in features if k=='object' and t[0]=='traffic_signals'])
        self.crossings = sh.STRtree([p for k,t,p in features if k=='object' and t[0]=='crossing'])

    def lanes(self, g):
        breaks = []
        for tree,padding in [(self.signals,9.5),(self.crossings,2.8)]:
            for i in tree.query(g,predicate='dwithin',distance=1.15):
                s = g.project(tree.geometries[i])
                breaks.append((s-padding,s+padding))
        if not breaks:
            yield g
            return
        start = 0
        for a,b in sorted(breaks+[(g.length,g.length)]):
            if a-start>13:
                yield substring(g,start,a)
            start = max(start,b)


def sidewalk_signals(point, walks, curbs):
    """Mapped junction nodes mark a control point, not a surveyed pole position.

    Select up to two opposite corners. Skip the symbol if there is no safe
    sidewalk match rather than draw it in an active traffic lane.
    """
    if walks.query(point,predicate='intersects').size and not curbs.query(point,predicate='intersects').size:
        yield point,0
        return
    indices = walks.query(point,predicate='dwithin',distance=22)
    options = []
    for i in indices:
        walk = walks.geometries[i]
        near = sh.shortest_line(point,walk)
        if near.length < 2.8:continue
        x,y = near.coords[-1]
        dx,dy = (x-point.x)/near.length,(y-point.y)/near.length
        for pad in (1.38,1.86,.96,.51):
            p = sh.Point(x+pad*dx,y+pad*dy)
            if walk.contains(p) and not curbs.query(p,predicate='dwithin',distance=.36).size:
                options.append((near.length,math.atan2(dy,dx)-math.pi/2,p))
                break
    if options:
        _,angle,closest = min(options,key=lambda e:e[:2])
        yield closest,angle
        opposite = [(dist+12*math.cos(angle-a),a,p) for dist,a,p in options if math.cos(angle-a)<-.44]
        if opposite:
            _,a,p = min(opposite,key=lambda e:e[:2])
            yield p,a


def lamp_location(p, anchor, walks, curbs):
    """Snap an estimated lamp to its own side of the surveyed street."""
    if walks.query(p,predicate='intersects').size and not curbs.query(p,predicate='intersects').size:
        return p
    options = walks.query(p,predicate='dwithin',distance=6)
    for i in sorted(options,key=lambda i:walks.geometries[i].distance(p)):
        walk = walks.geometries[i]
        line = sh.shortest_line(anchor,walk)
        if line.length<1.5:continue
        x,y = line.coords[-1]
        x += (x-anchor.x)*1.14/line.length
        y += (y-anchor.y)*1.14/line.length
        candidate = sh.Point(x,y)
        if candidate.distance(p)<6.5 and walk.contains(candidate) and not curbs.query(
                candidate,predicate='intersects').size:
            return candidate
    if not curbs.query(p,predicate='intersects').size:
        return p
