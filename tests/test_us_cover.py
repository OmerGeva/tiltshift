import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import warnings

import numpy as np
import rasterio
from rasterio.errors import NotGeoreferencedWarning
import shapely as sh

import us_cover as c


class CoverTest(unittest.TestCase):
    def test_palette_and_parent(self):
        with TemporaryDirectory() as folder:
            path=Path(folder)/'tiles'/str(c.MAX)/'8/12.png'
            sample=np.zeros((c.SIZE,c.SIZE),np.uint8)
            sample[::2,::2]=2
            sample[:,1::2]=1
            sample[1::2,::2]=1
            c.atomic(path,c.png(sample))
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',NotGeoreferencedWarning)
                with rasterio.open(path) as src:
                    np.testing.assert_array_equal(src.read(1),sample)
                    self.assertEqual(src.colormap(1)[0][3],0)
                    self.assertEqual(src.colormap(1)[1],(137,193,128,255))
            np.testing.assert_array_equal(c.indices(path),sample)
            cover=c.Cover.__new__(c.Cover)
            cover.root=Path(folder)
            parent=cover.tile(c.MAX-1,4,6,False)
            self.assertTrue((parent[:512,:512]==1).all())
            self.assertEqual(int(parent.sum()),512*512)
        self.assertEqual(c.LUT[[0,50,80]].tolist(),[0,0,0])
        self.assertEqual(c.reduce_cells(np.asarray([[2,1],[1,2]])).item(),2)

    def test_grid(self):
        x,y=c.project_axis(12,654,1583)
        self.assertLess(x[0],x[-1])
        self.assertGreater(y[0],y[-1])
        projected=c.mercator(np.column_stack([x,y]))*(2**12*c.SIZE)
        np.testing.assert_allclose(projected[0],[654*c.SIZE+.5,1583*c.SIZE+.5])
        np.testing.assert_allclose(projected[-1],[655*c.SIZE-.5,1584*c.SIZE-.5])
        self.assertEqual([s for s,_ in c.bands(np.array([-123.01,-123.,-122.95]))],[-126,-123])
        geo=sh.box([179.1,-179.9],[51.1,51.1],[179.3,-179.7],[51.5,51.5])
        self.assertEqual(c.sources(geo),['N51E177','N51W180'])

    def test_clip(self):
        cover=c.Cover.__new__(c.Cover)
        cover.shapes=np.array([sh.box(.625,.5,.875,.75)])
        cover.tree=sh.STRtree(cover.shapes)
        mask=cover.mask(2,2,2)
        self.assertTrue((mask[:,:512]==0).all())
        self.assertTrue((mask[:,512:]==1).all())
        self.assertFalse(cover.mask(2,0,1).any())

    def test_ranges(self):
        self.assertEqual(c.spans([]),[])
        self.assertEqual(c.spans([5,6,1,3,2,9]),[1,3,5,6,9,9])
        reviewed=json.loads(Path(c.__file__).with_name('us_cover_sources.json').read_text())
        self.assertEqual(len(reviewed),205)
        self.assertTrue(c.UNMAPPED.isdisjoint(reviewed))
        self.assertTrue(all(len(sha)==64 for sha in reviewed.values()))


if __name__=='__main__':
    unittest.main()
