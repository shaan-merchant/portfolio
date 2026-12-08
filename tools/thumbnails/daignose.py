import sys, math
# usage: python3 daignose.py OUT.svg [a|b]
#   a: model accuracy bars for lung cancer and stroke (values from the research poster)
#   b: features into a neural net into a risk gauge (the app's 38.77% example)
silk='#eef1f8'; cu='#c98a4b'; hole='#0a1638'; body='#15306c'
st=f'stroke="{silk}" stroke-width="2.2" stroke-linejoin="round"'
V=sys.argv[2] if len(sys.argv)>2 else 'a'
o=[]
def T(x,y,t,sz=15,c=silk,op=.85,a='middle',ex=''):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="monospace" font-size="{sz}" fill="{c}" opacity="{op}" {ex}>{t}</text>')

if V=='a':
    footer='ML + DL · MODEL ACCURACY'
    lung=[('DT',96.80),('LR',95.18),('KNN',94.44),('DNN',92.40),('SVM',83.33)]
    stroke=[('SVM',97.10),('LR',96.10),('DNN',95.79),('KNN',95.66),('DT',93.15)]
    y0,y1=360,110          # chart bottom (75%) and top (100%)
    Y=lambda v:y0-(v-75)/25*(y0-y1)
    for x0,title,data in ((80,'LUNG CANCER',lung),(430,'STROKE',stroke)):
        w=290
        T(x0,78,title,16,silk,.9,'start','font-weight="700" letter-spacing="3"')
        for g in (80,90,100):
            o.append(f'<path d="M{x0} {Y(g):.1f}H{x0+w}" stroke="{silk}" stroke-opacity=".18" stroke-width="1.4" stroke-dasharray="4 6"/>')
            T(x0+w+8,Y(g)+4,f'{g}',11,silk,.4,'start')
        o.append(f'<path d="M{x0} {y0}H{x0+w}" stroke="{silk}" stroke-width="2.2" opacity=".7"/>')
        bw,gap=40,17.5
        for i,(m,v) in enumerate(data):
            bx=x0+gap/2+i*(bw+gap); top=Y(v)
            best=i==0
            fill=cu if best else hole
            o.append(f'<rect x="{bx:.1f}" y="{top:.1f}" width="{bw}" height="{y0-top:.1f}" rx="3" fill="{fill}" {st if not best else f"stroke={chr(34)}{cu}{chr(34)}"}/>')
            T(bx+bw/2,y0+24,m,12,silk,.75)
            if best:
                T(bx+bw/2,top-12,f'{v:.1f}%',17,cu,1,ex='font-weight="700"')
        # via at chart origin
        o.append(f'<circle cx="{x0}" cy="{y0}" r="5" fill="{hole}" stroke="{cu}" stroke-width="3"/>')
else:
    footer='ML + DL · RISK PREDICTION'
    feats=['AGE','SMOKING','FATIGUE','CHEST PAIN','WHEEZING']
    fy=[110+i*62 for i in range(5)]
    # neural net nodes
    layers=[(300,fy),(375,[150,210,270,330]),(450,[180,240,300])]
    # traces from features into first layer
    for y in fy:
        o.append(f'<path d="M188 {y}H{layers[0][0]-10}" fill="none" stroke="{cu}" stroke-width="2.4" opacity=".75"/>')
    for (xa,ya),(xb,yb) in zip(layers,layers[1:]):
        for a in ya:
            for b in yb:
                o.append(f'<path d="M{xa} {a}L{xb} {b}" stroke="{silk}" stroke-opacity=".16" stroke-width="1.3"/>')
    for x,ys in layers:
        for y in ys:
            o.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{hole}" {st}/>')
    o.append(f'<circle cx="300" cy="172" r="4" fill="{cu}"/><circle cx="375" cy="210" r="4" fill="{cu}"/><circle cx="450" cy="240" r="4" fill="{cu}"/>')
    for y,f in zip(fy,feats):
        o.append(f'<rect x="64" y="{y-17}" width="124" height="34" rx="6" fill="{body}" {st}/>')
        T(126,y+5,f,12,silk,.9,ex='letter-spacing="1.5"')
        o.append(f'<circle cx="188" cy="{y}" r="4" fill="{cu}"/>')
    # output trace to gauge
    o.append(f'<path d="M460 240H500L520 260H560" fill="none" stroke="{cu}" stroke-width="2.6"/>')
    o.append(f'<circle cx="560" cy="260" r="4.5" fill="{cu}"/>')
    # gauge
    gx,gy,r=640,270,92
    def pt(p,rr=r):
        a=math.pi*(1-p); return gx+rr*math.cos(a), gy-rr*math.sin(a)
    sx,sy=pt(0); ex_,ey=pt(1)
    o.append(f'<path d="M{sx:.1f} {sy:.1f}A{r} {r} 0 0 1 {ex_:.1f} {ey:.1f}" fill="none" stroke="{silk}" stroke-opacity=".22" stroke-width="16" stroke-linecap="round"/>')
    p=0.3877; px,py=pt(p)
    o.append(f'<path d="M{sx:.1f} {sy:.1f}A{r} {r} 0 0 1 {px:.1f} {py:.1f}" fill="none" stroke="{cu}" stroke-width="16" stroke-linecap="round"/>')
    for k in range(11):
        a1,b1=pt(k/10,r-20); a2,b2=pt(k/10,r-28 if k%5 else r-34)
        o.append(f'<path d="M{a1:.1f} {b1:.1f}L{a2:.1f} {b2:.1f}" stroke="{silk}" stroke-width="2" opacity=".5"/>')
    nx,ny=pt(p,r-40)
    o.append(f'<path d="M{gx} {gy}L{nx:.1f} {ny:.1f}" stroke="{silk}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(f'<circle cx="{gx}" cy="{gy}" r="8" fill="{hole}" stroke="{cu}" stroke-width="3"/>')
    T(gx,gy+48,'38.77%',30,silk,.95,ex='font-weight="700"')
    T(gx,gy+72,'LUNG CANCER RISK',12,cu,1,ex='letter-spacing="2"')
    T(gx-r,gy+22,'0',11,silk,.45); T(gx+r,gy+22,'100',11,silk,.45)

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a3373"/><stop offset="1" stop-color="#0f2150"/></linearGradient></defs>
  <rect width="800" height="500" fill="url(#g)"/>
  <g fill="{hole}" stroke="{cu}" stroke-width="5"><circle cx="28" cy="28" r="9"/><circle cx="772" cy="28" r="9"/><circle cx="28" cy="472" r="9"/><circle cx="772" cy="472" r="9"/></g>
{chr(10).join('  '+x for x in o)}
  <text x="400" y="458" text-anchor="middle" font-family="monospace" font-size="20" letter-spacing="5" fill="{silk}" opacity="0.7">{footer}</text>
</svg>
'''
open(sys.argv[1],'w').write(svg)
