import base64, glob
def b64(p): return base64.b64encode(open(glob.glob(p)[0],'rb').read()).decode()
S='/tmp/claude-0/s/673932856331/scratchpad/f/'
PM=b64(S+'x_*marker*/package/files/permanent-marker-latin-400-normal.woff2')
I4=b64(S+'x_*inter*/package/files/inter-latin-400-normal.woff2')
I7=b64(S+'x_*inter*/package/files/inter-latin-700-normal.woff2')
K='#1B1B1B';R='#C8372D';G='#2F6B50';Y='#E0A526'
def q(t,p0,p1,p2):
    return tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a,b,c in zip(p0,p1,p2))
P0,P1,P2=(62,98),(86,116),(109.6,103)
bulbs=''
for i in range(5):
    x,y=q((i+1)/6,P0,P1,P2); c=R if i%2==0 else G
    bulbs+=f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y+1.2:.1f}"/><circle cx="{x:.1f}" cy="{y+2.6:.1f}" r="1.5" fill="{c}" stroke="{c}"/>'
stars=''
for x,y in [(16,56),(30,64),(44,54),(58,60),(76,56),(92,62),(100,52),(140-6,84),(70,78),(14,80)]:
    stars+=f'<circle cx="{x}" cy="{y}" r="0.45" fill="{K}" stroke="none"/>'
for x,y in [(24,52),(50,66),(84,70),(66,53),(96,76),(36,74)]:
    stars+=f'<path d="M{x-1.2},{y}H{x+1.2}M{x},{y-1.2}V{y+1.2}"/>'
def note(x,y,flag=True):
    return f'<ellipse cx="{x}" cy="{y}" rx="1.5" ry="1.05" transform="rotate(-20 {x} {y})" fill="{K}"/><path d="M{x+1.4},{y-0.4}V{y-5.5}'+(f'q1.8,0.6 1.6,2.6' if flag else '')+'"/>'
