import sys, math
silk='#eef1f8'; cu='#c98a4b'; hole='#0a1638'
shade={'top':'#1f3f86','front':'#15306c','side':'#112757','dark':'#0a1638'}
# optional frame time t in [0,1) for the card animation: the gimbal sways on its yaw axis
T=float(sys.argv[2]) if len(sys.argv)>2 else 0.0
YAW=math.radians(-32+18*math.sin(2*math.pi*T)); PIT=math.radians(16); SC=1.0; CX=400; CY=244
def P(x,y,z):
    x1=x*math.cos(YAW)+z*math.sin(YAW); z1=-x*math.sin(YAW)+z*math.cos(YAW)
    y2=y*math.cos(PIT)-z1*math.sin(PIT); z2=y*math.sin(PIT)+z1*math.cos(PIT)
    return (CX+x1*SC, CY-y2*SC, z2)
def nz(n):
    x,y,z=n; z1=-x*math.sin(YAW)+z*math.cos(YAW); return y*math.sin(PIT)+z1*math.cos(PIT)
st=f'stroke="{silk}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"'
thin=f'stroke="{silk}" stroke-width="1.4" opacity="0.6"'
items=[]  # (depth, svg)
def poly(pts,fill,extra=st): return f'<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b,_ in pts)+f'Z" fill="{fill}" {extra}/>'
def box(cx,cy,cz,w,h,d,fills=None,decor=None):
    x0,x1=cx-w/2,cx+w/2; y0,y1=cy-h/2,cy+h/2; z0,z1=cz-d/2,cz+d/2
    faces=[((0,1,0),[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],'top'),
           ((0,-1,0),[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],'top'),
           ((0,0,1),[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],'front'),
           ((0,0,-1),[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],'front'),
           ((1,0,0),[(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)],'side'),
           ((-1,0,0),[(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],'side')]
    s=''
    for n,pts,k in faces:
        if nz(n)>0: s+=poly([P(*p) for p in pts],(fills or {}).get(k,shade[k]))
    if decor: s+=decor
    items.append((P(cx,cy,cz)[2],s))
def ring(c,axis,r,n=72):
    cx,cy,cz=c; out=[]
    for i in range(n):
        t=2*math.pi*i/n; a,b=r*math.cos(t),r*math.sin(t)
        out.append(P(cx,cy+a,cz+b) if axis=='x' else P(cx+a,cy,cz+b) if axis=='y' else P(cx+a,cy+b,cz))
    return out
def hull(pts):
    pts=sorted(set((round(a,2),round(b,2)) for a,b,_ in pts))
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return [(a,b,0) for a,b in lo[:-1]+up[:-1]]
def cyl(c,axis,r,L,cap_fill,body_fill,rings=(),extra=''):
    cx,cy,cz=c; d={'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[axis]
    e0=(cx-d[0]*L/2,cy-d[1]*L/2,cz-d[2]*L/2); e1=(cx+d[0]*L/2,cy+d[1]*L/2,cz+d[2]*L/2)
    A=ring(e0,axis,r); B=ring(e1,axis,r)
    s=poly(hull(A+B),body_fill)
    front=B if nz(d)>0 else A
    s+=poly(front,cap_fill)
    fc=e1 if nz(d)>0 else e0
    for rr in rings: s+=poly(ring(fc,axis,rr),'none',thin)
    s+=extra(fc) if callable(extra) else extra
    items.append((P(*c)[2],s))

# draw back to front in a fixed order
cyl((-102,-70,0),'x',66,26,shade['top'],shade['side'],rings=(48,20))  # pitch motor (left, far)
box(0,-70,0,172,76,96,fills={'front':hole,'top':'#0d1d47','side':'#0c1a40'})
lz=48; lens=''
for r_ in (24,14): lens+=poly(ring((0,-70,lz),'z',r_),'none')
cx_,cy_,_=P(0,-70,lz); lens+=f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="4" fill="{silk}" opacity=".8"/>'
lx,ly,_=P(66,-44,lz); lens+=f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3" fill="{cu}"/>'
items.append((0,lens))
cyl((118,-70,0),'x',66,26,shade['top'],shade['side'],rings=(48,20))   # roll motor (right, near)
box(140,-4,0,16,132,30)                                  # arm drop, ends at roll hub
box(70,62,0,156,16,30)                                   # arm top bar
cyl((0,96,0),'y',44,52,shade['top'],shade['front'],rings=(30,))       # yaw motor
box(0,124,0,230,12,170)                                  # lower plate
for x in (-90,90):
    for z in (-62,62):
        cx,cy,_=P(x,148,z); items.append((0,f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="12" fill="#e8c34a" fill-opacity=".85" {st}/>'))
box(0,172,0,230,12,170)                                  # upper plate
box(0,185,0,84,12,66)                                    # board
body='\n'.join('  '+s for _,s in items)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a3373"/><stop offset="1" stop-color="#0f2150"/></linearGradient></defs>
  <rect width="800" height="500" fill="url(#g)"/>
  <g fill="{hole}" stroke="{cu}" stroke-width="5"><circle cx="28" cy="28" r="9"/><circle cx="772" cy="28" r="9"/><circle cx="28" cy="472" r="9"/><circle cx="772" cy="472" r="9"/></g>
{body}
  <text x="400" y="462" text-anchor="middle" font-family="monospace" font-size="20" letter-spacing="5" fill="{silk}" opacity="0.7">3-AXIS GIMBAL · IN DEVELOPMENT</text>
</svg>
'''
open(sys.argv[1],'w').write(svg)
