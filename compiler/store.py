"""Disposable spatial index. Only packed public tiles reach the browser."""
import json
import sqlite3
import shapely as sh


def project(city, geom):
    def local(x, y):
        return city.xy(x, y)
    return sh.transform(geom, local, interleaved=False)


def polygons(geom):
    if geom.is_empty:
        return
    if geom.geom_type == "Polygon":
        yield geom
    elif geom.geom_type in ("MultiPolygon", "GeometryCollection"):
        for child in geom.geoms:
            yield from polygons(child)


def lines(geom):
    if geom.is_empty:
        return
    if geom.geom_type in ("LineString", "LinearRing"):
        yield geom
    elif geom.geom_type in ("MultiLineString", "GeometryCollection"):
        for child in geom.geoms:
            yield from lines(child)


class Index:
    def __init__(self, city, name, write=False):
        path = city.temp / (name + ".sqlite")
        self.city = city
        self.count = 0
        self.cx = sqlite3.connect(path if write else f"file:{path}?mode=ro", uri=not write)
        self.cx.execute("PRAGMA cache_size=-65536")
        if write:
            self.cx.executescript("""
                PRAGMA journal_mode=OFF;
                PRAGMA synchronous=OFF;
                DROP TABLE IF EXISTS features;
                DROP TABLE IF EXISTS boxes;
                CREATE TABLE features (id INTEGER PRIMARY KEY, kind TEXT, data TEXT, shape BLOB);
                CREATE VIRTUAL TABLE boxes USING rtree(id, west, east, south, north);
            """)

    def add(self, kind, geom, props):
        x1, y1, x2, y2 = geom.bounds
        a, b, c, d = self.city.bounds
        if x1 > c or x2 < a or y1 > d or y2 < b or geom.is_empty:
            return
        self.count += 1
        self.cx.execute("INSERT INTO features VALUES(?,?,?,?)",
                        (self.count, kind, json.dumps(props, separators=(",", ":")), geom.wkb))
        self.cx.execute("INSERT INTO boxes VALUES(?,?,?,?,?)", (self.count, x1, x2, y1, y2))
        if self.count % 50000 == 0:
            self.cx.commit()
            print(f"{self.city.id}: indexed {self.count:,}", flush=True)

    def nearby(self, bounds, kinds=()):
        w, s, e, n = bounds
        q = """SELECT kind,data,shape FROM boxes b JOIN features USING(id)
               WHERE west<=? AND east>=? AND south<=? AND north>=?"""
        if kinds:
            q += " AND kind IN (" + ",".join("?" for k in kinds) + ")"
        for kind, data, blob in self.cx.execute(q, (e, w, n, s, *kinds)):
            yield kind, json.loads(data), sh.from_wkb(blob)

    def close(self):
        self.cx.commit()
        print(dict(self.cx.execute("SELECT kind,count(*) FROM features GROUP BY kind")))
        self.cx.close()
