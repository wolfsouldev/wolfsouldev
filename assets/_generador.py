import random, os
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT+"/assets",exist_ok=True)
os.makedirs(OUT+"/.github/workflows",exist_ok=True)

TITLE="'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO="'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
PANEL="#0B1023"; CYAN="#22D3EE"; PURPLE="#A855F7"; PINK="#EC4899"; TEXT="#CBD5E1"; MUTED="#64748B"; GREEN="#22C55E"

def stars(n,W,H,seed):
    random.seed(seed); out=[]
    for _ in range(n):
        x=random.uniform(0,W); y=random.uniform(0,H)
        r=random.choice([0.5,0.7,0.9,1.1,1.4,1.8])
        c=random.choice(["#FFFFFF"]*6+["#A5F3FC","#F5D0FE"])
        d=random.uniform(2,6); b=random.uniform(0,6); lo=random.uniform(0.1,0.4)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="0.7"><animate attributeName="opacity" values="{lo:.2f};1;{lo:.2f}" dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/></circle>')
    return "\n".join(out)

def save(name,svg):
    open(f"{OUT}/assets/{name}","w",encoding="utf-8").write(svg)

# ---------------- HEADER ----------------
W,H=1200,420
css_header = """
.f1{animation:up 1s ease-out .2s both}
.f2{animation:up 1s ease-out .5s both}
.f3{animation:up 1s ease-out .8s both}
.f4{animation:up 1s ease-out 1.1s both}
@keyframes up{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
.blink{animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.neb{animation:neb 9s ease-in-out infinite alternate}
.neb2{animation:neb 13s ease-in-out infinite alternate-reverse}
@keyframes neb{from{opacity:.3}to{opacity:.75}}
.float{animation:float 6s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-10px)}}
.shoot{opacity:0}
.s1{animation:s1 7s linear infinite}
.s2{animation:s2 9s linear 2.5s infinite}
.s3{animation:s3 11s linear 5s infinite}
@keyframes s1{0%{transform:translate(720px,-30px);opacity:0}3%{opacity:1}14%{transform:translate(400px,98px);opacity:0}100%{transform:translate(400px,98px);opacity:0}}
@keyframes s2{0%{transform:translate(1150px,40px);opacity:0}3%{opacity:1}12%{transform:translate(850px,160px);opacity:0}100%{transform:translate(850px,160px);opacity:0}}
@keyframes s3{0%{transform:translate(500px,-20px);opacity:0}3%{opacity:1}10%{transform:translate(250px,80px);opacity:0}100%{transform:translate(250px,80px);opacity:0}}
"""
def shoot(cls):
    return f'<g class="shoot {cls}"><line x1="0" y1="0" x2="160" y2="-64" stroke="url(#tail)" stroke-width="2" stroke-linecap="round"/><circle r="2.2" fill="#fff" filter="url(#glow)"/></g>'

def corners(W,H,c=CYAN):
    s=22; m=18
    return f'''<g stroke="{c}" stroke-opacity=".55" stroke-width="2" fill="none">
<path d="M{m},{m+s} V{m} H{m+s}"/><path d="M{W-m-s},{m} H{W-m} V{m+s}"/>
<path d="M{m},{H-m-s} V{H-m} H{m+s}"/><path d="M{W-m-s},{H-m} H{W-m} V{H-m-s}"/></g>'''

moon_path="M-250,0 a250,62 0 1,0 500,0 a250,62 0 1,0 -500,0"
header=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<radialGradient id="fp"><stop offset="0" stop-color="#A855F7" stop-opacity=".55"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></radialGradient>
<radialGradient id="fc"><stop offset="0" stop-color="#22D3EE" stop-opacity=".4"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<radialGradient id="fk"><stop offset="0" stop-color="#EC4899" stop-opacity=".5"/><stop offset="1" stop-color="#EC4899" stop-opacity="0"/></radialGradient>
<radialGradient id="fs"><stop offset="0" stop-color="#F59E0B" stop-opacity=".7"/><stop offset="1" stop-color="#F59E0B" stop-opacity="0"/></radialGradient>

