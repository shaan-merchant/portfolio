import sys, math
silk='#eef1f8'; cu='#c98a4b'; hole='#0a1638'
# optional frame time t in [0,1) for the card animation: props spin, the frame bobs gently
T=float(sys.argv[2]) if len(sys.argv)>2 else 0.0
YAW=math.radians(18); PIT=math.radians(32); CX=400; CY=204-5*math.sin(2*math.pi*T)
def P(x,y,z):
    x1=x*math.cos(YAW)+z*math.sin(YAW); z1=-x*math.sin(YAW)+z*math.cos(YAW)
    y2=y*math.cos(PIT)-z1*math.sin(PIT); z2=y*math.sin(PIT)+z1*math.cos(PIT)
    return (CX+x1, CY-y2, z2)
def nz(n):
    x,y,z=n; z1=-x*math.sin(YAW)+z*math.cos(YAW); return y*math.sin(PIT)+z1*math.cos(PIT)
st=f'stroke="{silk}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'
def path(pts,fill,extra=st,close=True): return '<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b,*_ in pts)+('Z' if close else '')+f'" fill="{fill}" {extra}/>'
def ring(c,r,n=64,plane='y'):
    cx,cy,cz=c; return [P(cx+r*math.cos(2*math.pi*i/n),cy,cz+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def prism(c,r0,r1,h,n,fill_side,fill_top,rot=0,smooth=False):
    cx,cy,cz=c; s=''
    B=[(cx+r0*math.cos(rot+2*math.pi*i/n),cy,cz+r0*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
    T=[(cx+r1*math.cos(rot+2*math.pi*i/n),cy+h,cz+r1*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
    for i in range(n):
        j=(i+1)%n; a=rot+2*math.pi*(i+.5)/n
        if nz((math.cos(a),(r0-r1)/h,math.sin(a)))>0:
            s+=path([P(*B[i]),P(*B[j]),P(*T[j]),P(*T[i])],fill_side,'stroke="'+fill_side+'" stroke-width="1"' if smooth else st)
    if smooth: s+=path(hull([P(*p) for p in B+T]),'none')
    s+=path([P(*p) for p in T],fill_top); return s
def hull(pts):
    pts=sorted(set((round(a,2),round(b,2)) for a,b,_ in pts))
    cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
def box(cx,cy,cz,w,h,d,f,extra=st):
    x0,x1=cx-w/2,cx+w/2; y0,y1=cy-h/2,cy+h/2; z0,z1=cz-d/2,cz+d/2
    F=[((0,1,0),[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],f[0]),
       ((0,0,1),[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],f[1]),
       ((0,0,-1),[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],f[1]),
       ((1,0,0),[(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)],f[2]),
       ((-1,0,0),[(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],f[2])]
    return ''.join(path([P(*p) for p in pts],c,extra) for n,pts,c in F if nz(n)>0)
def line(a,b,w,col,op=1): A,B=P(*a),P(*b); return f'<path d="M{A[0]:.1f} {A[1]:.1f}L{B[0]:.1f} {B[1]:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'

L=208; PR=86; armcol='#5d73b8'
under=[]; back=[]; front=[]
# landing gear and payload (underneath)
for z in (-46,46):
    under.append(line((-30,-6,z*0.6),(-52,-96,z),5,armcol)); under.append(line((30,-6,z*0.6),(52,-96,z),5,armcol))
    under.append(line((-90,-96,z),(90,-96,z),6,armcol))
under.append(line((0,-6,0),(0,-40,0),8,armcol))
under.append(box(0,-62,0,84,40,70,('#16336f',hole,'#0d1d47'),f'stroke="{cu}" stroke-width="2.2" stroke-linejoin="round"'))
lx,ly,_=P(0,-62,35); under.append(f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="12" ry="11" fill="none" stroke="{cu}" stroke-width="2"/>')
# arms, motors, props
groups=[]
for k in range(6):
    a=math.radians(90+60*k)
    mx,mz=L*math.cos(a),L*math.sin(a)
    g=line((50*math.cos(a),4,50*math.sin(a)),(mx,4,mz),9,armcol)
    g+=prism((mx,2,mz),12,12,14,32,'#1f3f86','#2a4c97',smooth=True)
    g+=prism((mx,16,mz),5,5,6,24,'#1f3f86','#2a4c97',smooth=True)
    disc=ring((mx,22,mz),PR); g+=path(disc,silk,f'fill-opacity=".09" {st}')
    spin=(1 if k%2 else -1)*2*math.pi*5.5*T   # neighbours spin opposite ways; 5.5 turns per loop
    for lag,op in (((0.35,.12),(0.18,.2),(0,.35)) if T else ((0,.35),)):   # faint trailing copies read as motion blur
        b=math.radians(25+47*k)+spin-(1 if k%2 else -1)*lag
        bl=[(mx+PR*.96*math.cos(b),22,mz+PR*.96*math.sin(b)),(mx-PR*.96*math.cos(b),22,mz-PR*.96*math.sin(b))]
        g+=line(*bl,7,silk,op)
    tx,ty,_=P(mx,30,mz); names={0:6,1:3,2:1,3:5,4:4,5:2}
    g+=f'<text x="{tx:.1f}" y="{ty-8:.1f}" text-anchor="middle" font-family="monospace" font-weight="700" font-size="17" fill="{silk}" stroke="{hole}" stroke-width="4" paint-order="stroke">M{names[k]}</text>'
    groups.append((P(mx,4,mz)[2],g))
groups.sort(key=lambda t:t[0])
hub=prism((0,-6,0),54,54,22,8,'#15306c','#1a3a80',rot=math.pi/8)
hub+=prism((0,16,0),52,32,26,8,'#15306c','#1f3f86',rot=math.pi/8)
hub+=prism((0,42,0),12,12,8,32,'#1f3f86','#2a4c97',smooth=True)
body='\n'.join('  '+s for s in under+[g for d,g in groups if d<0]+[hub]+[g for d,g in groups if d>=0])
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a3373"/><stop offset="1" stop-color="#0f2150"/></linearGradient></defs>
  <rect width="800" height="500" fill="url(#g)"/>
  <g fill="{hole}" stroke="{cu}" stroke-width="5"><circle cx="28" cy="28" r="9"/><circle cx="772" cy="28" r="9"/><circle cx="28" cy="472" r="9"/><circle cx="772" cy="472" r="9"/></g>
{body}
  <text x="400" y="462" text-anchor="middle" font-family="monospace" font-size="20" letter-spacing="5" fill="{silk}" opacity="0.7">PAYLOAD · DETAILS UNDER NDA</text>
</svg>
'''
open(sys.argv[1],'w').write(svg)
