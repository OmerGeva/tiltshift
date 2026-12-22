import unittest
from shapely.geometry import Polygon
from shapely import union_all

from art import convex_parts


class Motion(unittest.TestCase):
    def test_motion_is_rigid_and_ordered(self):
        from art import Model
        from landmarks import motion_keys
        m=Model()
        path=[[0,0,0,0],[1,7,1,2]]
        self.assertEqual(motion_keys(path,0,1,m),[[0,0,0,0],[1,-1,7,2]])
        for bad in ([],path[:1],path[::-1],path+[path[-1]],path+[[2,float('nan'),3,4]]):
            with self.assertRaises(ValueError):
                motion_keys(bad,0,1,m)
        m.wire((0,0,0),(1,1,1),.05,'222222')
        with self.assertRaisesRegex(ValueError,'rigid'):
            motion_keys(path,0,1,m)


class Cuts(unittest.TestCase):
    def test_concave_basin(self):
        shape = [(0, 0), (4, 0), (4, 1), (2, 1), (2, 3), (0, 3)]
        for ring in [shape, shape[::-1]]:
            parts = list(map(Polygon, convex_parts(ring)))
            self.assertEqual(len(parts), 2)
            self.assertTrue(all(p.convex_hull.equals(p) for p in parts))
            self.assertTrue(union_all(parts).equals(Polygon(ring)))
            self.assertEqual(sum(p.area for p in parts), Polygon(ring).area)


class Wires(unittest.TestCase):
    def test_wires_are_not_degenerate_triangles(self):
        from art import Model
        from landmarks import encode
        import gzip
        model=Model()
        model.box(0,0,0,2,2,3,"677888")
        model.wire((0,0,3),(0,741,4),.037,"774444")
        data,radius,height=encode(model,(1.,0.))
        raw=gzip.decompress(data)
        self.assertEqual(raw[:4],b'BM05')
        self.assertGreater(radius,741)
        self.assertGreater(height,4)
        for a,b,r in [((0,0,0),(0,3,0),.0),((0,0,0),(1,2),.12),
                      ((1,2,float('nan')),(0,1,2),.05)]:
            with self.assertRaises(ValueError):
                model.wire(a,b,r,"ffff01")
        with model.drape():
            with self.assertRaises(ValueError):
                model.wire((1,2,3),(4,5,6),.08,"ffffff")
