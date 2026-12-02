#!/usr/bin/env python3
"""Generate the animated README graphics for SFHEP-2026.

Indian flag palette only (no Ashoka Chakra): saffron #FF9933, white #FFFFFF,
India green #138808, navy #000080 for text. Run from the repository root:
    python3 tools/make_svgs.py
"""
import base64, math, os

S, W, G, N = "#FF9933", "#FFFFFF", "#138808", "#000080"
SD = "#C8650A"  # darker saffron for text on white
FONT = "'Times New Roman', Times, 'Liberation Serif', 'TeX Gyre Termes', serif"
OUT = "assets/svg"
os.makedirs(OUT, exist_ok=True)
LOGO = base64.b64encode(open("assets/algoprofessor-logo.png", "rb").read()).decode()

CSS = """<style>
 text{font-family:%s}
 .in{animation:in .8s ease-out backwards}
 @keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
 .pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.2,.9,.3,1.4) backwards}
 @keyframes pop{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:scale(1)}}
 .grow{transform-box:fill-box;transform-origin:left center;animation:grow 1.4s cubic-bezier(.3,.7,.3,1) backwards}
 @keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
 .rise{transform-box:fill-box;transform-origin:bottom center;animation:rise 1s cubic-bezier(.3,.7,.3,1) backwards}
 @keyframes rise{from{transform:scaleY(0)}to{transform:scaleY(1)}}
 .pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.2s ease-in-out infinite}
 @keyframes pulse{0%%,100%%{transform:scale(1)}50%%{transform:scale(1.06)}}
 .march{stroke-dasharray:8 7;animation:march 1.1s linear infinite}
 @keyframes march{to{stroke-dashoffset:-15}}
 .draw{stroke-dasharray:3000;stroke-dashoffset:3000;animation:draw 3s ease-out forwards}
 @keyframes draw{to{stroke-dashoffset:0}}
</style>""" % FONT