<radialGradient id="space" cx="30%" cy="40%" r="90%"><stop offset="0" stop-color="#141A3D"/><stop offset=".55" stop-color="#0A0E24"/><stop offset="1" stop-color="#03040C"/></radialGradient>
<filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="planet" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#F0ABFC"/><stop offset=".45" stop-color="{PURPLE}"/><stop offset="1" stop-color="#1E0B3B"/></radialGradient>
<radialGradient id="moon" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#E0F2FE"/><stop offset="1" stop-color="#0E7490"/></radialGradient>
<linearGradient id="n1" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="n2" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="tail" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="160" y2="-64"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="ring" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".15"/><stop offset=".5" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".15"/></linearGradient>
<clipPath id="pclip"><circle r="95"/></clipPath>
</defs>
<style>{css_header}</style>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#space)"/>
<circle class="neb" cx="300" cy="120" r="300" fill="url(#fp)"/>
<circle class="neb2" cx="760" cy="360" r="320" fill="url(#fc)"/>
<circle class="neb" cx="1080" cy="60" r="240" fill="url(#fk)"/>
{stars(150,W,H,7)}
{shoot("s1")}{shoot("s2")}{shoot("s3")}

<g transform="translate(975,205)"><g class="float">
<circle r="170" fill="url(#fp)"/>
<path d="M-190,0 A190,40 0 0 1 190,0" fill="none" stroke="url(#ring)" stroke-width="5" transform="rotate(-16)" opacity=".55"/>
<g transform="rotate(-16)"><circle r="12" fill="url(#moon)"><animateMotion dur="14s" repeatCount="indefinite" path="{moon_path}"/></circle></g>
<circle r="95" fill="url(#planet)"/>
<g clip-path="url(#pclip)" opacity=".22"><g>
<rect x="-220" y="-62" width="440" height="9" rx="4" fill="#fff"/>
<rect x="-220" y="-30" width="440" height="15" rx="7" fill="#fff"/>
<rect x="-220" y="8" width="440" height="6" rx="3" fill="#fff"/>
<rect x="-220" y="40" width="440" height="13" rx="6" fill="#fff"/>
<animateTransform attributeName="transform" type="translate" values="-30 0;30 0;-30 0" dur="12s" repeatCount="indefinite"/>
</g></g>
<circle r="95" fill="none" stroke="#F0ABFC" stroke-opacity=".35" stroke-width="2"/>
<path d="M-190,0 A190,40 0 0 0 190,0" fill="none" stroke="url(#ring)" stroke-width="5" transform="rotate(-16)"/>
<g transform="rotate(-16)"><circle r="12" fill="url(#moon)"><animateMotion dur="14s" repeatCount="indefinite" path="{moon_path}"/><animate attributeName="opacity" values="1;0" keyTimes="0;.5" calcMode="discrete" dur="14s" repeatCount="indefinite"/></circle></g>
</g></g>

<g class="f1"><circle class="blink" cx="86" cy="113" r="5" fill="{GREEN}"/>
<text x="102" y="118" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{CYAN}">TRANSMISIÓN ENTRANTE · MATANZAS, CUBA</text></g>
<text class="f2" x="78" y="200" font-family="{TITLE}" font-size="74" font-weight="800" letter-spacing="2" fill="url(#n1)">ALEJANDRO</text>
<text class="f2" x="78" y="274" font-family="{TITLE}" font-size="74" font-weight="800" letter-spacing="2" fill="url(#n2)">FAJARDO</text>
<text class="f3" x="82" y="318" font-family="{TITLE}" font-size="24" fill="{TEXT}">Frontend &amp; Full-Stack Developer</text>
<g class="f4"><text x="82" y="360" font-family="{MONO}" font-size="16" fill="{MUTED}">&gt; construyendo interfaces entre las estrellas<tspan fill="{CYAN}">_<animate attributeName="fill-opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></tspan></text></g>
<text x="{W-40}" y="{H-36}" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTED}">LAT 23.04°N · LON 81.58°W</text>
{corners(W,H)}
</g>
</svg>'''
save("header.svg",header)

# ---------------- DIVIDER ----------------
divider=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="30" viewBox="0 0 1200 30">
<defs>
<linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity="0"/><stop offset=".3" stop-color="{PURPLE}"/><stop offset=".7" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
<filter id="g" x="-50%" y="-300%" width="200%" height="700%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect x="0" y="14.5" width="1200" height="1" fill="url(#l)" opacity=".6"/>
<g filter="url(#g)"><rect x="-120" y="13.5" width="120" height="3" rx="1.5" fill="url(#t)"/><circle cx="0" cy="15" r="3.5" fill="#fff"/>
<animateTransform attributeName="transform" type="translate" values="-20 0;1320 0" dur="5s" repeatCount="indefinite"/></g>
</svg>'''
save("divider.svg",divider)

