"""Draws the three SVGs on the profile page. Needs Pillow. Run: python3 assets/build.py"""
import random
from html import escape
from pathlib import Path
from PIL import Image, ImageEnhance

here = Path(__file__).parent
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
BG, LINE, TEXT, DIM, RED, GREEN, BLUE = "#0d1117", "#30363d", "#e6edf3", "#8b949e", "#ff6b5e", "#3fb950", "#a5d6ff"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(name, w, h, label, css, body):
    (here / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label, quote=True)}">'
        f"<style>{css}{STILL}</style>"
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{BG}" stroke="{LINE}"/>{body}</svg>\n')


def pixels(size, cell, x0, y0):
    img = Image.open(here / "avatar.png").convert("RGB").crop((60, 40, 400, 380))
    img = ImageEnhance.Brightness(img).enhance(1.12)
    img = img.resize((size, size), Image.BOX).quantize(20, method=Image.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    out = []
    for y in range(size):
        x = 0
        while x < size:
            c, run = img.getpixel((x, y)), 1
            while x + run < size and img.getpixel((x + run, y)) == c:
                run += 1
            out.append(f'<rect x="{x0+x*cell}" y="{y0+y*cell}" width="{run*cell}" height="{cell}" fill="#{c[0]:02x}{c[1]:02x}{c[2]:02x}"/>')
            x += run
    return "".join(out)


def player():
    rows = [("MAIN QUEST", "Run things where they don't belong!"), ("UNLOCKED", "GTA V on a phone. It actually works!!"),
            ("SIDE QUEST", "Bug hunting in Rocket.Chat and RISC-V"), ("HIGH SCORE", "600+ puzzles cracked, #241 on CodeChef"),
            ("INVENTORY", "TypeScript, Python, Java, C++")]
    bar = "".join(f'<rect class="l" style="animation-delay:{.5+i*.08:.2f}s" x="{398+i*17}" y="102" width="14" height="12" fill="{"#ffd166" if i < 9 else LINE}"/>' for i in range(12))
    out = [f'<text x="306" y="50" class="g">PLAYER 1</text><text x="304" y="88" class="n">ASHUTOSH</text>',
           f'<text x="306" y="114" class="y">LEVEL 3</text>{bar}<text x="614" y="114" class="d">CS @ IIITDM Jabalpur</text>']
    for i, (k, v) in enumerate(rows):
        out.append(f'<g class="l" style="animation-delay:{1.3+i*.25:.2f}s"><text x="306" y="{150+i*26}" class="k">{k}</text><text x="418" y="{150+i*26}" class="v">{escape(v)}</text></g>')
    out.append('<text x="306" y="292" class="g c">&#9654;&#xFE0E; PRESS START TO TEAM UP</text>')
    css = (f"text{{font:15px {MONO};fill:{TEXT}}}.n{{font-size:36px;font-weight:800;letter-spacing:3px}}.g{{fill:{GREEN};font-weight:700}}.y{{fill:#ffd166;font-weight:700}}"
           f".d{{fill:{DIM}}}.k{{fill:{RED};font-weight:700}}.v{{fill:{BLUE}}}.l{{animation:in .3s both}}.c{{animation:blink 1.2s steps(1) infinite}}"
           "@keyframes in{from{opacity:0}}@keyframes blink{60%{opacity:0}}")
    art = f'<clipPath id="r"><rect x="24" y="30" width="258" height="258" rx="10"/></clipPath><g clip-path="url(#r)" shape-rendering="crispEdges">{pixels(43, 6, 24, 30)}</g>'
    svg("player", 820, 320, "Player 1: Ashutosh, level 3, CS at IIITDM Jabalpur. " + " ".join(f"{k.capitalize()}: {v}" for k, v in rows), css, art + "".join(out))


def title(name, sub):
    return f'<text x="20" y="34" class="t">{escape(name)}</text><text x="20" y="55" class="s">{escape(sub)}</text>'


CARD = f".t{{font:600 18px {SANS};fill:{TEXT}}}.s{{font:13px {SANS};fill:{DIM}}}"


def game():
    rnd = random.Random(6)

    def skyline(base, lo, hi, step, colour, windows):
        one = []
        for x in range(0, 320, step):
            h = rnd.randrange(lo, hi, 4)
            one.append(f'<rect x="{x}" y="{base-h}" width="{step-2}" height="{h}" fill="{colour}"/>')
            if windows:
                one += [f'<rect x="{x+wx}" y="{base-h+wy}" width="3" height="3" fill="#ffd166"/>' for wx in range(4, step - 6, 7) for wy in range(5, h - 4, 8) if rnd.random() < .4]
        s = "".join(one)
        return s + f'<g transform="translate(320 0)">{s}</g>'

    def palm(x):
        return (f'<g transform="translate({x} 0)" fill="#1b1030"><rect x="0" y="118" width="4" height="42"/><rect x="-12" y="114" width="28" height="4"/>'
                '<rect x="-16" y="118" width="8" height="4"/><rect x="12" y="118" width="8" height="4"/><rect x="-6" y="110" width="16" height="4"/></g>')
    palms = "".join(palm(x) for x in (40, 150, 262))
    sky = "".join(f'<rect x="45" y="{72+i*14}" width="320" height="14" fill="{c}"/>' for i, c in enumerate(("#2b1b52", "#4a2468", "#7a2f73", "#b13f6e", "#e35d5b", "#f98e52", "#ffb457")))
    dashes = "".join(f'<rect x="{x}" y="181" width="22" height="3" fill="#f4d58d"/>' for x in range(0, 720, 40))
    car = ('<g class="car"><rect x="178" y="166" width="52" height="10" fill="#e5383b"/><rect x="188" y="157" width="28" height="9" fill="#ba181b"/>'
           '<rect x="192" y="159" width="9" height="6" fill="#bde0fe"/><rect x="204" y="159" width="9" height="6" fill="#bde0fe"/><rect x="228" y="168" width="3" height="4" fill="#fff3b0"/>'
           '<rect x="184" y="174" width="9" height="7" fill="#0b0b0f"/><rect x="214" y="174" width="9" height="7" fill="#0b0b0f"/></g>')
    pad = ('<g fill="#fff" fill-opacity=".16" stroke="#fff" stroke-opacity=".5"><circle cx="82" cy="164" r="17"/><circle cx="86" cy="161" r="7"/>'
           '<circle cx="330" cy="177" r="7"/><circle cx="346" cy="163" r="7"/><circle cx="314" cy="163" r="7"/><circle cx="330" cy="149" r="7"/></g>')
    body = (title("Vulkan-GTA-V", "GTA V in your pocket. Yes, really!")
            + '<rect x="33" y="66" width="344" height="136" rx="16" fill="#1c2128" stroke="#484f58"/><clipPath id="scr"><rect x="45" y="72" width="320" height="124" rx="7"/></clipPath>'
            + f'<g clip-path="url(#scr)" shape-rendering="crispEdges">{sky}<circle cx="262" cy="134" r="24" fill="#ffe08a"/>'
            + f'<g transform="translate(45 0)"><g class="far">{skyline(162, 20, 62, 32, "#5b2a63", 0)}</g><g class="near">{skyline(162, 10, 44, 40, "#2a1840", 1)}</g>'
            + f'<g class="trees">{palms}<g transform="translate(320 0)">{palms}</g></g></g>'
            + f'<rect x="45" y="160" width="320" height="36" fill="#23232b"/><g transform="translate(45 0)"><g class="road">{dashes}</g></g>{car}</g>{pad}<circle cx="39" cy="134" r="2.5" fill="#484f58"/>')
    css = (CARD + ".far{animation:go 40s linear infinite}.near{animation:go 18s linear infinite}.trees{animation:go 7s linear infinite}.road{animation:dash .45s linear infinite}.car{animation:bob .5s steps(2) infinite}"
           "@keyframes go{to{transform:translateX(-320px)}}@keyframes dash{to{transform:translateX(-40px)}}@keyframes bob{50%{transform:translateY(-1px)}}")
    svg("vulkan-gta-v", 410, 220, "Vulkan-GTA-V: GTA V in your pocket. Yes, really!", css, body)


def law():
    def bubble(x, y, w, fill, text, colour, delay, extra=""):
        return (f'<g class="m" style="animation-delay:{delay}s"><rect x="{x}" y="{y}" width="{w}" height="27" rx="13" fill="{fill}"/>'
                f'<text x="{x+w/2}" y="{y+18}" text-anchor="middle" class="b" fill="{colour}">{escape(text)}</text>{extra}</g>')
    body = (title("Legal Saathi", "Ask Indian law anything! English, हिन्दी, தமிழ், ગુજરાતી")
            + bubble(158, 70, 232, "#1f6feb", "What is the punishment for theft?", "#fff", .4)
            + bubble(20, 103, 222, "#21262d", "That's Section 303 of the BNS!", TEXT, 1.4)
            + bubble(144, 142, 246, "#1f6feb", "What is the best recipe for biryani?", "#fff", 2.8)
            + bubble(20, 175, 250, "#21262d", "No biryani in the law books, sorry!", TEXT, 3.8))
    css = CARD + f".b{{font:13px {SANS}}}.m{{animation:pop .35s both}}@keyframes pop{{from{{opacity:0;transform:translateY(6px)}}}}"
    svg("legal-saathi", 410, 220, "Legal Saathi: ask Indian law anything, in English, Hindi, Tamil or Gujarati. It names the section for theft, and has no biryani recipe.", css, body)


player(); game(); law()
