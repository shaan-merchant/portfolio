import sys
silk='#eef1f8'; cu='#c98a4b'; hole='#0a1638'; body='#15306c'
st=f'stroke="{silk}" stroke-width="2.2" stroke-linejoin="round"'
o=[]
T=lambda x,y,t,sz=15,c=silk,op=.85,a='middle',ex='': o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="monospace" font-size="{sz}" fill="{c}" opacity="{op}" {ex}>{t}</text>')
yh,yl=236,252; xa,xb=60,740
def stub(x,up):
    if up: o.append(f'<path d="M{x-5} {yh}V{0}M{x+5} {yl}V0" />'.replace('V0"','"'))
# bus stubs drawn first
def drop(x,y_end):
    o.append(f'<path d="M{x-5} {yh}V{y_end}" stroke="{silk}" stroke-width="2.6"/>')
    o.append(f'<path d="M{x+5} {yl}V{y_end}" stroke="{cu}" stroke-width="2.6"/>' if y_end>yl else f'<path d="M{x+5} {yl}V{y_end}" stroke="{cu}" stroke-width="2.6"/>')
for x,ye in ((300,180),(600,170)): drop(x,ye)
esc_x=[150+i*100 for i in range(6)]
for x in esc_x: drop(x,318)
# bus: CAN_H and CAN_L
o.append(f'<path d="M{xa} {yh}H{xb}" stroke="{silk}" stroke-width="4" stroke-linecap="round"/>')
o.append(f'<path d="M{xa} {yl}H{xb}" stroke="{cu}" stroke-width="4" stroke-linecap="round"/>')
for x in (xa,xb):   # 120 ohm terminators
    o.append(f'<rect x="{x-7}" y="{yh-4}" width="14" height="{yl-yh+8}" rx="2" fill="{hole}" {st}/>')
T(xa,yl+46,'120Ω',12,op=.6); T(xb,yl+46,'120Ω',12,op=.6)
T(xa+14,yh-8,'CAN_H',12,silk,.75,'start'); T(xa+14,yl+18,'CAN_L',12,cu,.9,'start')
for x in [300,600]+esc_x:
    o.append(f'<circle cx="{x-5}" cy="{yh}" r="4.5" fill="{silk}"/><circle cx="{x+5}" cy="{yl}" r="4.5" fill="{cu}"/>')
for x in (190,415,515):  # packets on the bus
    o.append(f'<rect x="{x}" y="{yh+3}" width="20" height="{yl-yh-6}" rx="2" fill="{silk}" opacity=".85"/>')
# flight controller chip (QFP style)
cx,cy,hw=300,118,48
for i in range(7):
    t=cy-hw+12+i*(2*hw-24)/6; u=cx-hw+12+i*(2*hw-24)/6
    o.append(f'<path d="M{cx-hw-14} {t:.1f}H{cx-hw}M{cx+hw} {t:.1f}H{cx+hw+14}M{u:.1f} {cy-hw-14}V{cy-hw}M{u:.1f} {cy+hw}V{cy+hw+14}" stroke="{silk}" stroke-width="3" stroke-linecap="round" opacity=".7"/>')
o.append(f'<rect x="{cx-hw}" y="{cy-hw}" width="{2*hw}" height="{2*hw}" rx="6" fill="{hole}" {st}/>')
o.append(f'<circle cx="{cx-hw+14}" cy="{cy-hw+14}" r="4" fill="{cu}"/>')
o.append(f'<rect x="{cx-hw+12}" y="{cy-hw+12}" width="{2*hw-24}" height="{2*hw-24}" rx="3" fill="none" stroke="{silk}" stroke-opacity=".25" stroke-width="1.4"/>')
T(cx,cy+6,'FC',18,silk,.9,ex='font-weight="700" letter-spacing="3"')
# GPS puck
o.append(f'<circle cx="600" cy="122" r="50" fill="{body}" {st}/>')
o.append(f'<circle cx="600" cy="122" r="36" fill="{hole}" stroke="{silk}" stroke-opacity=".4" stroke-width="1.5"/>')
o.append(f'<path d="M600 98l11 30-11-7-11 7z" fill="{silk}" opacity=".9"/>')
T(600,148,'GPS',14,silk,.9,ex='font-weight="700" letter-spacing="2"')
# ESCs
for i,x in enumerate(esc_x):
    o.append(f'<rect x="{x-38}" y="318" width="76" height="56" rx="8" fill="{body}" {st}/>')
    T(x,345,'ESC',14,silk,.95,ex='font-weight="700" letter-spacing="2"'); T(x,363,str(i+1),13,cu,1)
    for j in range(3): o.append(f'<path d="M{x-14+j*14} 374v14" stroke="{silk}" stroke-width="2.4" opacity=".55" stroke-linecap="round"/>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a3373"/><stop offset="1" stop-color="#0f2150"/></linearGradient></defs>
  <rect width="800" height="500" fill="url(#g)"/>
  <g fill="{hole}" stroke="{cu}" stroke-width="5"><circle cx="28" cy="28" r="9"/><circle cx="772" cy="28" r="9"/><circle cx="28" cy="472" r="9"/><circle cx="772" cy="472" r="9"/></g>
{chr(10).join('  '+x for x in o)}
  <text x="400" y="458" text-anchor="middle" font-family="monospace" font-size="20" letter-spacing="5" fill="{silk}" opacity="0.7">CAN BUS · TELEMETRY</text>
</svg>
'''
open(sys.argv[1],'w').write(svg)