# ---------------- ABOUT (TERMINAL) ----------------
W,H=1200,450
entries=[
 ("whoami","Alejandro Alberto Fajardo","#FFFFFF",17,"700"),
 ("cat rol.txt","Frontend &amp; Full-Stack Developer · TypeScript · Astro",TEXT,17,"400"),
 ("cat coordenadas.txt","Matanzas, Cuba · Planeta Tierra · Vía Láctea",TEXT,17,"400"),
 ("ls misiones/","jerrys-pixel-icons/   my-portfolio/   ssh/   logscope/   +39 más",CYAN,17,"400"),
 ("echo $LEMA","¡No te preocupes si no entiendes mi código, incluso yo tengo problemas para entenderlo a veces!",PINK,16,"400"),
]
def prompt():
    return f'<tspan fill="{CYAN}">wolfsoul@orbita</tspan><tspan fill="{TEXT}">:</tspan><tspan fill="{PURPLE}">~</tspan><tspan fill="{TEXT}">$ </tspan>'
body=[]; clips=[]; y=96; t=0.6
for i,(cmd,out,col,fs,fw) in enumerate(entries):
    dur=max(0.4,len(cmd)*0.07)
    clips.append(f'<clipPath id="c{i}"><rect x="40" y="{y-22}" width="200" height="32"><animate attributeName="width" from="200" to="900" begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
    body.append(f'<g opacity="0" clip-path="url(#c{i})"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/><text x="50" y="{y}" font-family="{MONO}" font-size="17">{prompt()}<tspan fill="#FFFFFF">{cmd}</tspan></text></g>')
    t2=t+dur+0.25
    body.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t2:.2f}s" fill="freeze"/><text x="50" y="{y+27}" font-family="{MONO}" font-size="{fs}" font-weight="{fw}" fill="{col}">{out}</text></g>')
    t=t2+0.5; y+=62
body.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/><text x="50" y="{y}" font-family="{MONO}" font-size="17">{prompt()}</text><rect x="246" y="{y-15}" width="10" height="19" fill="{CYAN}"><animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')
about=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<clipPath id="win"><rect x="20" y="10" width="1160" height="430" rx="14"/></clipPath>
<linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".6"/><stop offset=".5" stop-color="{PURPLE}" stop-opacity=".4"/><stop offset="1" stop-color="{PINK}" stop-opacity=".6"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".035"/></pattern>
{"".join(clips)}
</defs>
<g clip-path="url(#win)">
<rect x="20" y="10" width="1160" height="430" fill="{PANEL}"/>
<g opacity=".5">{stars(45,1200,450,21)}</g>
<rect x="20" y="10" width="1160" height="44" fill="#10173A"/>
<circle cx="48" cy="32" r="6.5" fill="#FF5F57"/><circle cx="70" cy="32" r="6.5" fill="#FEBC2E"/><circle cx="92" cy="32" r="6.5" fill="#28C840"/>
<text x="600" y="37" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">wolfsoul@orbita: ~/tripulacion</text>
{"".join(body)}
<rect x="20" y="10" width="1160" height="430" fill="url(#scan)"/>
</g>
<rect x="20.5" y="10.5" width="1159" height="429" rx="14" fill="none" stroke="url(#bd)" stroke-width="1.5"/>
</svg>'''
save("about.svg",about)

# ---------------- STACK (SOLAR SYSTEM) ----------------
W,H=1200,540; cx,cy=600,280
orbits=[
 (170,62,22,[("TypeScript","#3178C6",15),("JavaScript","#F7DF1E",13)]),
 (310,118,34,[("Astro","#FF5D01",14),("React","#61DAFB",14),("CSS","#2965F1",12),("HTML","#E34F26",12)]),
 (470,190,50,[("Python","#3776AB",14),("Go","#00ADD8",13),("Git","#F05032",12),("Tailwind","#38BDF8",12),("VS Code","#007ACC",12)]),
]
orb=[]; pl=[]
for rx,ry,dur,items in orbits:
    orb.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#3B4A7A" stroke-width="1.2" stroke-dasharray="4 8"><animate attributeName="stroke-dashoffset" values="0;-120" dur="8s" repeatCount="indefinite"/></ellipse>')
    path=f"M{cx-rx},{cy} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0"
    for k,(name,col,r) in enumerate(items):
        off=dur*k/len(items)
        pl.append(f'''<g><animateMotion dur="{dur}s" begin="-{off:.2f}s" repeatCount="indefinite" path="{path}"/>
