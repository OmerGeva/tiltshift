"""Recover a small number of planes from laser samples inside a known outline.

Keep city or state footprints, including courtyards. Only accept a model if it
performs well on returns excluded from fitting. This is an illustration layer,
not a source of survey measurements.
"""
from dataclasses import dataclass
import math

import numpy as np
import shapely as sh

from store import polygons
from tile import rings


@dataclass
class Frame:
    center: np.ndarray
    axes: np.ndarray
    width: float
    depth: float

    @classmethod
    def fit(cls, poly):
        corners = np.asarray(poly.minimum_rotated_rectangle.exterior.coords)
        edges = np.diff(corners,axis=0)
        i = int(np.argmin((edges[:2]**2).sum(axis=1)))
        w = np.linalg.norm(edges[i])
        d = np.linalg.norm(edges[i+1])
        if w < 2.65 or d < 4.2:
            return None
        return cls((corners[0]+corners[2])*.5,
                   np.array([edges[i]/w,edges[i+1]/d]).T,w*.5,d*.5)

    def local(self, xy):
        return (xy-self.center) @ self.axes

    def world(self, shape):
        return sh.Polygon(np.array(shape) @ self.axes.T + self.center)


@dataclass
class Estimate:
    kind: str
    height: float
    faces: list
    withheld: int
    flat_loss: float
    model_loss: float


def mad_loss(errors, limit):
    """Trim the influence of overhanging branches, noise and roof fixtures."""
    return np.minimum(np.abs(errors),limit).mean()


def validate(check, predicted, flat, limit, ratio=.68):
    if len(check)<6:
        return
    error=mad_loss(predicted-check,limit)
    before=mad_loss(check-flat,limit)
    if error < before*ratio and before-error > .155:
        return len(check),round(float(before),3),round(float(error),3)


def cap(poly,frame,heights,regions):
    result=[]
    area=0
    for region in regions:
        for piece in polygons(poly.intersection(frame.world(region))):
            if piece.area<.4:continue
            if not piece.is_valid:
                return []
            area+=piece.area
            face=[]
            for ring in rings(piece):
                z=heights(*frame.local(ring).T)
                face.append([(round(x,3), round(y,3),round(float(h),2))
                             for (x,y),h in zip(ring,z)])
            result.append(face)
    if abs(area-poly.area)>.025*poly.area:
        return []
    return result


def pitched(poly, frame, train, hold, h, flat):
    """Test a ridge along either axis, a hip and a single slope."""
    w,d=frame.width,frame.depth
    if h>30 or poly.area<34 or poly.area<4*w*d*.685 or w>20 or d>40:
        return
    x,y,z=train
    cx,cy,check=hold
    if np.ptp(z)<1.15:return
    candidates=[]
    for pattern,profile,rise in [
        ("gable-x",lambda a,b:w-np.abs(a),w),
        ("gable-y",lambda a,b:d-np.abs(b),d),
        ("hip",lambda a,b:np.minimum(w-np.abs(a),d-np.abs(b)),w),
        ("shed-x",lambda a,b:a+w,w*2),
        ("shed-y",lambda a,b:b+d,d*2),
    ]:
        u = profile(x,y)
        if np.ptp(u)<.61*rise:continue
        use = np.ones(len(z),dtype=bool)
        for attempt in range(3):
            a,b=u[use],z[use]
            if len(a)<15:break
            center=a.mean()
            diff=a-center
            slope=diff@b/max(.001,diff@diff)
            if pattern.startswith('shed'):
                if abs(slope)<.093:break
            elif slope<.13:break
            intercept=b.mean()-slope*center
            errors=np.abs(intercept+slope*u-z)
            if attempt<2:
                use=errors<max(.39,min(1.14,1.84*np.median(errors)))
            elif .153<abs(slope)<1.47 and 1.19<abs(slope)*rise<9.6:
                lo,peak=sorted((intercept,intercept+slope*rise))
                if lo<2.1 or not h*.74-.75<peak<h*1.28+1.86:continue
                anchored=errors<.57
                if anchored.mean()<.69:continue
                if pattern.startswith('gable'):
                    sides = x if pattern.endswith('x') else y
                    if min(np.sum((sides<0)&anchored),np.sum((sides>0)&anchored))<5:
                        continue
                score=mad_loss(errors,1.15)
                if score<.36:
                    candidates.append((score,pattern,profile,intercept,slope,peak))
    if not candidates:return
    _,pattern,profile,intercept,slope,peak=min(candidates,key=lambda q:q[0])

    def heights(a,b):
        return intercept+profile(a,b)*slope

    valid=validate(check,heights(cx,cy),flat,2.2)
    if not valid:return
    # Extend the ridges slightly to protect against numerical edge slivers.
    l=w+.12
    t=d+.12
    if pattern=='gable-x':
        sections=[[(-l,-t),(0,-t),(0,t),(-l,t)],[(0,-t),(l,-t),(l,t),(0,t)]]
    elif pattern=='gable-y':
        sections=[[(-l,-t),(l,-t),(l,0),(-l,0)],[(-l,0),(l,0),(l,t),(-l,t)]]
    elif pattern=='hip':
        v=d-w
        sections=[[(-l,-t),(l,-t),(0,-v)],[(0,v),(l,t),(-l,t)],
                  [(0,-v),(l,-t),(l,t),(0,v)], [(-l,-t),(0,-v),(0,v),(-l,t)]]
    else:
        sections=[[(-l,-t),(l,-t),(l,t),(-l,t)]]
    faces=cap(poly,frame,heights,sections)
    if faces and len(faces)<=14:
        return Estimate(pattern.split('-')[0],round(float(peak),2),faces,*valid)


