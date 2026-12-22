"""Find double-painted surfaces in the exact integer space seen by the GPU."""
import numpy as np
import shapely as sh


def planes(triangles, paints):
    """Canonical plane, ignoring winding, plus the draping flag.

    A polygon fixed to terrain does not share a plane with a level roof.
    Compare only after the coordinate stream has been quantized. Even two
    recipes with different heights can land on the same index.
    """
    a,b,c=triangles.astype(np.int64).transpose(1,0,2)
    n=np.cross(b-a,c-a)
    axis=np.abs(n).argmax(axis=1)
    d=np.gcd.reduce(n,axis=1)
    d*=np.sign(np.take_along_axis(n,axis[:,None],axis=1).ravel())
    n//=np.where(d==0,1,d)[:,None]
    return np.column_stack((n,(n*a).sum(axis=1),paints&128)),axis,d


def overlaps(triangles, paints):
    """Pairs of distinct swatches sharing area. Edge contact never counts."""
    key,axis,orient=planes(triangles,paints)
    _,group,counts=np.unique(key,axis=0,return_inverse=True,return_counts=True)
    keep=np.flatnonzero((counts[group]>1)&(orient!=0))
    hi=np.zeros(len(counts),dtype=np.int64)
    lo=np.full(len(counts),1<<32,dtype=np.int64)
    np.maximum.at(hi,group[keep],paints[keep])
    np.minimum.at(lo,group[keep],paints[keep])
    keep=keep[hi[group[keep]]!=lo[group[keep]]]
    if not len(keep):
        return [],axis
    # Put every plane in a distinct cell and query one small spatial index.
    uv=(axis[:,None]+[1,2])%3
    flat=np.take_along_axis(triangles,uv[:,None,:],axis=2).astype(np.int64)
    cells=np.column_stack((group%256,group//256))*65536
    boxes=sh.polygons(flat[keep]+cells[keep,None,:])
    i,j=keep[sh.STRtree(boxes).query(boxes)]
    use=(i<j)&(paints[i]!=paints[j])
    i,j=i[use],j[use]
    # Strict separating-axis test with integer arithmetic. Reversed normals,
    # edge seams and many narrow triangles in a fan are common.
    for op in range(2):
        p=flat[i]
        first=np.roll(p,-1,axis=1)-p
        q=flat[j][:,None,:,:]-p[:,:,None,:]
        cross=first[:,:,None,0]*q[:,:,:,1]-first[:,:,None,1]*q[:,:,:,0]
        valid=(cross*np.sign(orient[i])[:,None,None]).max(axis=2).min(axis=1)>0
        i,j=j[valid],i[valid]
    return sorted(zip(i,j)),axis


def single_skin(triangles,paints):
    """Cut earlier paint out behind later paint offline.

    Exact plane comparisons keep windows at even one grid unit of relief.
    Leave the backs of adjoining closed solids alone, along with smoothed
    surfaces and chair quads, whose indices encode additional information.
    The renderer has no per-landmark bias, passes or sorting work to do.
    """
    key,axis,orient=planes(triangles,paints)
    pairs,_=overlaps(triangles,paints)
    if not pairs:
        return triangles,paints
    i,j=np.array(pairs).T
    # On a sloped face a newly cut corner may land between grid planes.
    # Clip axis-aligned surfaces only. Original indices survive elsewhere.
    select=(np.sign(orient[i])==np.sign(orient[j]))&(np.abs(key[i,:3]).sum(axis=1)==1)
    select &= ~np.isin(paints[i]&127,[85,86,87,88,89])
    i,j=i[select],j[select]
    if not len(i):
        return triangles,paints
    flat=np.take_along_axis(triangles,((axis[:,None]+[1,2])%3)[:,None,:],axis=2)
    unique,starts,sizes=np.unique(i,return_index=True,return_counts=True)
    masks=sh.polygons(flat[j])
    cut=masks[starts]
    for k in np.flatnonzero(sizes>1):
        cut[k]=sh.union_all(masks[starts[k]:starts[k]+sizes[k]],grid_size=1)
    left=sh.difference(sh.polygons(flat[unique]),cut,grid_size=1)
    patches,owner=sh.get_parts(sh.constrained_delaunay_triangles(left),return_index=True)
    ids=unique[owner]
    t=triangles[ids].copy()
    xy=np.rint(sh.get_coordinates(patches).reshape(-1,4,2)[:,:3]).astype(np.int64)
    if len(ids):
        # Match the source face's winding, even for downward-facing ledges.
        u,v=(xy[:,1]-xy[:,0]),(xy[:,2]-xy[:,0])
        flip=np.sign(u[:,0]*v[:,1]-u[:,1]*v[:,0])!=np.sign(orient[ids])
        xy[flip]=xy[flip,::-1,:]
        np.put_along_axis(t,((axis[ids,None]+[1,2])%3)[:,None,:],xy,axis=2)
    # Leave untouched triangles in their original order, including any
    # material-specific pairs, then append all newly cut solids.
    keep=np.ones(len(triangles),dtype=bool)
    keep[unique]=False
    return np.concatenate((triangles[keep],t)),np.concatenate((paints[keep],paints[ids]))