<circle r="{r+8}" fill="{col}" opacity=".18"/><circle r="{r}" fill="{col}"/><circle r="{r}" fill="url(#shade)"/>
<text y="{r+20}" text-anchor="middle" font-family="{TITLE}" font-size="14" font-weight="600" fill="#E2E8F0">{name}</text></g>''')
stack=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<radialGradient id="fp"><stop offset="0" stop-color="#A855F7" stop-opacity=".55"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></radialGradient>
<radialGradient id="fc"><stop offset="0" stop-color="#22D3EE" stop-opacity=".4"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<radialGradient id="fk"><stop offset="0" stop-color="#EC4899" stop-opacity=".5"/><stop offset="1" stop-color="#EC4899" stop-opacity="0"/></radialGradient>
<radialGradient id="fs"><stop offset="0" stop-color="#F59E0B" stop-opacity=".7"/><stop offset="1" stop-color="#F59E0B" stop-opacity="0"/></radialGradient>

<radialGradient id="bg" cx="50%" cy="50%" r="70%"><stop offset="0" stop-color="#121A40"/><stop offset="1" stop-color="#04050F"/></radialGradient>
<radialGradient id="sun" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FFF7D6"/><stop offset=".5" stop-color="#FBBF24"/><stop offset="1" stop-color="#EA580C"/></radialGradient>
<radialGradient id="shade" cx="30%" cy="30%" r="80%"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="22"/></filter>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{stars(110,W,H,42)}
{"".join(orb)}
<circle cx="{cx}" cy="{cy}" r="100" fill="url(#fs)"><animate attributeName="r" values="90;120;90" dur="4s" repeatCount="indefinite"/></circle>
<circle cx="{cx}" cy="{cy}" r="46" fill="url(#sun)"/>
<text x="{cx}" y="{cy+8}" text-anchor="middle" font-family="{MONO}" font-size="22" font-weight="700" fill="#7C2D12">&lt;/&gt;</text>
{"".join(pl)}
<text x="40" y="46" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{CYAN}">SISTEMA SOLAR · STACK TECNOLÓGICO</text>
<text x="{W-40}" y="{H-30}" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTED}">órbitas en tiempo real</text>
{corners(W,H)}
</g>
</svg>'''
save("stack.svg",stack)

# ---------------- MISSION CARDS ----------------
missions=[
 ("jerrys-pixel-icons","Extensión de VS Code que reemplaza los","iconos del explorador por un set pixel-art.","JavaScript","#F7DF1E","EN ÓRBITA"),
 ("my-portfolio","Mi portafolio personal: proyectos,","experiencia y contacto en una sola web.","TypeScript","#3178C6","EN ÓRBITA"),
 ("ssh","Proyecto en Go alrededor de SSH","y herramientas de terminal.","Go","#00ADD8","ACTIVA"),
 ("logscope","Herramienta en Python para explorar","y analizar archivos de logs.","Python","#3776AB","ACTIVA"),
]
for n,(name,l1,l2,lang,col,status) in enumerate(missions,1):
    W,H=590,210
    card=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<clipPath id="cl"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{CYAN}" stop-opacity=".09"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<radialGradient id="pl" cx="30%" cy="30%" r="80%"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="#05071A"/></radialGradient>