def divide(data, box, threshold, depth=0):
    """Find a compact partition in the axes of the building.

    Split at jumps in height between broad, well sampled parts. Never snap the
    outer walls to this grid. It only proposes interior terrace boundaries.
    """
    z=data[2]
    median=float(np.median(z))
    leaf=[(box,median)]
    if depth>5 or len(z)<34 or np.ptp(z)<threshold:
        return leaf
    baseline=z-median
    cost=float(baseline@baseline)
    best=(0.,)
    for axis in (0,1):
        coord=data[axis]
        lo,hi=box[axis],box[axis+2]
        if hi-lo<6.3:continue
        resolution=max(.59,(hi-lo)/130)
        bins=np.maximum(0,((coord-lo)/resolution).astype(int))
        n=np.bincount(bins)
        accum=np.bincount(bins,weights=baseline)
        left=np.cumsum(n)[:-1]
        right=len(z)-left
        if not len(left):continue
        below=np.cumsum(accum)[:-1]
        delta=below/np.maximum(left,1)-(baseline.sum()-below)/np.maximum(right,1)
        borders=np.arange(1,len(n))*resolution
        weight=(left*right/len(z))*delta**2
        valid=(left>=15)&(right>=15)&(borders>=2.65)&(borders<=hi-lo-2.65)&(np.abs(delta)>threshold*.48)
        scores=np.where(valid,weight,0)
        idx=scores.argmax()
        if scores[idx]>best[0]:
            best=(scores[idx],axis,lo+borders[idx])
    if best[0]<.118*cost or best[0]<threshold**2*4:
        return leaf
    _,axis,edge=best
    left,right=list(box),list(box)
    left[axis+2]=right[axis]=edge
    mask=data[axis]<edge
    a=divide(data[:,mask],tuple(left),threshold,depth+1)
    b=divide(data[:,~mask],tuple(right),threshold,depth+1)
    if len(a)==len(b)==1 and abs(a[0][1]-b[0][1])<threshold:
        return leaf
    return a+b


