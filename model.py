"""Raconteur R-01 display prototype. Run with CadQuery 2.7 in this directory."""
from pathlib import Path
import math, cadquery as cq
from cadquery import Workplane as W
out=Path(__file__).parent
(out/'STL').mkdir(exist_ok=True)
model=cq.Assembly(name="Raconteur")
bone='dfdbd1'; coal='28282a'; orange='ff6716'
width,depth=192,92
bolts=[(x,y) for x in [-90,90] for y in [-40,40]]
def slab(w,d,h,r,x=0,y=0,z=0):
    return W().box(w,d,h,centered=(True,True,False)).edges('|Z').fillet(r).translate((x,y,z))
def cyl(r,h,x=0,y=0,z=0):
    return W().circle(r).extrude(h).translate((x,y,z))
def drill(part,pts,r,h=8,z=-1):
    return part.cut(W().pushPoints(pts).circle(r).extrude(h,combine=False).translate((0,0,z)))
def add(name,p,c=bone,z=0,flip=False):
    a=p.val()
    assert a.isValid() and len(a.Solids())==1,name
    model.add(a.translate((0,0,z)),name=name,color=cq.Color(*[int(c[k:k+2],16)/255 for k in (0,2,4)]))
    if flip: a=a.rotate((0,0,0),(1,0,0),180)
    b=a.BoundingBox()
    a=a.translate((-b.center.x,-b.center.y,-b.zmin))
    a.exportStl(str(out/'STL'/(name+'.stl')),tolerance=.025,angularTolerance=.15,relative=False)
    print(name, round(a.Volume()),flush=True)
def lettering(label,size,x,y):
    return W().text(label,size,.8,font="DejaVu Sans",kind="bold",halign='left',valign='center',combine=False).translate((x,y,2.8))
def ticks(x,y,r,n,start=0,end=360,z=2.8):
    arr=[]
    for i in range(n):
        t=start+i*(end-start)/(n if end-start==360 else n-1)
        a=W().box(.6 if i%4 else .85,2.1 if i%4 else 3.3,1).translate((0,r,z+.5))
        arr.append(a.val().rotate((0,0,0),(0,0,1),t).translate((x,y,0)))
    return cq.Compound.makeCompound(arr)
# Removable faceplate. Front of instrument is negative Y.
panel=drill(slab(width,depth,3.2,5),bolts,1.75)
panel=panel.cut(cyl(32,6,z=-1)).cut(cyl(3.65,6,69,14,-1))
panel=panel.cut(slab(7.6,32,6,3,41,14,-1))
keys=[42,61.5,81]
for x in keys: panel=panel.cut(slab(18.5,18.5,6,1.8,x,-27,-1))
panel=panel.cut(ticks(69,14,17,25,-135,135))
panel=panel.cut(lettering("Raconteur",5.5,-85,-39)).cut(lettering("R-01",3.7,-48,-39))
panel=panel.cut(lettering("vol",3.6,48,35))
grille=[(-60+2.35*i,4+2.35*j) for i in range(-10,11) for j in range(-12,13)]
panel=drill(panel,grille,.78)
add('01_Faceplate',panel,z=26.4,flip=True)
base=slab(width,depth,24.8,5).cut(slab(width-5.6,depth-5.6,25,4,z=2.8))
for x,y in bolts:
    base=base.union(cyl(5.2,22,x,y,2.8))
base=drill(base,bolts,1.3,15,11)
add('02_Tray',base)
trim=slab(width-.6,depth-.6,1.6,5).cut(slab(width-6.4,depth-6.4,3,4,z=-.5))
for x,y in bolts: trim=trim.union(cyl(5,1.6,x,y))
trim=trim.cut(W().box(20,5,4).translate((81,-33.65,1)))
add('03_Seam',drill(trim,bolts,1.8),coal,24.8)
# Black registration stage inserts from underneath, with a thin reader window.
stage=cyl(33.5,1.2).union(cyl(31.7,2.5,z=1.2))
stage=stage.cut(cyl(24.9,1,z=3.3).cut(cyl(24.3,1,z=3.3))).cut(ticks(0,0,26,3,z=3.3))
stage=stage.cut(cyl(19,2.1,z=-.1))
add('04_Stage',stage,coal,25.2)
# Plug-in control mock-ups. Replace with mounts specific to chosen switches.
meter=slab(9.8,34,1.2,3,41,14).union(slab(7,31.4,2.7,2.8,41,14,1.2))
for y in [4,9,14,19,24]: meter=meter.cut(slab(4,1.65,1,.65,41,y,3.4))
add('05_Meter',meter,coal,25.2)
dial=cyl(13,10,69,14).edges('>Z').chamfer(.6)
dial=drill(dial,[(69+13.2*math.cos(i*math.pi/20),14+13.2*math.sin(i*math.pi/20)) for i in range(40)],.77,12)
dial=dial.cut(slab(1,5,1,.4,69,22,9.5)).cut(cyl(3.2,7,69,14,-.5))
add('06_Volume',dial,orange,30)
add('07_Spindle',cyl(5,1.6,69,14).union(cyl(3,9,69,14,1.6)),coal,24.8)
def tri(x,s):
    return W().polyline([(x-1.6*s,-29.4),(x-1.6*s,-24.6),(x+1.6*s,-27)]).close().extrude(1).translate((0,0,9.2))
for i,x in enumerate(keys):
    key=slab(17.8,17.8,8.5,1.6,x,-27,1.2).edges('>Z').chamfer(1.05)
    key=key.union(slab(17.8,19.5,1.2,1.6,x,-26.15))
    if i==1:
        key=key.cut(tri(x-2.2,1))
        for dx in [1.1,3.15]: key=key.cut(W().box(1.15,4.6,1).translate((x+dx,-27,9.7)))
    else:
        for dx in [-2,2]: key=key.cut(tri(x+dx,i-1))
    add(['08_Previous','09_Play','10_Next'][i],key,orange if i==1 else coal,25.2)
# Token. Print puck with sticker side up.
puck=cyl(16,3.6).edges('>Z').chamfer(.45).cut(cyl(13,.95,z=-.1))
add('11_Puck',puck,coal,28.9,True)
model.save(str(out/'Raconteur.step'))
# Remove collapsed triangles at rounded corners after binary STL quantization.
import numpy as np
for path in (out/'STL').glob('*.stl'):
    raw=path.read_bytes()
    records=np.frombuffer(raw,offset=84,dtype=[('n','3f4'),('f','(3,3)f4'),('m','u2')])
    xyz=records['f'].astype(float)
    normal=np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0])
    keep=records[(normal!=0).any(axis=1)]
    if len(keep)!=len(records):
        path.write_bytes(raw[:80]+len(keep).to_bytes(4,'little')+keep.tobytes())