</defs>
<g clip-path="url(#cl)">
<rect width="{W}" height="{H}" fill="{PANEL}"/>
{stars(30,W,H,100+n)}
<g transform="translate(520,175)"><circle r="68" fill="url(#pl)" opacity=".75"/>
<ellipse rx="105" ry="18" fill="none" stroke="{col}" stroke-opacity=".5" stroke-width="2" transform="rotate(-18)"/>
<animateTransform attributeName="transform" type="translate" values="520 175;520 168;520 175" dur="6s" repeatCount="indefinite"/></g>
<rect x="0" y="-60" width="{W}" height="60" fill="url(#sc)"><animate attributeName="y" values="-60;{H}" dur="4s" repeatCount="indefinite"/></rect>
<text x="28" y="40" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{CYAN}">MISIÓN {n:02d}</text>
<circle cx="418" cy="35" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="430" y="40" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{GREEN}">{status}</text>
<text x="28" y="90" font-family="{TITLE}" font-size="30" font-weight="800" fill="#FFFFFF">{name}</text>
<text x="28" y="124" font-family="{TITLE}" font-size="16" fill="{TEXT}">{l1}</text>
<text x="28" y="148" font-family="{TITLE}" font-size="16" fill="{TEXT}">{l2}</text>
<circle cx="35" cy="182" r="6" fill="{col}"/>
<text x="49" y="187" font-family="{MONO}" font-size="14" fill="{TEXT}">{lang}</text>
<text x="200" y="187" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{CYAN}">ABRIR MISIÓN →</text>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="url(#bd)" stroke-width="1.5" stroke-opacity=".8"/>
</svg>'''
    save(f"mision-{n}.svg",card)

# ---------------- FOOTER ----------------
W,H=1200,280
footer=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<radialGradient id="fp"><stop offset="0" stop-color="#A855F7" stop-opacity=".55"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></radialGradient>
<radialGradient id="fc"><stop offset="0" stop-color="#22D3EE" stop-opacity=".4"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<radialGradient id="fk"><stop offset="0" stop-color="#EC4899" stop-opacity=".5"/><stop offset="1" stop-color="#EC4899" stop-opacity="0"/></radialGradient>
<radialGradient id="fs"><stop offset="0" stop-color="#F59E0B" stop-opacity=".7"/><stop offset="1" stop-color="#F59E0B" stop-opacity="0"/></radialGradient>

<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03040C"/><stop offset="1" stop-color="#0E1435"/></linearGradient>
<radialGradient id="earth" cx="50%" cy="0%" r="60%"><stop offset="0" stop-color="#1E3A8A"/><stop offset=".4" stop-color="#0B1650"/><stop offset="1" stop-color="#030616"/></radialGradient>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{stars(90,W,190,77)}
<g transform="translate(930,0)"><g>
<path d="M0,-28 C10,-18 12,-2 10,14 L-10,14 C-12,-2 -10,-18 0,-28Z" fill="#E2E8F0"/>
<circle cy="-6" r="4.5" fill="{CYAN}" stroke="#0B1023" stroke-width="2"/>
<path d="M-10,4 L-19,19 L-10,14Z" fill="{PINK}"/><path d="M10,4 L19,19 L10,14Z" fill="{PINK}"/>
<path d="M-6,14 L0,34 L6,14Z" fill="#FBBF24"><animate attributeName="d" values="M-6,14 L0,34 L6,14Z;M-6,14 L0,24 L6,14Z;M-6,14 L0,34 L6,14Z" dur=".25s" repeatCount="indefinite"/></path>
<animateTransform attributeName="transform" type="translate" values="0 300;0 -60" dur="7s" repeatCount="indefinite"/>
</g></g>
<circle cx="600" cy="1010" r="830" fill="none" stroke="{CYAN}" stroke-width="10" opacity=".5" filter="url(#glow)"/>
<circle cx="600" cy="1010" r="830" fill="url(#earth)" stroke="{CYAN}" stroke-opacity=".7" stroke-width="1.5"/>
<text x="600" y="78" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="6" fill="{CYAN}">FIN DE LA TRANSMISIÓN</text>
<text x="600" y="122" text-anchor="middle" font-family="{TITLE}" font-size="26" font-weight="700" fill="#FFFFFF">Gracias por visitar mi rincón del universo</text>
<text x="600" y="232" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{MUTED}">WOLFSOULDEV · MATANZAS, CUBA · PLANETA TIERRA</text>
{corners(W,H)}
</g>
</svg>'''
save("footer.svg",footer)
print("ok")