def svg(w, h, body, label, defs=""):
    """White card with saffron top band and green bottom band (tricolour), clipped to rounded corners."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><defs><clipPath id="card"><rect width="{w}" height="{h}" rx="16"/>'
            f'</clipPath>{defs}</defs>{CSS}<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{W}"/>'
            f'<rect width="{w}" height="10" fill="{S}"/><rect y="{h-10}" width="{w}" height="10" fill="{G}"/>{body}</g>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="none" stroke="{N}" stroke-opacity=".25" stroke-width="2"/></svg>')


def title(t, y=52):
    return f'<text x="40" y="{y}" font-size="26" font-weight="bold" fill="{N}" class="in">{t}</text>'


def save(name, s):
    open(os.path.join(OUT, name), "w").write(s)
    print("wrote", name, len(s))


# 1 -------------------------------------------------------------- banner
def banner():
    w, h = 1000, 260
    b = (f'<rect y="10" width="{w}" height="70" fill="{S}" opacity=".16"/>'
         f'<rect y="{h-80}" width="{w}" height="70" fill="{G}" opacity=".12"/>')
    for i, c in enumerate((S, G)):
        y = 200 + i * 16
        b += (f'<path d="M0 {y} Q250 {y-22} 500 {y} T1000 {y}" stroke="{c}" stroke-width="8" fill="none" opacity=".35">'
              f'<animate attributeName="d" dur="{5+i}s" repeatCount="indefinite" values="M0 {y} Q250 {y-22} 500 {y} T1000 {y};'
              f'M0 {y} Q250 {y+22} 500 {y} T1000 {y};M0 {y} Q250 {y-22} 500 {y} T1000 {y}"/></path>')
    b += (f'<g class="pop"><rect x="30" y="44" width="210" height="140" rx="12" fill="{W}" stroke="{S}" stroke-width="3"/>'
          f'<image x="44" y="54" width="182" height="120" xlink:href="data:image/png;base64,{LOGO}"/></g>'
          f'<text x="268" y="62" font-size="16" font-weight="bold" fill="{SD}" letter-spacing="3" class="in">A TOP-LEVEL POLICY DOCUMENT · AP/POL/2026/01</text>'
          f'<g clip-path="url(#tc)"><text x="266" y="112" font-size="38" font-weight="bold" fill="{N}">Skill-First Higher Education</text>'
          f'<text x="266" y="152" font-size="38" font-weight="bold" fill="{N}">Policy Framework <tspan fill="{S}">20</tspan><tspan fill="{G}">26</tspan></text></g>'
          f'<rect x="266" y="164" width="0" height="4" fill="{S}"><animate attributeName="width" values="0;330;330" keyTimes="0;.4;1" dur="7s" repeatCount="indefinite"/></rect>'
          f'<rect x="596" y="164" width="0" height="4" fill="{G}"><animate attributeName="width" values="0;0;330;330" keyTimes="0;.4;.7;1" dur="7s" repeatCount="indefinite"/></rect>'
          f'<text x="268" y="194" font-size="18" font-style="italic" fill="{N}" class="in" style="animation-delay:.6s">Policies I–IV · Three-Layer Teaching · Curriculum &amp; Assessment Engineering</text>'
          f'<text x="268" y="222" font-size="16" fill="{G}" font-weight="bold" class="in" style="animation-delay:1s">Dr. S. Satyanarayana Policy Consulting · AlgoProfessor</text>')
    defs = ('<clipPath id="tc"><rect x="266" y="76" height="90" width="0"><animate attributeName="width" values="0;700;700" '
            'keyTimes="0;.4;1" dur="7s" repeatCount="indefinite"/></rect></clipPath>')
    save("banner.svg", svg(w, h, b, "Skill-First Higher Education Policy Framework 2026", defs))


# 2 -------------------------------------------------------------- stats
def stats():
    items = [("100", "marks from skill"), ("8", "projects per graduate"), ("3", "teaching layers"), ("21", "AI &amp; language courses"),
             ("15 h", "studio per week"), ("5", "problem lenses"), ("0", "new syllabi needed")]
    w, cw, gap = 1000, 130, 10
    b = ""
    cols = [S, N, G]
    for i, (n, l) in enumerate(items):
        x = 15 + i * (cw + gap)
        c = cols[i % 3]
        b += (f'<g class="pop" style="animation-delay:{i*.15:.2f}s"><rect x="{x}" y="22" width="{cw}" height="104" rx="12" fill="{W}" stroke="{c}" stroke-width="3"/>'
              f'<rect x="{x}" y="22" width="{cw}" height="9" rx="4" fill="{c}"/>'
              f'<text x="{x+cw/2}" y="82" text-anchor="middle" font-size="38" font-weight="bold" fill="{c if c!=S else SD}">{n}</text>'
              f'<text x="{x+cw/2}" y="108" text-anchor="middle" font-size="14" fill="{N}">{l}</text></g>')
    save("stats_animated.svg", svg(w, 148, b, "100 marks from skill, 8 projects, 3 layers, 21 courses, 15 h studio, 5 lenses, 0 new syllabi"))


# 3 -------------------------------------------------------------- policy stack (house)
def stack():
    w, h = 1000, 470
    b = title("The SFHEP-2026 policy stack")
    b += (f'<polygon points="60,165 500,72 940,165" fill="{S}" class="pop"/>'
          f'<text x="500" y="145" text-anchor="middle" font-size="22" font-weight="bold" fill="{W}" class="in" style="animation-delay:.4s">Industry-Ready, Responsible AI Graduate</text>')
    pil = [("I", "Learn by Morning,", "Build by Evening", "TIME", N), ("II", "EXPLORE", "Framework", "PROBLEMS", G),
           ("III", "Examination", "Reform", "ASSESSMENT", SD), ("IV", "Enterprise AI &amp;", "Languages", "CONTENT", N)]
    for i, (n, a, c2, role, col) in enumerate(pil):
        x = 75 + i * 218
        b += (f'<g class="rise" style="animation-delay:{.5+i*.25:.2f}s"><rect x="{x}" y="178" width="196" height="170" rx="6" fill="{W}" stroke="{col}" stroke-width="3"/>'
              f'<rect x="{x}" y="178" width="196" height="36" rx="6" fill="{col}"/>'
              f'<text x="{x+98}" y="203" text-anchor="middle" font-size="18" font-weight="bold" fill="{W}">Policy {n}</text>'
              f'<text x="{x+98}" y="248" text-anchor="middle" font-size="17" font-weight="bold" fill="{N}">{a}</text>'
              f'<text x="{x+98}" y="270" text-anchor="middle" font-size="17" font-weight="bold" fill="{N}">{c2}</text>'
              f'<text x="{x+98}" y="320" text-anchor="middle" font-size="16" font-weight="bold" fill="{col}">{role}</text></g>')
    for j, (t, fill, tc) in enumerate([("Three-Layer Teaching: Foundation → Application → Real-Time Product", "#FFF1E3", N),
                                       ("Curriculum Engineering · Digital Evidence Platform · Governance &amp; Metrics", "#E7F4E5", N),
                                       ("NEP 2020 · UGC credits &amp; ABC · NBA/NAAC OBE · DPDP Act 2023", N, W)]):
        y = 360 + j * 30
        b += (f'<g class="grow" style="animation-delay:{1.6+j*.25:.2f}s"><rect x="60" y="{y}" width="880" height="26" rx="4" fill="{fill}" stroke="{S if j==0 else G}" stroke-width="1.5"/>'
              f'<text x="500" y="{y+18}" text-anchor="middle" font-size="15" font-weight="bold" fill="{tc}">{t}</text></g>')
    save("policy_stack_animated.svg", svg(w, h, b, "Policy stack: Policies I to IV on the three-layer mechanism, curriculum engineering and national regulation"))


# 4 -------------------------------------------------------------- three layers
def layers():
    w, h = 1000, 400
    b = title("The Three-Layer Teaching Mechanism")
    lay = [("FOUNDATION", "principles and reasons · 9–11 AM theory", "#FFF1E3", S, N, 330, 390, 610),
           ("APPLICATION", "practice on real data · 11 AM–1 PM lab", W, N, N, 250, 330, 470),
           ("REAL-TIME PRODUCT", "deployed feature · 2–5 PM studio", G, G, W, 160, 250, 300)]
    for i, (nm, sub, fill, stroke, tc, ytop, ybot, wd) in enumerate(lay):
        top_w = wd - 140 if i < 2 else 40
        x0, x1 = 380 - wd / 2, 380 + wd / 2
        t0, t1 = 380 - top_w / 2, 380 + top_w / 2
        b += (f'<g class="rise" style="animation-delay:{.3+i*.5:.2f}s"><polygon points="{x0},{ybot} {x1},{ybot} {t1},{ytop} {t0},{ytop}" '
              f'fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
              f'<text x="380" y="{(ytop+ybot)/2+ (4 if i<2 else 18)}" text-anchor="middle" font-size="{17 if i<2 else 14}" font-weight="bold" fill="{tc}">{nm}</text></g>')
        b += (f'<g class="in" style="animation-delay:{.6+i*.5:.2f}s"><circle cx="700" cy="{ybot-40}" r="12" fill="{stroke}"/>'
              f'<text x="722" y="{ybot-44}" font-size="17" font-weight="bold" fill="{N}">{nm.title()}</text>'
              f'<text x="722" y="{ybot-24}" font-size="14" fill="{N}">{sub}</text></g>')
    b += (f'<path d="M660 360 L660 130" stroke="{S}" stroke-width="3" fill="none" marker-end="url(#ar)" class="draw"/>'
          f'<text x="650" y="120" text-anchor="end" font-size="13" fill="{SD}" font-style="italic">Bloom level &amp; ownership</text>')
    defs = f'<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{S}"/></marker>'
    save("three_layer_animated.svg", svg(w, h, b, "Three layers: Foundation, Application, Real-Time Product", defs))


# 5 -------------------------------------------------------------- EXPLORE ladder
def explore():
    w, h = 1000, 340
    b = title("Policy II · EXPLORE: eight semesters, eight real projects")
    names = ["Community digitisation", "Public services", "AI for social good", "Predictive engine",
             "Data pipeline", "Conversational AI", "Embodied AI", "Capstone product"]
    xs = [40 + i * 116 for i in range(8)]
    ys = [262 - i * 20 for i in range(8)]
    path = "M" + " L".join(f"{x+40} {y}" for x, y in zip(xs, ys))
    b += f'<path d="{path}" stroke="{S}" stroke-width="3" fill="none" class="march"/>'
    for i, (x, y) in enumerate(zip(xs, ys)):
        c = [S, N, G][i % 3]
        roman = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"][i]
        b += (f'<g class="pop" style="animation-delay:{.3+i*.2:.2f}s"><rect x="{x}" y="{y-30}" width="80" height="60" rx="8" fill="{W}" stroke="{c}" stroke-width="3"/>'
              f'<text x="{x+40}" y="{y-4}" text-anchor="middle" font-size="20" font-weight="bold" fill="{c if c!=S else SD}">E{i+1}</text>'
              f'<text x="{x+40}" y="{y+18}" text-anchor="middle" font-size="12" fill="{N}">Sem {roman}</text></g>'
              f'<text x="{x+40}" y="{y+52}" text-anchor="middle" font-size="12" fill="{N}" class="in" style="animation-delay:{.5+i*.2:.2f}s">{names[i]}</text>')
    b += f'<circle r="8" fill="{G}" stroke="{N}" stroke-width="2"><animateMotion dur="6s" begin="2s" repeatCount="indefinite" path="{path}"/></circle>'
    save("explore_animated.svg", svg(w, h, b, "EXPLORE ladder E1 to E8 across semesters I to VIII"))


# 6 -------------------------------------------------------------- 100 marks
def marks():
    w, h = 1000, 380
    cx, cy, r, sw = 230, 205, 120, 58
    C = 2 * math.pi * r
    b = title("Policy III · 100 marks, all from demonstrated skill")
    data = [("A. Skill Mastery Labs", 25, S, N), ("B. Kaggle &amp; Open Competitions", 15, N, W),
            ("C. Industry Skill Evaluation", 10, "#0E6B06", W), ("D. Hackathon &amp; Product", 50, G, W)]
    off = 0
    for i, (nm, v, col, tc) in enumerate(data):
        ln = C * v / 100
        b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="0 {C:.1f}" '
              f'stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})"><animate attributeName="stroke-dasharray" '
              f'from="0 {C:.1f}" to="{ln-3:.1f} {C-ln+3:.1f}" dur="1s" begin="{.3+i*.4:.2f}s" fill="freeze"/></circle>')
        mid = (off + ln / 2) / C * 2 * math.pi - math.pi / 2
        b += (f'<text x="{cx+r*math.cos(mid):.1f}" y="{cy+r*math.sin(mid)+7:.1f}" text-anchor="middle" font-size="20" font-weight="bold" '
              f'fill="{tc}" opacity="0">{v}<animate attributeName="opacity" to="1" dur=".3s" begin="{.9+i*.4:.2f}s" fill="freeze"/></text>')
        off += ln
        y = 120 + i * 62
        b += (f'<g class="in" style="animation-delay:{.4+i*.4:.2f}s"><rect x="450" y="{y-18}" width="24" height="24" rx="5" fill="{col}"/>'
              f'<text x="486" y="{y}" font-size="20" font-weight="bold" fill="{N}">{nm}</text>'
              f'<text x="950" y="{y}" text-anchor="end" font-size="22" font-weight="bold" fill="{SD}">{v}</text></g>'
              f'<rect x="486" y="{y+10}" width="464" height="9" rx="4" fill="#EBEBF7"/>'
              f'<rect class="grow" style="animation-delay:{.5+i*.4:.2f}s" x="486" y="{y+10}" width="{464*v/50:.0f}" height="9" rx="4" fill="{col}"/>')
    b += (f'<g class="pulse"><text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="48" font-weight="bold" fill="{N}">100</text>'
          f'<text x="{cx}" y="{cy+34}" text-anchor="middle" font-size="15" fill="{SD}" letter-spacing="3">MARKS</text></g>')
    save("marks_animated.svg", svg(w, h, b, "100 marks: A 25, B 15, C 10, D 50"))


# 7 -------------------------------------------------------------- system architecture
def architecture():
    w, h = 1000, 420
    b = title("System architecture: five engines, one evidence platform")
    b += (f'<g class="in"><rect x="40" y="76" width="920" height="40" rx="6" fill="{N}"/>'
          f'<text x="500" y="102" text-anchor="middle" font-size="16" font-weight="bold" fill="{W}">GOVERNANCE · Academic Council · Policy Cell · HoD · Examination Cell · Industry Board</text></g>')
    eng = [("Curriculum", "Policy IV"), ("Pedagogy", "3 layers"), ("Time", "Policy I"), ("Problem", "Policy II"), ("Assessment", "Policy III")]
    for i, (a, c2) in enumerate(eng):
        x = 40 + i * 186
        b += (f'<g class="pop" style="animation-delay:{.4+i*.15:.2f}s"><rect x="{x}" y="146" width="170" height="82" rx="8" fill="#FFF1E3" stroke="{S}" stroke-width="2.5"/>'
              f'<text x="{x+85}" y="180" text-anchor="middle" font-size="18" font-weight="bold" fill="{N}">{a} Engine</text>'
              f'<text x="{x+85}" y="206" text-anchor="middle" font-size="14" fill="{SD}">{c2}</text></g>'
              f'<line x1="{x+85}" y1="116" x2="{x+85}" y2="146" stroke="{N}" stroke-width="2" class="march"/>'
              f'<line x1="{x+85}" y1="228" x2="{x+85}" y2="262" stroke="{G}" stroke-width="2" class="march"/>')
    b += (f'<g class="grow" style="animation-delay:1.3s"><rect x="40" y="262" width="920" height="44" rx="6" fill="#E7F4E5" stroke="{G}" stroke-width="2"/>'
          f'<text x="500" y="290" text-anchor="middle" font-size="16" font-weight="bold" fill="{N}">DIGITAL EVIDENCE PLATFORM · GitHub org · auto-grader · AI-use logs · e-Portfolio · Skill Passport</text></g>'
          f'<line x1="500" y1="306" x2="500" y2="330" stroke="{G}" stroke-width="2" class="march"/>'
          f'<g class="grow" style="animation-delay:1.6s"><rect x="40" y="330" width="920" height="40" rx="6" fill="{G}"/>'
          f'<text x="500" y="356" text-anchor="middle" font-size="16" font-weight="bold" fill="{W}">ANALYTICS · CO/PO attainment · Skill Attainment Index · KPI dashboard · NBA/NAAC</text></g>'
          f'<path d="M960 350 Q990 350 990 230 Q990 96 960 96" stroke="{S}" stroke-width="3" fill="none" class="march"/>')
    save("architecture_animated.svg", svg(w, h, b, "System architecture: governance, five engines, evidence platform, analytics"))


# 8 -------------------------------------------------------------- skill horizon
def horizon():
    w, h = 1000, 300
    b = title("Skill horizon 2026–2035")
    waves = [("Wave 1 · 2026–2028", "Agentic &amp; cloud-native", "RAG · agents · MLOps · Kubernetes", S, W),
             ("Wave 2 · 2029–2031", "AI-native systems &amp; trust", "agent evaluation · governance · AI security", W, N),
             ("Wave 3 · 2032–2035", "Autonomous, quantum-safe &amp; edge", "embodied AI · digital twins · post-quantum", G, W)]
    for i, (a, c2, d, fill, tc) in enumerate(waves):
        x = 40 + i * 310
        b += (f'<g class="pop" style="animation-delay:{.3+i*.4:.2f}s"><rect x="{x}" y="80" width="290" height="140" rx="10" fill="{fill}" stroke="{N if fill==W else fill}" stroke-width="2.5"/>'
              f'<text x="{x+145}" y="118" text-anchor="middle" font-size="18" font-weight="bold" fill="{tc}">{a}</text>'
              f'<text x="{x+145}" y="152" text-anchor="middle" font-size="17" font-weight="bold" fill="{tc}">{c2}</text>'
              f'<text x="{x+145}" y="190" text-anchor="middle" font-size="14" fill="{tc}">{d}</text></g>')
    b += f'<line x1="40" y1="250" x2="960" y2="250" stroke="{N}" stroke-width="3" class="draw"/>'
    for k, yr in enumerate(range(2026, 2036)):
        x = 60 + k * 98
        b += f'<circle cx="{x}" cy="250" r="5" fill="{S if k<3 else (N if k<6 else G)}" class="pop" style="animation-delay:{1.4+k*.08:.2f}s"/><text x="{x}" y="274" text-anchor="middle" font-size="13" fill="{N}">{yr}</text>'
    save("skill_horizon_animated.svg", svg(w, h, b, "Skill horizon 2026 to 2035 in three waves"))


# 9 -------------------------------------------------------------- maturity
def maturity():
    w, h = 1000, 330
    b = title("Institutional maturity model")
    lv = [("L0", "Conventional", "#EBEBF7", N), ("L1", "Pilot", "#FFF1E3", N), ("L2", "Department", S, W),
          ("L3", "Institution", "#E7F4E5", N), ("L4", "Leader", G, W)]
    for i, (a, c2, fill, tc) in enumerate(lv):
        x = 40 + i * 186
        hh = 60 + i * 42
        y = 290 - hh
        b += (f'<g class="rise" style="animation-delay:{.3+i*.25:.2f}s"><rect x="{x}" y="{y}" width="176" height="{hh}" rx="6" fill="{fill}" stroke="{N}" stroke-width="2"/>'
              f'<text x="{x+88}" y="{y+30}" text-anchor="middle" font-size="22" font-weight="bold" fill="{tc}">{a}</text>'
              f'<text x="{x+88}" y="{y+52}" text-anchor="middle" font-size="16" fill="{tc}">{c2}</text></g>')
    save("maturity_animated.svg", svg(w, h, b, "Maturity levels L0 to L4"))


# 10 -------------------------------------------------------------- roadmap
def roadmap():
    w, h = 1000, 340
    b = title("24-month implementation roadmap")
    rows = [("Skill-gap audit &amp; plan", 0, 2, N), ("Statutory approval", 1, 4, N), ("FDP &amp; mentor training", 2, 5, S),
            ("Problem bank &amp; register", 2, 5, S), ("Pilot semester (L1)", 5, 11, G), ("Review &amp; revision", 11, 13, SD),
            ("Scale-up (L2–L3)", 13, 24, G)]
    x0, sc = 270, 28
    for m in range(0, 25, 3):
        b += f'<line x1="{x0+m*sc}" y1="74" x2="{x0+m*sc}" y2="300" stroke="#EBEBF7"/><text x="{x0+m*sc}" y="70" text-anchor="middle" font-size="12" fill="{N}">M{m}</text>'
    for i, (t, s0, e, c) in enumerate(rows):
        y = 90 + i * 30
        b += (f'<text x="{x0-12}" y="{y+16}" text-anchor="end" font-size="15" fill="{N}" class="in" style="animation-delay:{i*.12:.2f}s">{t}</text>'
              f'<rect class="grow" style="animation-delay:{.3+i*.2:.2f}s" x="{x0+s0*sc}" y="{y}" width="{(e-s0)*sc}" height="22" rx="5" fill="{c}"/>')
    save("roadmap_animated.svg", svg(w, h, b, "Roadmap over 24 months"))


# 11 -------------------------------------------------------------- author + contact
def author():
    w, h = 1000, 170
    b = (f'<g transform="translate(78,88)"><circle r="44" fill="{N}"/><circle r="44" fill="none" stroke="{S}" stroke-width="3">'
         f'<animate attributeName="r" values="44;60" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="2.4s" repeatCount="indefinite"/></circle>'
         f'<text y="11" text-anchor="middle" font-size="30" font-weight="bold" fill="{S}">SS</text></g>'
         f'<text x="150" y="44" font-size="14" fill="{G}" font-weight="bold" letter-spacing="2">POLICY AUTHOR</text>'
         f'<g clip-path="url(#ty)"><text x="150" y="80" font-size="30" font-weight="bold" fill="{N}">Dr S Satyanarayana</text></g>'
         f'<text x="150" y="110" font-size="19" font-weight="bold" fill="{SD}" class="in" style="animation-delay:1s">Ph.D., PDF(AI), FARSC</text>'
         f'<text x="150" y="138" font-size="17" fill="{N}" class="in" style="animation-delay:1.3s">Founder, CEO &amp; Chief Agentic AI Scientist, AlgoProfessor AI R&amp;D Solutions</text>')
    defs = ('<clipPath id="ty"><rect x="150" y="50" height="40" width="0"><animate attributeName="width" values="0;0;420;420" '
            'keyTimes="0;.08;.45;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>')
    save("policy_author.svg", svg(w, h, b, "Policy author: Dr S Satyanarayana, Ph.D., PDF(AI), FARSC, Founder, CEO and Chief Agentic AI Scientist, AlgoProfessor AI R&amp;D Solutions", defs))


def contact():
    w, h = 1000, 160
    b = (f'<text x="500" y="66" text-anchor="middle" font-size="26" font-weight="bold" fill="{N}" class="in">Adopt SFHEP-2026 at your university</text>'
         f'<g class="pulse"><rect x="310" y="86" width="380" height="48" rx="24" fill="{S}"/>'
         f'<text x="500" y="118" text-anchor="middle" font-size="22" font-weight="bold" fill="{N}">✉ ceo@algoprofessor.com</text></g>')
    save("contact_animated.svg", svg(w, h, b, "Adopt SFHEP-2026: ceo@algoprofessor.com"))


for fn in (banner, stats, stack, layers, explore, marks, architecture, horizon, maturity, roadmap, author, contact):
    fn()


# 12 -------------------------------------------------------------- 2026-2035 impact
def decade():
    w, h = 1000, 520
    b = title("How SFHEP-2026 helps, 2026 to 2035")
    ph = [("Phase 1 · 2026–2028", "Build &amp; pilot", S, W), ("Phase 2 · 2029–2031", "Scale &amp; trust", W, N), ("Phase 3 · 2032–2035", "Lead &amp; renew", G, W)]
    rows = ["Students", "Institutions", "Industry", "Society"]
    cells = [["Agents, cloud, MLOps;", "first portfolios"], ["First 8-project graduates;", "AI governance &amp; security"], ["Embodied, edge, quantum-safe;", "start-ups &amp; research"],
             ["Pilot L1 → department L2;", "evidence platform"], ["Institution-wide L3;", "live NBA/NAAC evidence"], ["Leader L4; Centre of", "Excellence; peer mentoring"],
             ["FDE-ready interns;", "problems in the register"], ["Employer-rated hires;", "trusted-AI talent"], ["Co-created products;", "R&amp;D partnerships"],
             ["Village &amp; state", "problems digitised"], ["Public dashboards;", "SDG-linked solutions"], ["Thousands of solved", "community problems"]]
    for j, (a, c2, fill, tc) in enumerate(ph):
        x = 170 + j * 272
        b += (f'<g class="pop" style="animation-delay:{.2+j*.3:.2f}s"><rect x="{x}" y="72" width="262" height="54" rx="8" fill="{fill}" stroke="{N if fill==W else fill}" stroke-width="2.5"/>'
              f'<text x="{x+131}" y="95" text-anchor="middle" font-size="16" font-weight="bold" fill="{tc}">{a}</text>'
              f'<text x="{x+131}" y="116" text-anchor="middle" font-size="15" fill="{tc}">{c2}</text></g>')
    for i, r in enumerate(rows):
        y = 140 + i * 78
        b += (f'<g class="in" style="animation-delay:{.8+i*.2:.2f}s"><rect x="30" y="{y+8}" width="128" height="50" rx="8" fill="{N}"/>'
              f'<text x="94" y="{y+39}" text-anchor="middle" font-size="16" font-weight="bold" fill="{W}">{r}</text></g>')
        for j in range(3):
            x = 170 + j * 272
            c1, c2 = cells[i * 3 + j]
            col = [S, N, G][j]
            b += (f'<g class="pop" style="animation-delay:{1.0+i*.2+j*.15:.2f}s"><rect x="{x}" y="{y}" width="262" height="66" rx="8" fill="{W}" stroke="{col}" stroke-width="2"/>'
                  f'<text x="{x+131}" y="{y+29}" text-anchor="middle" font-size="14" fill="{N}">{c1}</text>'
                  f'<text x="{x+131}" y="{y+49}" text-anchor="middle" font-size="14" fill="{N}">{c2}</text></g>')
    b += (f'<line x1="170" y1="470" x2="970" y2="470" stroke="{S}" stroke-width="3" class="march"/>'
          f'<text x="570" y="494" text-anchor="middle" font-size="14" font-style="italic" fill="{SD}">annual skill-horizon review · living problem register · skill-based assessment keep it current</text>'
          f'<circle r="7" fill="{G}" stroke="{N}" stroke-width="2"><animateMotion dur="5s" repeatCount="indefinite" path="M170 470 L970 470"/></circle>')
    save("decade_2026_2035_animated.svg", svg(w, h, b, "How SFHEP-2026 helps students, institutions, industry and society from 2026 to 2035"))

decade()


# 13 -------------------------------------------------------------- chief advisor
def advisor():
    w, h = 1000, 170
    b = (f'<g transform="translate(78,88)"><circle r="44" fill="{G}"/><circle r="44" fill="none" stroke="{S}" stroke-width="3">'
         f'<animate attributeName="r" values="44;60" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="2.4s" repeatCount="indefinite"/></circle>'
         f'<text y="10" text-anchor="middle" font-size="26" font-weight="bold" fill="{W}">CSRP</text></g>'
         f'<text x="150" y="44" font-size="14" fill="{SD}" font-weight="bold" letter-spacing="2">CHIEF ADVISOR</text>'
         f'<g clip-path="url(#tz)"><text x="150" y="80" font-size="30" font-weight="bold" fill="{N}">Dr. C.S.R. Prabhu <tspan font-size="18" font-weight="normal">(Dr. Chivukula Sree Rama Prabhu)</tspan></text></g>'
         f'<text x="150" y="110" font-size="19" font-weight="bold" fill="{G}" class="in" style="animation-delay:1s">Computer Scientist and Author</text>'
         f'<text x="150" y="138" font-size="17" fill="{N}" class="in" style="animation-delay:1.3s">Chief Advisor, AlgoProfessor · Former Director General, National Informatics Centre (NIC), New Delhi (Retd.)</text>')
    defs = ('<clipPath id="tz"><rect x="150" y="50" height="40" width="0"><animate attributeName="width" values="0;0;720;720" '
            'keyTimes="0;.08;.45;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>')
    save("chief_advisor.svg", svg(w, h, b, "Chief Advisor: Dr. C.S.R. Prabhu, Computer Scientist and Author, Chief Advisor AlgoProfessor, former Director General, NIC, New Delhi (Retd.)", defs))

advisor()
