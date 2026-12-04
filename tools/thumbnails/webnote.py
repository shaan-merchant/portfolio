import sys
# Webnote card: ESP32-S3 e-paper board showing the dashboard, plus the voice pipeline.
silk='#eef1f8'; cu='#c98a4b'; hole='#0a1638'; body='#15306c'; paper='#e9e6dc'; ink='#1b1b1b'
st=f'stroke="{silk}" stroke-width="2.2" stroke-linejoin="round"'
o=[]
def T(x,y,t,sz=15,c=silk,op=.85,a='middle',ex=''):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="monospace" font-size="{sz}" fill="{c}" opacity="{op}" {ex}>{t}</text>')

# board
bx,by,bw,bh=70,62,300,330
o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="22" fill="{body}" {st}/>')
for x,y in ((bx+18,by+18),(bx+bw-18,by+18),(bx+18,by+bh-18),(bx+bw-18,by+bh-18)):
    o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{hole}" stroke="{cu}" stroke-width="3"/>')
# e-paper screen
sx,sy,sw=bx+40,by+36,220
o.append(f'<rect x="{sx-6}" y="{sy-6}" width="{sw+12}" height="{sw+12}" rx="6" fill="{hole}"/>')
o.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sw}" fill="{paper}"/>')
P=lambda x,y,t,sz=13,w='400',a='start': o.append(f'<text x="{sx+x}" y="{sy+y}" font-family="monospace" font-size="{sz}" font-weight="{w}" fill="{ink}" text-anchor="{a}">{t}</text>')
P(12,30,'9:41',26,'700'); P(208,24,'FRI',12,'700','end'); P(208,40,'DEC 4',12,'400','end')
o.append(f'<path d="M{sx+12} {sy+52}H{sx+208}" stroke="{ink}" stroke-width="1.5"/>')
P(12,72,'10:00 Lab meeting',11); P(12,88,'14:30 Rover sync',11)
for i,t in enumerate(('Order PCB','Gym','Read 20 pages')):
    y=sy+104+i*18
    o.append(f'<rect x="{sx+12}" y="{y}" width="11" height="11" fill="none" stroke="{ink}" stroke-width="1.5"/>')
    if i==1: o.append(f'<path d="M{sx+14} {y+6}l3 3 5-7" fill="none" stroke="{ink}" stroke-width="1.8"/>')
    P(30,10+104+i*18,t,11)
# album cover (dithered look) + habit dots
ax,ay=sx+12,sy+164
o.append(f'<rect x="{ax}" y="{ay}" width="46" height="46" fill="{ink}"/>')
for i in range(6):
    for j in range(6):
        if (i*3+j*5)%4==0: o.append(f'<rect x="{ax+4+i*7}" y="{ay+4+j*7}" width="3" height="3" fill="{paper}"/>')
o.append(f'<circle cx="{ax+23}" cy="{ay+23}" r="9" fill="none" stroke="{paper}" stroke-width="2"/>')
P(68,178,'GYM',10,'700'); P(68,200,'READ',10,'700')
for k in range(7):
    o.append(f'<circle cx="{sx+112+k*14}" cy="{sy+174}" r="4.5" fill="{ink if k in (0,1,3,4) else "none"}" stroke="{ink}" stroke-width="1.3"/>')
    o.append(f'<circle cx="{sx+112+k*14}" cy="{sy+196}" r="4.5" fill="{ink if k in (0,2,3,5,6) else "none"}" stroke="{ink}" stroke-width="1.3"/>')
# BOOT button and mic
o.append(f'<rect x="{bx+40}" y="{by+282}" width="34" height="20" rx="4" fill="{hole}" {st}/>')
T(bx+57,by+320,'BOOT',11,silk,.7)
for i in range(4): o.append(f'<circle cx="{bx+224+i*12}" cy="{by+292}" r="3" fill="{silk}" opacity=".6"/>')
T(bx+242,by+320,'MIC/SPK',11,silk,.7)
T(bx+bw/2,by+bh+28,'ESP32-S3 · 1.54" E-PAPER',13,silk,.7,ex='letter-spacing="2"')

# voice pipeline on the right
steps=[('VOICE','hold BOOT'),('WHISPER','speech to text'),('CLAUDE','tools: calendar, to-dos'),('PIPER','text to speech')]
x0,y0,gap=470,80,82
for i,(a,b) in enumerate(steps):
    y=y0+i*gap
    hi = a=='CLAUDE'
    o.append(f'<rect x="{x0}" y="{y}" width="250" height="54" rx="10" fill="{hole if hi else body}" stroke="{cu if hi else silk}" stroke-width="2.2"/>')
    T(x0+18,y+24,a,17,cu if hi else silk,.95,'start',ex='font-weight="700" letter-spacing="2"')
    T(x0+18,y+43,b,12,silk,.65,'start')
    if i<len(steps)-1:
        o.append(f'<path d="M{x0+125} {y+54}V{y+gap}" stroke="{cu}" stroke-width="2.6"/><path d="M{x0+119} {y+gap-8}l6 8 6-8" fill="none" stroke="{cu}" stroke-width="2.6"/>')
# trace from board to pipeline, and back
o.append(f'<path d="M{bx+bw} {by+120}H420V{y0+27}H{x0}" fill="none" stroke="{cu}" stroke-width="2.6"/>')
o.append(f'<path d="M{x0} {y0+3*gap+27}H420V{by+250}H{bx+bw}" fill="none" stroke="{silk}" stroke-width="2.2" stroke-dasharray="6 5" opacity=".7"/>')
for x,y in ((420,by+120),(420,by+250)): o.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{cu}"/>')

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a3373"/><stop offset="1" stop-color="#0f2150"/></linearGradient></defs>
  <rect width="800" height="500" fill="url(#g)"/>
  <g fill="{hole}" stroke="{cu}" stroke-width="5"><circle cx="28" cy="28" r="9"/><circle cx="772" cy="28" r="9"/><circle cx="28" cy="472" r="9"/><circle cx="772" cy="472" r="9"/></g>
{chr(10).join('  '+x for x in o)}
  <text x="400" y="464" text-anchor="middle" font-family="monospace" font-size="20" letter-spacing="5" fill="{silk}" opacity="0.7">E-PAPER ASSISTANT · VOICE AGENT</text>
</svg>
'''
open(sys.argv[1],'w').write(svg)
