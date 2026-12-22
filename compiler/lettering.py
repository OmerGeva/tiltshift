"""An original single-stroke alphabet for raised signage in the model library.
Letters occupy four units horizontally and six vertically, with the origin
at the lower left corner. A space separates disconnected strokes.
"""
from art import along
from math import hypot

GLYPHS={
 'A':'002640 1232','B':'00063645443303 3342413000','C':'4536160501103041',
 'D':'00062645412000','E':'46060040 0333','F':'000646 0333','G':'45361605011030414323',
 'H':'0006 0343 4046','I':'0646 2620 0040','J':'064641301001','K':'0006 0346 1340',
 'L':'060040','M':'0006234640','N':'00064046','O':'100105163645413010',
 'P':'00063645443303','Q':'100105163645413010 2240','R':'00063645443303 2340',
 'S':'453616050413334241301001','T':'0646 2620','U':'060110304146','V':'062046',
 'W':'0610233046','X':'0640 0046','Y':'062346 2320','Z':'06460040',
 '1':'152620 1030','2':'05163645440040','3':'063645443313 3342413000','4':'3530 160242',
 '5':'4606033342413000','6':'4536160501103041423303','7':'064610','8':'13040516364544331302011030414233',
 '9':'43130405163645413010','0':'100105163645413010','-':'0343',
}


def sign(w,text,s,z,h,tint,out=.15,width=None,stroke=.085):
    """Block letters on a wall, centred at s. z is the baseline."""
    m=w.model
    unit=width/(6*len(text)-2) if width else h/6
    left=s-unit*(6*len(text)-2)*.5
    for i,ch in enumerate(text.upper()):
        for pen in GLYPHS.get(ch,'').split():
            points=[w.pt(left+(6*i+int(x))*unit,z+int(y)*h/6,out) for x,y in zip(pen[::2],pen[1::2])]
            for a,b in zip(points,points[1:]):
                m.beam(along(a,b,-.037),along(a,b,1.037),stroke*h,tint,4)
