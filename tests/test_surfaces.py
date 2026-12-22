"""A moving camera changes depth rounding. Each exterior needs one finish."""
from unittest import TestCase
import numpy as np
import shapely as sh
from surfaces import overlaps, single_skin


def slab(size,level=4):
    a,b,c,d=[(x*size,y*size,level) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    return np.array([[a,b,c],[a,c,d]],dtype=np.int16)


class Surfaces(TestCase):
    def test_terrace(self):
        for axis in (0,1,2):
            tri=np.roll(np.vstack((slab(1500),slab(700))),axis,axis=2)
            paint=np.array([64,64,72,72])
            self.assertEqual(len(overlaps(tri,paint)[0]),2)
            out,colors=single_skin(tri,paint)
            self.assertEqual(overlaps(out,colors)[0],[])
            q=np.roll(out,-axis,axis=2)
            self.assertTrue(np.all(q[:,:,2]==4))
            regions=sh.polygons(q[:,:,:2])
            self.assertTrue(sh.is_ccw(sh.get_exterior_ring(regions)).all())
            self.assertEqual(sh.area(regions).sum(),3000**2)
            self.assertEqual(sh.area(regions[colors==72]).sum(),1400**2)

    def test_paint_order_and_grid(self):
        tri=np.vstack([slab(100),slab(85),slab(18)])
        paint=np.repeat([67,70,73],2)
        triangles,swatches=single_skin(tri,paint)
        self.assertEqual(overlaps(triangles,swatches)[0],[])
        self.assertEqual(sh.area(sh.polygons(triangles[:,:,:2])).sum(),40000)
        _,swatches=single_skin(np.vstack([slab(100),slab(100)]),paint[:4])
        self.assertEqual(swatches.tolist(),[70,70])

    def test_unchanged(self):
        for second,b in [(slab(8,5),72),(slab(8),64),(slab(8),72|128),
                         (slab(8)+[16,0,0],72),(slab(8)[:,::-1],72)]:
            tri=np.vstack((slab(8),second))
            paint=np.array([64,64,b,b])
            out,colors=single_skin(tri,paint)
            np.testing.assert_array_equal(out,tri)
            np.testing.assert_array_equal(colors,paint)

    def test_diagonal_and_disjoint(self):
        tilted=slab(100)
        tilted[:,:,2]+=tilted[:,:,1]
        tri=np.vstack((tilted,tilted[:,::-1],tilted+[0,0,1]))
        pairs,_=overlaps(tri,np.repeat([65,66,68],2))
        self.assertEqual(pairs,[(0,2),(1,3)])