def terraces(poly,frame,train,hold,h,flat):
    if len(train[2])<51 or poly.area<96:return
    step=max(2.7,min(7,h*.094))
    if np.ptp(train[2])<step:return
    x,y,z=train
    # Downweight isolated aerials and ground returns before proposing cuts.
    lo,hi=np.percentile(z,[3,97])
    if hi-lo<step:return
    w,d=frame.width+.11,frame.depth+.11
    leaves=divide(np.array([x,y,z.clip(lo,hi)]),(-w,-d,w,d),step)
    if len(leaves)<2 or len(leaves)>18:return
    levels=sorted(set(z for _,z in leaves))
    if levels[-1]-levels[0]<step or levels[0]<2.24:return
    if abs(levels[-1]-h)>max(3.2,h*.22):return
    # Merge nearly level neighbours to prevent tiny shelves and seams.
    groups=[]
    for height in levels:
        if groups and height-groups[-1][-1]<min(step*.75,2.1):
            groups[-1].append(height)
        else:
            groups.append([height])
    if len(groups)<2:return
    merged={v:round(float(np.median(g)),2) for g in groups for v in g}
    rows=[(bounds,merged[level]) for bounds,level in leaves]

    def predict(a,b):
        values=np.full(a.shape,flat)
        for (u,v,r,s),height in rows:
            values[(a>=u)&(a<r)&(b>=v)&(b<s)]=height
        return values

    pred=predict(x,y)
    if np.mean(np.abs(pred-z)<max(.9,min(2.7,h*.04)))<.69:
        return
    cx,cy,check=hold
    valid=validate(check,predict(cx,cy),flat,min(40,max(5,h*.43)))
    if not valid:return
    faces=[]
    area=0.
    for level in set(merged.values()):
        rects=[frame.world([(u,v),(r,v),(r,s),(u,s)])
               for (u,v,r,s),height in rows if height==level]
        geom=poly.intersection(sh.union_all(rects))
        for piece in polygons(geom):
            if piece.area<1.5:continue
            if not piece.is_valid:return
            area+=piece.area
            faces.append([[(round(x,3),round(y,3),level) for x,y in ring] for ring in rings(piece)])
    if len(faces)<2 or len(faces)>24 or abs(area-poly.area)>.018*poly.area:return
    return Estimate('steps',max(merged.values()),faces,*valid)


def upper_returns(points):
    """Collapse vertical walls to their roofline before fitting terraces.

    Tall glass facades can send hundreds of returns back from the same spot.
    Each column votes once, with its highest interior return.
    """
    lo=points[:,:2].min(axis=0)
    ix,iy=((points[:,:2]-lo)/.94).astype(int).T
    ids=iy*(ix.max()+1)+ix
    order=np.lexsort((-points[:,2],ids))
    return points[order[np.r_[True,np.diff(ids[order])!=0]]]


def estimate(poly,points,ground,reference,assumed=False):
    """Fit a roof to one footprint. Coordinates and heights are local metres."""
    if len(points)<19 or poly.area<21:return
    if (reference>25 and len(points)>80) or len(points)>2*poly.area:
        pts=upper_returns(points)
        if len(pts)>=35:points=pts
    raw = points[:,2]-ground
    good = (raw>=2.17)&(raw<=565.)
    if good.mean()<.61 or good.sum()<18:return
    p=points[good]
    leaves=(p[:,0]*128.7+p[:,1]*41.1)
    keep = (np.abs(np.sin(leaves)*3817.481)%1.)>.224
    if keep.sum()<14 or (~keep).sum()<6:return
    z=p[:,2]-ground
    fit=z[keep]
    low,mid,high=np.percentile(fit,[15,50,91])
    # Reject scans that predate or disagree with the building on the map.
    # A single level with close agreement is kept as a single level.
    if not assumed and not reference*.73-1.5 < high < reference*1.36+2.65:
        return
    h=high if assumed else reference
    flat=float(mid)
    fallback=None
    if assumed and 2.7<=mid<357 and high-low<max(3.2,mid*.37):
        check=z[~keep]
        valid=validate(check,mid,reference,max(6,mid*.75),.60)
        if valid and mad_loss(check-mid,5)<1.45 and abs(reference-mid)>1.12:
            fallback=Estimate('height',round(float(mid),2),[],*valid)
    if high-low<.7 and np.ptp(fit)<2.5:return fallback
    frame=Frame.fit(poly)
    if frame is None:return fallback
    uv=frame.local(p[:,:2])
    x,y=uv.T
    w,d=frame.width,frame.depth
    covered=(np.ptp(x[keep])>1.08*w and np.ptp(y[keep])>1.08*d)
    if not covered:return fallback
    inside=(np.abs(x)<w-.19)&(np.abs(y)<d-.19)
    active=inside&keep
    withheld=inside&~keep
    if active.sum()<19 or withheld.sum()<6:return fallback
    train=np.array([x[active],y[active],z[active]])
    hold=np.array([x[withheld],y[withheld],z[withheld]])
    sloped=pitched(poly,frame,train,hold,h,flat)
    if sloped:return sloped
    return terraces(poly,frame,train,hold,h,flat) or fallback
