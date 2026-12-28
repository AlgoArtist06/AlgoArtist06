"""Draws the three SVGs on the profile page. Run: python3 assets/build.py"""
import random
from html import escape
from pathlib import Path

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


BUG = ("#......#", ".#.##.#.", ".######.", "##.##.##", "########", ".######.", "#.#..#.#")
SHIP = ("...##...", "..####..", ".######.", "########", "##.##.##")


def sprite(rows, x0, y0, colour, cell=2):
    return "".join(f'<rect x="{x0+x*cell}" y="{y0+y*cell}" width="{cell}" height="{cell}" fill="{colour}"/>'
                   for y, row in enumerate(rows) for x, c in enumerate(row) if c == "#")


def arcade():
    """A 258x258 arcade machine running a bug-hunting game."""
    def r(x, y, w, h, c, extra=""):
        return f'<rect x="{x*6}" y="{y*6}" width="{w*6}" height="{h*6}" fill="{c}"{extra}/>'
    bugs = "".join(f'<g class="b" style="animation-delay:{(i*7+row*3)%15*.55:.2f}s">{sprite(BUG, 66+i*23, 60+row*19, colour)}</g>'
                   for row, colour in enumerate((RED, "#ffd166", GREEN)) for i in range(5))
    stars = "".join(f'<rect x="{x}" y="{y}" width="1.5" height="1.5" fill="#6e7681"/>' for x, y in ((62, 58), (198, 70), (72, 122), (150, 116), (188, 128), (112, 54), (130, 134), (84, 100)))
    ship = f'<g class="ship"><rect class="shot" x="127" y="126" width="3" height="8" fill="#fff"/>{sprite(SHIP, 120, 137, BLUE)}</g>'
    return ("".join((
        r(5, 0, 33, 7, "#7a1216"), r(6, 1, 31, 5, "#ffd166"),                      # sign
        r(6, 7, 31, 20, "#a4161a"), r(6, 7, 1, 20, "#e5383b"), r(36, 7, 1, 20, "#660708"),  # body
        r(8, 8, 27, 18, "#161a1d"), r(9, 9, 25, 16, "#05070a")))                   # screen
        + f'<clipPath id="scr"><rect x="54" y="54" width="150" height="96"/></clipPath><g clip-path="url(#scr)">{stars}<g class="swarm">{bugs}</g>{ship}</g>'
        + "".join((
            r(4, 27, 35, 5, "#e5383b"), r(4, 31, 35, 1, "#7a1216"),                # controls
            r(10, 27, 1, 3, "#c9d1d9"), r(9, 25.3, 3, 2.7, "#ffb3ab"),
            r(24, 28, 2, 2, GREEN), r(28, 28, 2, 2, "#ffd166"), r(32, 28, 2, 2, BLUE),
            r(6, 32, 31, 10, "#a4161a"), r(6, 32, 1, 10, "#e5383b"), r(36, 32, 1, 10, "#660708"),  # base
            r(17, 34, 9, 6, "#161a1d"), r(19, 35, 1, 3, "#ffd166", ' class="c"'), r(23, 35, 1, 3, "#ffd166", ' class="c"'),
            r(5, 42, 33, 1, "#161a1d")))
        + '<text x="129" y="28" text-anchor="middle" class="sign">BUG HUNT</text>')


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
    css += (".sign{font-size:23px;font-weight:800;fill:#7a1216;letter-spacing:2px}.b{animation:hit 8.25s steps(1) infinite}.swarm{animation:march 4s steps(8) infinite alternate}"
            ".ship{animation:move 5s ease-in-out infinite alternate}.shot{animation:fire .7s linear infinite}"
            "@keyframes hit{0%{opacity:0}14%{opacity:1}}@keyframes march{from{transform:translateX(-8px)}to{transform:translateX(18px)}}"
            "@keyframes move{from{transform:translateX(-52px)}to{transform:translateX(52px)}}@keyframes fire{to{transform:translateY(-76px)}}")
    art = f'<g transform="translate(24 30)" shape-rendering="crispEdges">{arcade()}</g>'
    svg("arcade", 820, 320, "An arcade machine running a bug hunting game. Player 1: Ashutosh, level 3, CS at IIITDM Jabalpur. " + " ".join(f"{k.capitalize()}: {v}" for k, v in rows), css, art + "".join(out))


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
