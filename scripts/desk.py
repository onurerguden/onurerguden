"""Compose a self-contained profile scene around the decorated contribution SVG."""

from pathlib import Path
from random import Random

from pixels import label


def render(theme):
    night = theme == "dark"
    rng = Random(42)
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="660" viewBox="0 0 480 220"><title>Onur Ergüden’s desk in İzmir</title>'
    ]
    add = out.append

    def rect(x, y, w, h, c):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')

    def path(d, c):
        add(f'<path d="{d}" fill="{c}"/>')

    def gradient(name, colors, radial=False):
        tag = "radialGradient" if radial else "linearGradient"
        attr = "" if radial else ' x2="0" y2="1"'
        add(f'<{tag} id="{name}"{attr}>')
        for i, c in enumerate(colors):
            add(f'<stop offset="{i / (len(colors) - 1)}" stop-color="{c}"/>')
        add(f"</{tag}>")

    def glow(x, y, w, h, key):
        add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="url(#{key})"/>')

    ink = "#100e23"
    peach = "#ffbb86"
    gradient(
        "wall",
        ["#16132e", "#33244c", "#794967"]
        if night
        else ["#8686c4", "#efaca9", "#ffd698"],
    )
    gradient(
        "sky",
        ["#191644", "#5343a3", "#f58498"]
        if night
        else ["#5295db", "#99e4fb", "#ffdaac"],
    )
    gradient("water", ["#7662bc", "#18225e"] if night else ["#62b6df", "#3663aa"])
    gradient("light", ["#ffca82c0", "#ff805200"], True)
    gradient("aura", ["#9748ffcf", "#6831ff00"], True)
    gradient("desk", ["#b88eac", "#f7cfc3"])
    gradient("glass", ["#fffce2", "#ffce8f", "#f99a72"])
    gradient("os", ["#4125cd", "#bd40fa"])
    add("""<style>
    @keyframes blink{50%{opacity:0}}
    @keyframes doze{50%{transform:translateY(-1px)}}
    @keyframes drift{0%{opacity:0}25%,70%{opacity:1}100%{transform:translate(5px,-9px);opacity:0}}
    @keyframes type{0%,100%{opacity:.15}20%,85%{opacity:1}}
    .line{animation:type 6s steps(4) infinite}
    .cursor{animation:blink 1.3s steps(1) infinite}
    .cat{animation:doze 4s steps(2) infinite}
    .sleep{animation:drift 5s steps(8) infinite}
    </style>""")
    rect(0, 0, 480, 220, "url(#wall)")
    glow(237, 93, 200, 118, "aura")
    # Aegean coast, ferry, moon and window frame
    rect(11, 10, 98, 108, ink)
    rect(15, 14, 90, 98, "url(#sky)")
    for i in range(33):
        rect(
            rng.randrange(16, 103),
            rng.randrange(16, 79),
            1,
            1,
            "#fff4da" if night else "#ffffff60",
        )
    path("M32 26h7v2h3v3h2v7h-2v3h-3v2h-7v-2h-3v-3h-2v-7h2v-3h3z", "#fff4c2")
    if night:
        path("M36 24h9v13h-7v-2h-3v-3h-1v-6h2z", "#2b2367")
    for x, y in [(18, 54), (65, 29), (43, 62)]:
        path(f"M{x} {y}h6v-3h6v-3h12v4h5v2h6v2h-35z", "#ffcdde4f")
    path("M15 73h6v3h6v3h7v-2h8v-4h7v2h6v3h11v-6h12v-6h27v30h-90z", "#594885")
    for x in range(15, 105, 5):
        h = rng.randint(4, 12)
        rect(x, 94 - h, 5, h, "#262253")
        rect(x + 1, 96 - h, 2, 1, peach)
    rect(15, 94, 90, 18, "url(#water)")
    for i in range(22):
        rect(
            rng.randrange(15, 96),
            rng.randrange(94, 112),
            rng.randrange(2, 8),
            1,
            "#ffcbb177",
        )
    path("M25 101h23l-3 3h-17z", ink)
    rect(29, 98, 14, 3, "#fff0d9")
    rect(34, 95, 3, 3, ink)
    for x in range(31, 43, 3):
        rect(x, 99, 2, 1, "#685786")
    rect(57, 13, 4, 100, ink)
    rect(14, 49, 92, 4, ink)
    rect(6, 114, 106, 4, "#a86a69")
    rect(6, 118, 106, 4, ink)
    # Floating shelf, clock and books
    rect(361, 64, 119, 7, ink)
    rect(361, 62, 119, 4, "#ba796c")
    rect(366, 71, 4, 9, ink)
    for i, c in enumerate(
        ["#dc6964", "#f4b361", "#7683cc", "#55c6bd", "#ef9268", "#b88df9"]
    ):
        h = [21, 26, 22, 17, 25, 22][i]
        rect(368 + i * 6, 62 - h, 5, h, c)
        rect(369 + i * 6, 65 - h, 3, 1, "#ffedcd")
        rect(369 + i * 6, 58, 3, 1, ink)
    for size, c in [(15, ink), (12, "#ffe3bb")]:
        add(f'<circle cx="423" cy="32" r="{size}" fill="{c}"/>')
    rect(422, 23, 2, 10, ink)
    rect(422, 32, 8, 2, ink)
    for x, y in [(451, 44), (443, 38), (455, 33), (461, 42), (449, 30)]:
        rect(x, y, 4, 51 - y, "#296466")
        rect(x - 2, y, 8, 5, "#5cbc90")
        rect(x - 2, y, 5, 2, "#a7df96")
    rect(445, 50, 18, 12, "#db745c")
    rect(443, 49, 22, 4, "#ffa56b")
    # Worktop and desk mat
    rect(0, 151, 480, 58, "url(#desk)")
    rect(0, 209, 480, 11, "#754460")
    rect(0, 209, 480, 3, "#fff1de")
    path("M67 154H414L455 205H14Z", "#282337")
    path("M70 155H411L448 203H21Z", "#19172b")
    glow(230, 151, 150, 49, "aura")
    glow(435, 134, 65, 77, "light")
    glow(89, 118, 38, 78, "light")
    rect(90, 60, 3, 95, ink)
    rect(89, 61, 1, 92, "#fff2b3")
    rect(81, 154, 19, 2, ink)
    rect(147, 131, 190, 6, ink)
    rect(147, 131, 190, 2, "#777089")
    for x in (150, 331):
        rect(x, 137, 4, 20, ink)
    rect(237, 105, 12, 27, ink)
    # Monitor and light bar
    rect(151, 37, 202, 82, ink)
    rect(154, 40, 196, 74, "#10132c")
    rect(198, 30, 108, 5, ink)
    rect(200, 34, 104, 1, "#ffe0bb")
    rect(246, 28, 12, 10, ink)
    add(label("ONUR / GITHUB", 163, 49, "#cebbff", 0.8))
    for i, c in enumerate(["#ff9392", "#ffd177", "#87e1bd"]):
        rect(330 + i * 5, 50, 3, 3, c)
    snake = Path(f"assets/contribution-snake-soft-{theme}.svg").read_text()
    if "data-snake-character" not in snake:
        raise ValueError("Expected decorated snake")
    if not night:
        rect(159, 60, 190, 36, "#f1edff")
    add(
        snake.replace("<svg ", '<svg x="159" y="60" ', 1).replace(
            'width="880" height="160"', 'width="190" height="36"'
        )
    )
    add(label("IZMIR", 163, 102, "#97e4dd", 0.75))
    for i in range(5):
        rect(
            311 + i * 6,
            102,
            5,
            5,
            ["#222a4e", "#323673", "#5359a6", "#8298fc", "#b3ebff"][i],
        )
    # Portrait terminal
    rect(99, 38, 59, 105, ink)
    rect(102, 41, 53, 98, "#201d3b")
    rect(102, 41, 53, 8, "#383053")
    for i, c in enumerate(["#ff9392", "#ffd177", "#87e1bd"]):
        rect(105 + i * 4, 44, 2, 2, c)
    for y, name, c in [(55, "> CLAUDE", "#ffab8e"), (95, "> CODEX", "#95ccff")]:
        add(label(name, 106, y, c, 0.84))
        for j in range(5):
            add(f'<g class="line" style="animation-delay:{j * 0.35 - y * 0.05}s">')
            left = 107 + (j % 3) * 3
            rect(
                left,
                y + 11 + j * 4,
                rng.randint(8, 20),
                2,
                ["#ab94f4", "#73d5c6", "#e49ac8"][j % 3],
            )
            rect(left + 22, y + 11 + j * 4, rng.randint(4, 13), 2, "#676083")
            add("</g>")
    add('<g class="cursor">')
    rect(107, 129, 4, 6, "#9affce")
    add("</g>")
    rect(122, 143, 10, 14, ink)
    rect(106, 157, 40, 3, ink)
    # MacBook with purple mountain wallpaper and tiny Dock
    rect(191, 122, 91, 49, ink)
    rect(194, 125, 85, 43, "url(#os)")
    path("M194 129h12v4h8v4h6v5h9v5h12v5h12v4h26v12h-85z", "#6922d2")
    path("M194 139h8v4h10v4h8v6h11v4h21v4h27v7h-85z", "#351391")
    rect(232, 125, 9, 2, ink)
    rect(208, 157, 57, 10, "#eeeaff69")
    for i, app in enumerate(
        ["claudecode", "codex", "antigravity", "t3code", "opencode", "lmstudio"]
    ):
        tile = Path(f"assets/stack/{app}.svg").read_text()
        add(
            tile.replace(
                "<svg ", f'<svg x="{210 + 9 * i}" y="158" width="8" height="8" ', 1
            )
        )
    path("M191 171h91l6 18H185z", "#c0afc3")
    rect(185, 189, 103, 2, "#70617f")
    for j in range(3):
        for i in range(17):
            rect(194 + i * 5, 172 + j * 3, 4, 2, ink)
    rect(219, 182, 34, 6, "#998fa8")
    rect(181, 194, 111, 7, ink)
    rect(184, 194, 105, 1, "#454057")
    # Tablet, mouse, headphones and diffused lamp
    path("M80 171h58l-10 24H65z", "#827594")
    path("M81 172h55l-10 21H69z", ink)
    path("M83 173h48l-9 18H73z", "#30285a")
    path("M83 173h24l-21 18H73z", "#59407a")
    path("M310 183v-7h4v-5h9v2h5v7h3v5h-18v-2z", "#82768d")
    rect(317, 172, 2, 5, ink)
    rect(307, 191, 29, 6, ink)
    rect(376, 101, 3, 51, ink)
    rect(364, 151, 27, 3, ink)
    path(
        "M358 124V105h3v-6h5v-4h22v4h5v6h3v19h-3v-16h-4v-6h-6v-3h-12v3h-6v6h-4v16z", ink
    )
    for x in (357, 386):
        rect(x, 117, 11, 18, ink)
        rect(x + 2, 119, 3, 13, "#403957")
    rect(420, 116, 30, 37, "url(#glass)")
    rect(423, 114, 24, 2, "#fffce2")
    rect(423, 153, 24, 2, "#c47e65")
    rect(434, 137, 3, 13, "#956684")
    rect(435, 146, 1, 2, "white")
    # Sleeping ginger cat
    add('<g class="cat">')
    path("M394 185h-9v-4h9v-7h6v-4h16v4h6v-7h3v3h9v-3h3v15h-4v4h-39z", "#f49a57")
    rect(400, 170, 14, 2, "#ffd088")
    for x in [402, 408, 427, 432]:
        rect(x, 171, 2, 4, "#bb5d45")
    rect(423, 177, 4, 1, ink)
    rect(431, 177, 4, 1, ink)
    rect(418, 182, 15, 4, "#ffe4b5")
    rect(390, 181, 4, 4, "#ffe4b5")
    add('</g><g class="sleep">')
    add(label("Z", 444, 166, "#fff8d0"))
    add("</g></svg>")
    return "".join(out)


if __name__ == "__main__":
    for theme in ("dark", "light"):
        Path(f"assets/desk-{theme}.svg").write_text(render(theme))