rings=''.join(f'<circle cx="118" cy="64" r="{r}" />' for r in (11,8.7,6.9,5.1))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 210" width="148mm" height="210mm">
<defs><style>
@font-face{{font-family:PM;src:url(data:font/woff2;base64,{PM})}}
@font-face{{font-family:IN;font-weight:400;src:url(data:font/woff2;base64,{I4})}}
@font-face{{font-family:IN;font-weight:700;src:url(data:font/woff2;base64,{I7})}}
.pm{{font-family:PM,'Permanent Marker',cursive;fill:{K}}}
.in{{font-family:IN,Inter,sans-serif;fill:{K}}}
.ly{{text-transform:uppercase}}
</style></defs>
<rect width="148" height="210" fill="#fff"/>
<!-- bandeau -->
<text class="in" x="10" y="14" font-size="2.7" font-weight="700" letter-spacing="0.9">BON CADEAU</text>
<text class="in" x="138" y="14" font-size="2.7" font-weight="700" letter-spacing="0.9" text-anchor="end">NOËL 2026</text>
<line x1="10" y1="17" x2="138" y2="17" stroke="{K}" stroke-width="0.3"/>
<!-- titre -->
<text class="pm" x="9" y="35" font-size="18" transform="rotate(-1.2 9 35)">Gaël Faye</text>
<text class="pm" x="10.5" y="44" font-size="5.4" transform="rotate(-0.8 10 44)">en concert, toute la famille</text>
<!-- illustration -->
<g fill="none" stroke="{K}" stroke-width="0.55" stroke-linecap="round" stroke-linejoin="round">
{stars}
<!-- vinyle lune -->
<g>{rings}<circle cx="118" cy="64" r="3" fill="{R}" stroke="{R}"/><circle cx="118" cy="64" r="0.5" fill="#fff" stroke="none"/>
<path d="M112,58 q3,-3 7,-2.6" stroke-width="0.3"/></g>
<!-- montagnes -->
<path d="M10,110 L28,86 L38,95 L58,70 L78,98 L90,90 L108,104 L126,96 L138,103"/>
<path d="M24.6,91 L26.5,93 L28,90.6 L30,92.6 L32.2,90.4 L34,92.6 L36,94" stroke-width="0.45"/>
<path d="M51.5,78 L54,80.2 L56,76.6 L58.4,80 L60.4,76.2 L62.4,79.4 L65,78" stroke-width="0.45"/>
<path d="M85,94.6 L87.4,96 L89,92.6 L91.2,95.6 L93.6,94" stroke-width="0.45"/>
<!-- sol -->
<path d="M10,118 q6,-2 12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t10,0"/>
<path d="M30,123.5 q2.5,-1.6 5,0 t5,0 t5,0"/><path d="M92,123.5 q2.5,-1.6 5,0 t5,0 t5,0 t5,0"/>
<!-- tente -->
<path d="M47,118 L62,98 L77,118 Z" fill="#fff"/>
<path d="M62,98 L62,95.6" /><path d="M56.6,118 L62,106.5 L67.4,118"/><path d="M62,106.5 V118" stroke-width="0.35"/>
<!-- guirlande -->
<path d="M{P0[0]},{P0[1]} Q{P1[0]},{P1[1]} {P2[0]},{P2[1]}" stroke-width="0.4"/>{bulbs}
<!-- sapin -->
<path d="M118,86 L110,98 L113.5,98 L106,108 L110,108 L103,116 L133,116 L126,108 L130,108 L122.5,98 L126,98 Z" fill="#fff"/>
<path d="M116.5,116 V119 M119.5,116 V119" stroke-width="0.45"/>
<path d="M118,79.6 l1.2,2.6 2.8,0.3 -2.1,1.9 0.6,2.8 -2.5,-1.4 -2.5,1.4 0.6,-2.8 -2.1,-1.9 2.8,-0.3 z" fill="{Y}" stroke="{Y}" stroke-width="0.4"/>
<!-- platine -->
<rect x="11" y="106.5" width="27" height="11.5" rx="1.6" fill="#fff"/>
<ellipse cx="22" cy="109.6" rx="8.4" ry="2.4"/><ellipse cx="22" cy="109.6" rx="2.6" ry="0.8" fill="{R}" stroke="{R}" stroke-width="0.3"/>
<circle cx="34" cy="108.6" r="1" /><path d="M34,108.6 L27.5,110.6" stroke-width="0.5"/>
<circle cx="14" cy="115.4" r="0.6" fill="{K}"/><path d="M30,115.4 h5.5" stroke-width="0.4"/>
<!-- onde + notes -->
<path d="M22,106 C16,100 28,96 22,90 C16,84 28,80 22,74 C18,70 20,68 22,66"/>
{note(14,62)}{note(27,57,False)}{note(8.5,76)}
</g>
<!-- paroles -->
<g class="pm ly">
<g transform="rotate(-2 62 141)"><text x="62" y="139" font-size="4.6" text-anchor="middle">Tant que sera levé le store,</text><text x="64" y="145.4" font-size="4.6" text-anchor="middle">nos palpitants s'ront métronomes</text></g>
<text x="90" y="153" font-size="3.5" text-anchor="middle" transform="rotate(3 90 153)">On n'attend pas que ça s'améliore pour danser</text>
<text x="58" y="159.2" font-size="3" text-anchor="middle" transform="rotate(-1.5 58 159)">Laisse-nous nos souvenirs et nos vinyles qui craquent</text>
<text x="44" y="166" font-size="3.6" text-anchor="middle" transform="rotate(-3 44 166)">Sous le soleil, on oublie le reste</text>
<g transform="rotate(4 122 162)"><text x="122" y="161" font-size="5.2" text-anchor="middle">Faya Faya</text><text x="122" y="167.4" font-size="5.2" text-anchor="middle">Faya <tspan fill="{R}">!</tspan></text></g>
</g>
<!-- infos -->
<line x1="10" y1="173" x2="138" y2="173" stroke="{K}" stroke-width="0.3"/>
<text class="in" x="10" y="180" font-size="3.6" font-weight="700">Samedi 27 novembre 2027</text>
<text class="in" x="10" y="185.2" font-size="3.2">Concert 20h</text>
<text class="in" x="138" y="180" font-size="3.6" font-weight="700" text-anchor="end">Halle Tony Garnier</text>
<text class="in" x="138" y="185.2" font-size="3.2" text-anchor="end">Lyon</text>
<text class="pm" x="74" y="200" font-size="9" text-anchor="middle" fill="{R}" style="fill:{R}" transform="rotate(-1.5 74 200)">Joyeux Noël !</text>
</svg>'''
open('bon-cadeau-gael-faye.svg','w').write(svg)
open('page.html','w').write(f'<!doctype html><meta charset=utf-8><style>@page{{size:148mm 210mm;margin:0}}html,body{{margin:0}}svg{{display:block}}</style>{svg}')
