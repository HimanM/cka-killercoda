"""Generate the GitHub Pages site directly from the published course. Python 3.10+."""
import argparse
import copy
import hashlib
import json
import re
import shutil
import sys
import textwrap
import xml.etree.ElementTree as ET
from collections import Counter
from html import escape as esc
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ENGINE = ROOT / "engine"
sys.path.insert(0, str(ENGINE))
import practice  # noqa: E402
if __package__:
    from .roadmap import STAGES
else:
    from roadmap import STAGES

BASE_URL = "https://cka.himanm.com/"
REPO = "https://github.com/HimanM/cka-killercoda"
KILLER = "https://killercoda.com/himan-cka/"
RULES = "https://docs.linuxfoundation.org/tc-docs/certification/certification-resources-allowed"
SITES = {
    "https://kubernetes.io/docs/": ("Kubernetes documentation", "Concepts, tasks, tutorials and command references, including Kustomize."),
    "https://kubernetes.io/blog/": ("Kubernetes blog", "Release notes, changes to features and migration advice."),
    "https://helm.sh/docs/": ("Helm documentation", "Charts, releases, values and Helm command flags."),
    "https://gateway-api.sigs.k8s.io/": ("Gateway API documentation", "Gateway, route and policy resources with examples."),
}
TOPICS = [
    "course-d", "course-w", "course-n", "course-g", "course-s", "course-p",
    "course-a", "course-t", "course-j", "incidents", "network-labs", "gateway-labs",
    "course-b", "course-x", "course-q", "course-m", "course-f", "course-u", "course-k",
]
HOSTS = {
    "kubernetes-kubeadm-2nodes": "Two-node kubeadm",
    "kubernetes-kubeadm-1node-4GB": "Single-node kubeadm",
    "ubuntu-4GB": "Isolated kind cluster",
}


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def courses():
    """Use Killercoda's exact URL paths, backend and step order. Reviews use original prompts."""
    raw = read(ENGINE / "questions.json")
    live = copy.deepcopy(raw)
    practice.enrich(live)
    groups, exercises, sets = {}, {}, {}
    for group in read("structure.json")["items"]:
        slug = group["path"]
        section = read(slug + "/structure.json")
        is_set = slug in ("sets", "reviews")
        if not is_set:
            groups[slug] = section["title"].split(" · ")[-1]
        for item in section["items"]:
            path = slug + "/" + item["path"]
            index = read(path + "/index.json")
            written = slug == "reviews"
            material = []
            for step in index["details"]["steps"]:
                q = step["title"].split(" ")[0]
                row = (raw if written else live)[q]
                prompt = (ROOT / path / step["text"]).read_text().split("<details>", 1)[0]
                if row["prompt"] not in prompt or row["title"] not in (step if is_set else index)["title"]:
                    raise ValueError(f"Regenerate the course before building {path} / {q}")
                material.append(dict(id=q, data=row, text=re.sub(r"(?m)^#### ", "", prompt).strip()))
            lab = dict(path=path, title=index["title"], host=HOSTS[index["backend"]["imageid"]],
                       steps=material, written=written, group=slug)
            if is_set:
                number = int(item["path"].removeprefix("set-"))
                if number in sets:
                    raise ValueError(f"Duplicate set {number}")
                sets[number] = lab
            else:
                if len(material) != 1 or q in exercises:
                    raise ValueError(f"Unexpected steps for {path}")
                exercises[q] = lab
    if set(exercises) != set(raw):
        raise ValueError("Exercise catalogue is incomplete")
    order = list(dict.fromkeys(TOPICS + list(groups)))
    rank = lambda g: order.index(g)
    groups = dict(sorted(groups.items(), key=lambda pair: rank(pair[0])))
    exercises = dict(sorted(exercises.items(), key=lambda pair: rank(pair[1]["group"])))
    return groups, exercises, dict(sorted(sets.items()))


def external(url, text, klass=""):
    return (f'<a class="{klass}" href="{esc(url)}" target="_blank" rel="noopener">'
            f'{esc(text)}{icon("external")}</a>')


def doclink(url, title):
    if not url.startswith(tuple(SITES)) or ".." in url or "\\" in url:
        raise ValueError("Unlisted documentation URL " + url)
    return external(url, title, "doclink")


def load_icons():
    # Embed the actual shapes so the header never depends on a second SVG request.
    source = (HERE / "assets/icons.svg").read_text(encoding="utf-8")
    symbols = ET.fromstring(source.replace(' xmlns="http://www.w3.org/2000/svg"', "", 1))
    icons = {}
    for symbol in symbols:
        shapes = "".join(ET.tostring(node, encoding="unicode") for node in symbol)
        icons[symbol.attrib["id"]] = (
            f'<svg class="icon" aria-hidden="true" viewBox="{symbol.attrib["viewBox"]}">{shapes}</svg>'
        )
    return icons


ICONS = load_icons()


def icon(name):
    return ICONS[name]


def theme_picker():
    choices = "".join(
        f'<button type="button" data-choice="{mode}" aria-pressed="false">'
        f'{icon(symbol)}{mode.title()}{icon("check")}</button>'
        for mode, symbol in (("light", "sun"), ("dark", "moon"), ("auto", "auto"))
    )
    return f"""<div class="theme-picker">
<button id="theme-toggle" type="button" aria-controls="theme-options" aria-expanded="false"
        aria-label="Choose theme" title="Choose theme">{icon("auto")}<span>Auto</span>{icon("down")}</button>
<div id="theme-options" role="group" aria-label="Color theme" hidden>{choices}</div>
</div>"""


def inline(value):
    tokens = re.split(r"(\x60[^\x60\n]+\x60|\*\*[^*\n]+\*\*)", value)
    out = []
    for i, part in enumerate(tokens):
        if i % 2 == 0:
            out.append(esc(part))
        elif part[0] == "*":
            out.append("<strong>" + esc(part[2:-2]) + "</strong>")
        else:
            out.append("<code>" + esc(part[1:-1]) + "</code>")
    return "".join(out)


def block(lang, value):
    label = {"yaml": "YAML", "plain": "Text", "bash": "Shell"}[lang]
    html = esc(value.rstrip("\n"))
    if lang == "yaml":
        html = re.sub(r"(?m)^(\s*(?:- )?)([^#\s][\w./-]*:)", r"\1<b>\2</b>", html)
    elif lang == "bash":
        html = re.sub(r"(?m)^(\s*)([A-Za-z][\w.-]*)(?= |$)", r"\1<b>\2</b>", html)
    return (f'<div class="snippet"><div>{label}<button type="button" data-copy>{icon("copy")}'
            f'<span>Copy</span></button></div><pre tabindex="0"><code>{html}</code></pre></div>')


def markdown(text):
    """The course uses paragraphs, headings, lists, inline spans and code fences. Never evaluate HTML."""
    parts = re.split(r"(?ms)^\x60{3}(\w+)\n(.*?)^\x60{3}[ \t]*$", text)
    out = []
    for n in range(0, len(parts), 3):
        if "\x60\x60\x60" in parts[n]:
            raise ValueError("Unclosed or unrecognized code block")
        if n:
            out.append(block(parts[n - 2], parts[n - 1]))
        for paragraph in parts[n].strip().split("\n\n"):
            if not paragraph:
                continue
            lines = paragraph.splitlines()
            if len(lines) == 1 and lines[0].startswith("### "):
                out.append(f"<h3>{inline(lines[0][4:].strip())}</h3>")
            elif all(re.match(r"^- ", line) for line in lines):
                items = "".join(f"<li>{inline(line[2:].strip())}</li>" for line in lines)
                out.append(f"<ul>{items}</ul>")
            elif all(re.match(r"^\d+\.\s+", line) for line in lines):
                items = "".join(f"<li>{inline(re.sub(r'^\d+\.\s+', '', line).strip())}</li>" for line in lines)
                out.append(f"<ol>{items}</ol>")
            elif len(lines) > 1 and lines[0].endswith(":") and all(re.match(r"^(- |\d+\.\s+)", line) for line in lines[1:]):
                ordered = bool(re.match(r"^\d+\.\s+", lines[1]))
                tag = "ol" if ordered else "ul"
                items = "".join(f"<li>{inline(re.sub(r'^(- |\d+\.\s+)', '', line).strip())}</li>" for line in lines[1:])
                out.append(f"<p>{inline(lines[0])}</p><{tag}>{items}</{tag}>")
            else:
                tag = "h3" if re.fullmatch(r"\*\*[^*\n]+\*\*", paragraph) else "p"
                out.append(f'<{tag}>{inline(paragraph).replace(chr(10), "<br>")}</{tag}>')
    return "".join(out)


def fold(symbol, title, body, klass=""):
    return (f'<details class="{klass}"><summary>{icon(symbol)}{esc(title)}{icon("down")}</summary>'
            f'<div class="answer">{body}</div></details>')


def mode(lab):
    return "Written" if lab["steps"][0]["data"]["mode"] == "decision" else "Hands-on"


def label(kind):
    symbol = "pencil" if kind == "Written" else "terminal"
    return f'<span class="type {symbol}">{icon(symbol)}{kind}</span>'


def save(q):
    return (f'<button class="save" title="Save {q}" type="button" data-save="{q}" '
            f'aria-label="Save {q}" aria-pressed="false">{icon("bookmark")}</button>')


def launch(lab, text="Open in Killercoda", klass="primary"):
    return external(KILLER + "course/" + lab["path"], text, klass)


def row(id_, lab, title, subtitle, keywords, is_set):
    path = "sets/" + str(id_) if is_set else "exercises/" + id_
    key = f"Set {id_}" if is_set else id_
    ids = " ".join(step["id"].lower() for step in lab["steps"])
    return f"""<li class="row" data-key="{key}" data-group="{lab['group']}" data-format="{mode(lab)}"
        data-ids="{ids}" data-search="{esc(keywords.lower())}">
      <a class="question" href="@ROOT@{path}/"><span class="key">{key}</span>
        <span><strong>{esc(title)}</strong><small>{esc(subtitle)}</small></span></a>
      {label(mode(lab))}{launch(lab, "Launch", "go")}{'' if is_set else save(id_)}
    </li>"""


def listing(rows, is_set=False):
    phrase = "Set number or exercise ID" if is_set else "Search by ID or keyword"
    kind = "set" if is_set else "exercise"
    return f"""<section class="catalogue" data-kind="{kind}" aria-label="{kind.title()} list">
      <div class="search">{icon('search')}<input id="search" type="search" aria-label="{phrase}"
        placeholder="{phrase}" autocomplete="off" spellcheck="false" aria-keyshortcuts="/"><kbd>/</kbd></div>
      <div class="toolbar"><div class="filters" aria-label="Format">
        <button data-format="All" aria-pressed="true">All</button>
        <button data-format="Hands-on" aria-pressed="false">Hands-on</button>
        <button data-format="Written" aria-pressed="false">Written</button>
      </div><span role="status">{len(rows)} {kind}s</span></div>
      <ul class="rows {'sets' if is_set else ''}">{''.join(rows)}</ul>
      <p id="empty" hidden>No matches. <a href="./">Clear filters</a></p>
    </section>"""


def hero(title, caption):
    return f"""<div class="hero"><div><h1>{title}</h1><p>{caption}</p></div>
      <img src="@ROOT@assets/cluster.svg" width="304" height="140" alt=""></div>"""



def completion(key):
    return (f'<label class="mark-done"><input type="checkbox" data-done="{key}" '
            f'aria-label="Mark {key} done"><span>Done</span></label>')


class Site:
    def __init__(self, output, base_url=BASE_URL):
        if not re.fullmatch(r"https://[a-zA-Z0-9.-]+(?:/[\w.-]+)*/?", base_url):
            raise ValueError("Provide the public HTTPS URL, optionally with its project path")
        self.base = base_url.rstrip("/") + "/"
        self.output = output
        self.groups, self.exercises, self.sets = courses()
        self.route = [key for _, _, _, keys, _ in STAGES for key in keys.split()]
        if len(set(self.route)) != len(self.route):
            raise ValueError("Repeated roadmap milestone")
        self.counts = Counter(lab["group"] for lab in self.exercises.values())
        self.guide = read(ENGINE / "answers/guide.json")
        self.notes = read(ENGINE / "answers/navigation.json")
        self.help = read(ENGINE / "answers/help.json")
        if set(self.guide["questions"]) != set(self.exercises):
            raise ValueError("Guide page map and exercises differ")
        # The HTML, styles and scripts may have different cache ages on GitHub Pages.
        self.assets = {}
        for filename in ("site.css", "site.js", "theme.js"):
            src = HERE / "assets" / filename
            digest = hashlib.sha256(src.read_bytes()).hexdigest()[:16]
            self.assets[filename] = f"{src.stem}.{digest}{src.suffix}"
        self.pages = []
        self.urls = []

    def metadata(self, path, title):
        canonical = self.base + path
        self.urls.append(canonical)
        image = self.base + "assets/cka-badge.png"
        image_alt = "Astronaut cat beside a Kubernetes badge with CKA Exam Exercises lettering"
        typ = "WebPage"
        if not path:
            typ = "WebSite"
            title = "Certified Kubernetes Administrator labs and mock exams"
            description = (f"Study for the CKA with {len(self.exercises)} exercises and {len(self.sets)} mock exams. "
                           "Launch Killercoda labs and review solutions, YAML, tips and Kubernetes documentation.")
        elif path == "roadmap/":
            typ = "CollectionPage"
            description = ("Work through the five CKA domains with hands-on Kubernetes labs, two timed runs, "
                           "worked solutions and a checklist saved in this browser.")
        elif path == "sets/":
            typ = "CollectionPage"
            description = (f"Choose from {len(self.sets)} CKA mock exams with hands-on cluster tasks or written "
                           "checkpoints. Practice in Killercoda and follow each worked solution.")
        elif path == "docs/":
            description = ("Review CKA exam resources and find allowed Kubernetes, Helm, Kustomize and Gateway API "
                           "documentation. Check the Linux Foundation rules before the exam.")
        else:
            typ = "LearningResource"
            category, key = path.rstrip("/").split("/")
            if category == "sets":
                lab = self.sets[int(key)]
                identifiers = ", ".join(step["id"] for step in lab["steps"])
                description = (f"CKA mock {title}. Practice {len(lab['steps'])} {mode(lab).lower()} tasks "
                               f"({identifiers}) on Killercoda with hints and worked solutions.")
            else:
                lab = self.exercises[key]
                prompt = " ".join(re.sub(r"[`*]", "", lab["steps"][0]["data"]["prompt"]).split())
                description = f"CKA {mode(lab).lower()} exercise {key} · {self.groups[lab['group']]}. {prompt}"
        description = textwrap.shorten(description, 160, placeholder="…")
        title += " · CKA Practice"
        data = {"@context": "https://schema.org", "@type": typ,
                "name": "CKA Practice" if typ == "WebSite" else title,
                "description": description, "url": canonical, "image": image, "inLanguage": "en"}
        if typ == "LearningResource":
            data.update(learningResourceType="Practice exercise", isAccessibleForFree=True)
        structured = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
        return f"""<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="theme-color" content="#1649a6">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="@ROOT@assets/favicon.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="@ROOT@assets/cka.png" sizes="192x192">
<link rel="image_src" href="@ROOT@assets/cka-badge.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CKA Practice">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="768">
<meta property="og:image:height" content="768">
<meta property="og:image:alt" content="{image_alt}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{image_alt}">
<script type="application/ld+json">{structured}</script>"""

    def sitemap(self):
        root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
        for url in self.urls:
            ET.SubElement(ET.SubElement(root, "url"), "loc").text = url
        ET.indent(root)
        ET.ElementTree(root).write(self.output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
        robots = f"User-agent: *\nAllow: /\nSitemap: {self.base}sitemap.xml\n"
        (self.output / "robots.txt").write_text(robots, encoding="utf-8")

    def sidebar(self, section, group):
        def link(path, title, icon_name="", count="", category=None):
            selected = category == group if category is not None else section == path
            key = f' data-topic="{category}"' if category is not None else ""
            active = ' aria-current="page"' if selected else ""
            symbol = icon(icon_name) if icon_name else ""
            return f'<a href="@ROOT@{path}"{key}{active}>{symbol}{esc(title)}<span>{count}</span></a>'
        links = [
            '<h2>Practice</h2>',
            link("", "All exercises", "grid", len(self.exercises), "all"),
            link("roadmap/", "Roadmap", "terminal"),
            link("sets/", "Mock exams", "layers", len(self.sets)),
            link("?topic=saved", "Saved", "bookmark", "0", "saved"),
            link("docs/", "Exam resources", "book"),
            "<h2>Topics</h2>",
        ]
        for slug, name in self.groups.items():
            links.append(link("?topic=" + slug, name, count=self.counts[slug], category=slug))
        return '<nav id="side" aria-label="Practice and topics">' + "".join(links) + "</nav>"

    def page(self, path, title, content, group=None):
        section = path.split("/")[0] + "/" if path.startswith(("sets/", "docs/", "roadmap/")) else ""
        menu = [("", "Exercises"), ("roadmap/", "Roadmap"), ("sets/", "Mock exams"), ("docs/", "Exam resources")]
        nav = "".join('<a href="@ROOT@' + link + '"' + (' aria-current="page"' if section == link else "")
                      + '>' + name + '</a>' for link, name in menu)
        prefix = "../" * path.count("/") or "./"
        body = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{self.metadata(path, title)}
<script src="@ROOT@assets/{self.assets['theme.js']}"></script>
<link rel="stylesheet" href="@ROOT@assets/{self.assets['site.css']}">
<script src="@ROOT@assets/{self.assets['site.js']}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div>
<button class="menu" aria-label="Practice navigation" aria-expanded="false" aria-controls="side">{icon("menu")}</button>
<a class="brand" href="@ROOT@"><img alt="" width="44" height="44" src="@ROOT@assets/cka.png">CKA Practice</a>
<nav aria-label="Main">{nav}</nav>
<a class="guide" aria-label="Field guide" title="PDF field guide for preparation" href="@ROOT@guide.pdf" target="_blank" rel="noopener">{icon("book")}<span>Field guide</span>{icon("external")}</a>
{theme_picker()}
<a href="{REPO}" aria-label="GitHub repository" class="repo" target="_blank" rel="noopener">{icon("github")}</a>
</div></header>
<div class="layout">{self.sidebar(section, group)}
<main id="main">{content}
<footer><p>Independent CKA practice · Field guide v{int(self.guide["edition"])}</p>
<p>Use this site, the PDF, GitHub and Killercoda for preparation only.
<a href="@ROOT@docs/">Check exam resources</a></p></footer>
</main></div></body></html>"""
        file = self.output / path / "index.html"
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text(body.replace("@ROOT@", prefix), encoding="utf-8")
        self.pages.append(file)

    def home(self):
        rows = []
        for q, lab in self.exercises.items():
            data = lab["steps"][0]["data"]
            n = self.notes[q]
            group = self.groups[lab["group"]]
            # Index documentation terms too, without revealing the diagnostic hint in the listing.
            terms = " ".join([q, group, data["title"], data["prompt"], n["query"], n["find"], n["title"]])
            subtitle = data["prompt"] if q[0] in ("m", "q") else group
            rows.append(row(q, lab, data["title"], subtitle, terms, False))
        body = hero("Exercise library", "Practice Kubernetes administration with Killercoda labs, documentation and step-by-step solutions.")
        body = body.replace("</p>", '</p><a class="to-map" href="@ROOT@roadmap/">Follow the hands-on roadmap ' + icon("right") + '</a>')
        self.page("", "Exercise library", body + listing(rows), "all")

        rows = []
        for number, lab in self.sets.items():
            ids = [step["id"] for step in lab["steps"]]
            terms = " ".join([str(number), lab["title"], *ids] + [step["data"]["title"] for step in lab["steps"]])
            subtitle = f'{len(ids)} tasks · ' + ", ".join(ids)
            rows.append(row(number, lab, lab["title"].split(" · ")[-1], subtitle, terms, True))
        body = hero("Mock exams", "Open a set to work through its tasks in order. Hands-on sets share a cluster. Written sets grade short answers.")
        self.page("sets/", "Mock exams", body + listing(rows, True))

    def answer(self, step, written):
        q = step["id"]
        info = self.guide["questions"][q]
        nav = self.notes[q]
        answer = self.help.get("review/" + q, self.help[q]) if written else self.help[q]
        if not answer["tip"] or not answer["solution"]:
            raise ValueError("Missing answer or tip for " + q)
        refs = [nav] + nav.get("references", [])
        docs = "".join(f'<li>{doclink(item["url"], item["title"])}</li>' for item in refs)
        docs = (f'<ul>{docs}</ul><p>Search Kubernetes documentation for <strong>{esc(nav["query"])}</strong>. '
                f'On the first linked page, use <kbd>Ctrl</kbd> + <kbd>F</kbd> to find <code>{esc(nav["find"])}</code>.</p>'
                '<p><a href="@ROOT@docs/">Exam resource rules</a></p>')
        body = fold("light", "Tip", markdown(answer["tip"]), "hint")
        body += fold("book", "Official documentation", docs)
        solution = "<h3>How to read the evidence</h3>" + markdown(nav["why"]) + markdown(answer["solution"])
        has_yaml = "\x60\x60\x60yaml" in answer["solution"]
        if info["samples"] and (not written or mode(self.exercises[q]) == "Written"):
            extra = "<p><strong>For inspection only.</strong> These excerpts show relevant fields. Do not apply them as manifests.</p>"
            extra += "".join(f'<h3>{esc(s["title"])}</h3>' + block("yaml", s["yaml"]) for s in info["samples"])
            body += fold("layers", "Sample YAML", extra)
        body += fold("terminal", "Solution with YAML" if has_yaml else "Solution and commands", solution, "solution")
        return body

    def lab(self, lab, key, is_set):
        path = "sets/" if is_set else "exercises/"
        if is_set:
            crumb = '<a href="@ROOT@sets/">Mock exams</a>'
            key_text = f"Set {key}"
            title = lab["title"].split(" · ")[-1]
            subtitle = f'{len(lab["steps"])} tasks'
        else:
            topic = lab["group"]
            crumb = ('<a href="@ROOT@">Exercises</a>' + icon("right") +
                     f'<a href="@ROOT@?topic={topic}">{esc(self.groups[topic])}</a>')
            key_text = key
            title = lab["steps"][0]["data"]["title"]
            page = self.guide["questions"][key].get("page")
            subtitle = external(f"@ROOT@guide.pdf#page={int(page)}", f"Guide p. {int(page)}") if page is not None else "Standalone lab"
        body = (f'<article><div class="crumb">{crumb}{icon("right")}{key_text}</div>'
                f'<h1>{esc(title)}</h1><div class="metadata">{label(mode(lab))}'
                f'<span>{esc(lab["host"])}</span><span>{subtitle}</span>{"" if is_set else save(key)}</div>')
        intro = (ROOT / lab["path"] / "intro.md").read_text()
        intro = intro.split("\n---\n", 1)[1].strip()
        body += f'<div class="start">{launch(lab)}<div>{markdown(intro)}</div></div>'
        if is_set:
            if lab["written"]:
                body += "<p>These are written versions. Standalone labs with the same IDs may require live changes.</p>"
            jumps = "".join(f'<a href="#{s["id"]}">{s["id"]}</a>' for s in lab["steps"])
            body += f'<nav class="jumps" aria-label="Jump to task">Tasks {jumps}</nav>'
        for step in lab["steps"]:
            q = step["id"]
            task = f'{q} · {esc(step["data"]["title"])}' if is_set else "Task"
            body += (f'<section id="{q}"><h2>{task}</h2>' + markdown(step["text"])
                     + self.answer(step, lab["written"]) + "</section>")
        checkpoint = f"set-{key}" if is_set else key
        if checkpoint in self.route:
            i = self.route.index(checkpoint)
            follow = ""
            if i + 1 < len(self.route):
                dest = self.route[i+1]
                subpath = "sets/" + dest[4:] if dest.startswith("set-") else "exercises/" + dest
                follow = f'<a href="@ROOT@{subpath}/">Next on roadmap · {dest.replace("set-", "Set ")}{icon("right")}</a>'
            body += (f'<div class="map-step">{completion(checkpoint)}'
                     f'<a href="@ROOT@roadmap/#step-{checkpoint}">Roadmap · {i+1} of {len(self.route)}</a>{follow}'
                     '<small data-store-notice hidden>Progress could not be saved in this browser.</small></div>')
        ids = list(self.sets if is_set else self.exercises)
        i = ids.index(key)
        body += '<nav aria-label="Exercise navigation" class="pager">'
        if i > 0:
            body += f'<a href="../{ids[i-1]}/">{icon("left")}Previous · {ids[i-1]}</a>'
        if i < len(ids)-1:
            body += f'<a href="../{ids[i+1]}/">Next · {ids[i+1]}{icon("right")}</a>'
        body += "</nav></article>"
        self.page(f"{path}{key}/", f"{key_text} · {title}", body, None if is_set else lab["group"])

    def roadmap(self):
        stages = []
        for number, (name, domain, goal, keys, reading) in enumerate(STAGES, 1):
            rows = []
            timed = set()
            for key in keys.split():
                if key.startswith("set-"):
                    n = int(key[4:])
                    lab = self.sets[n]
                    task_ids = [step["id"] for step in lab["steps"]]
                    if lab["written"] or timed.intersection(task_ids):
                        raise ValueError(f"Invalid timed set {n}")
                    timed.update(task_ids)
                    path, code = f"sets/{n}", f"Set {n}"
                    title = " · ".join(task_ids)
                    if n <= 4:
                        title = lab["title"].split(" · ")[-1] + " · " + title
                else:
                    lab = self.exercises[key]
                    path, code = f"exercises/{key}", key
                    title = lab["steps"][0]["data"]["title"]
                if mode(lab) != "Hands-on":
                    raise ValueError(f"Written roadmap item {key}")
                rows.append(f"""<li id="step-{key}">{completion(key)}
                  <a class="map-task" href="@ROOT@{path}/"><span class="key">{code}</span>{esc(title)}</a>
                  {launch(lab, "Launch", "go")}</li>""")
            extra = ""
            if reading:
                links = [f'<a href="@ROOT@exercises/{q}/">{q} · {esc(self.exercises[q]["steps"][0]["data"]["title"])}</a>'
                         for q in reading.split()]
                extra = '<div class="map-reading"><strong>Written review</strong> ' + " / ".join(links) + "</div>"
            stages.append(f"""<details class="stage" id="stage-{number}"{" open" if number == 1 else ""}>
              <summary><span class="ordinal">{number:02}</span>
              <span><small>{esc(domain)}</small>{esc(name)}</span>
              <span class="stage-score">0 / {len(rows)}</span>{icon("down")}</summary>
              <p>{esc(goal)}</p><ol>{"".join(rows)}</ol>{extra}</details>""")
        count = len(self.route)
        labs = sum(not k.startswith("set-") for k in self.route)
        body = f"""<div id="roadmap">
          <h1>Hands-on roadmap</h1>
          <p class="map-intro">{labs} labs across five CKA domains, then two timed runs. Open a title for the task and worked solution, or launch directly in Killercoda. Mark it done once you pass Check without hints.</p>
          <div class="map-progress">
            <div><strong role="status" id="map-count">0 of {count} complete</strong>
            <progress max="{count}" value="0" aria-label="Roadmap progress"></progress></div>
            <a class="primary" id="resume" href="#step-{self.route[0]}">Start with {self.route[0]}</a></div>
          <div class="map-controls"><small data-store-notice>Saved only in this browser. Clearing site data removes progress.</small>
          <label><input type="checkbox" id="remaining"> Hide completed</label>
          <button type="button" id="reset-map" disabled>Reset progress</button></div>
          <noscript>Enable JavaScript to save your progress and resume practice.</noscript>
          {''.join(stages)}
          <div id="readiness"><h2>Ready to sit the exam?</h2>
          <p>Use both timed runs as a self-check. Aim for at least 16 of 20 and 13 of 16 on the first attempt, with time left to verify your work. Repeat missed skills in fresh labs without hints. Practise joining a node and configuring a highly available control plane on a disposable cluster too.</p>
          <p>These are practice targets. Completion cannot predict an exam result. Check the <a href="@ROOT@docs/">exam resources</a> and current rules before booking.</p></div>
          </div>"""
        self.page("roadmap/", "Hands-on CKA roadmap", body)

    def resources(self):
        links = "".join(f'<h3>{doclink(url, name)}</h3><p>{esc(desc)}</p>' for url, (name, desc) in SITES.items())
        self.page("docs/", "Exam resources", f"""<article>
          <h1>Exam resources</h1>
          <p>Use the browser inside the exam environment. Follow the current instructions and any
          <strong>Quick Reference</strong> links supplied with that task.</p>
          <h2>Documentation for the CKA</h2>
          {links}
          <h2>Finding an example</h2>
          <p>Open <strong>Official documentation</strong> under an exercise to see the relevant pages.
          Practice searching within the listed documentation and using <kbd>Ctrl</kbd> + <kbd>F</kbd>
          to jump to a field. Stay on the permitted sites. Skip external search results.</p>
          <p>For Kustomize, use {doclink("https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/", "Kustomize in the Kubernetes docs")}.
          The separate kubectl.docs.kubernetes.io site is outside the standard list.
          Use links outside that list only if supplied in the exam for the specific task.</p>
          <h2>Preparation only</h2>
          <p>Before the exam, check the {external(RULES, "Linux Foundation rules")}.
          This independent site, its <a href="@ROOT@guide.pdf">PDF field guide</a>,
          {external(REPO + "#readme", "GitHub instructions")} and {external(KILLER, "Killercoda labs")} are study materials.
          Keep them closed during the exam.</p>
        </article>""")

    def build(self):
        if self.output.exists() and any(self.output.iterdir()):
            raise ValueError("Choose an empty output directory to avoid publishing unrelated files")
        # Keep the plain URLs for previously cached pages during the transition.
        shutil.copytree(HERE / "assets", self.output / "assets")
        for filename, versioned in self.assets.items():
            shutil.copyfile(HERE / "assets" / filename, self.output / "assets" / versioned)
        pdf = (ROOT / self.guide["pdf"]).resolve()
        if pdf.parent != ROOT / "docs" or pdf.suffix != ".pdf":
            raise ValueError("Expected the guide PDF under docs/")
        shutil.copyfile(pdf, self.output / "guide.pdf")
        self.home()
        self.resources()
        self.roadmap()
        for key, lab in self.exercises.items():
            self.lab(lab, key, False)
        for key, lab in self.sets.items():
            self.lab(lab, key, True)
        self.sitemap()
        self.check()
        print(f"{len(self.pages)} pages · {len(self.exercises)} exercises · {len(self.sets)} sets")

    def check(self):
        """Catch stale paths and bad fragment links, including subdirectory deployments."""
        checked = set()
        titles = set()
        locations = ET.parse(self.output / "sitemap.xml").findall(".//{*}loc")
        if [loc.text for loc in locations] != self.urls or len(set(self.urls)) != len(self.pages):
            raise ValueError("Sitemap does not match generated pages")
        for page, canonical in zip(self.pages, self.urls):
            body = page.read_text(encoding="utf-8")
            relative = page.relative_to(self.output).as_posix().removesuffix("index.html")
            if canonical != self.base + relative or f'<link rel="canonical" href="{canonical}">' not in body:
                raise ValueError(f"Canonical URL missing on {page}")
            title = re.search(r"<title>(.*?)</title>", body)[1]
            if not title or title in titles:
                raise ValueError(f"Missing or duplicated title on {page}")
            titles.add(title)
            data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', body)[1])
            if (data["url"] != canonical or not data["description"] or
                    f'<meta property="og:image" content="{data["image"]}">' not in body or
                    f'<meta name="description" content="{esc(data["description"])}">' not in body):
                raise ValueError(f"Page metadata mismatch on {page}")
            if any(f'assets/{name}"' not in body for name in self.assets.values()):
                raise ValueError(f"Unversioned site assets on {page}")
            if "icons.svg#" in body or body.count('id="theme-toggle"') != 1:
                raise ValueError(f"Missing theme control or external icon dependency on {page}")
            if relative == "roadmap/":
                if re.findall(r'data-done="([^"]+)"', body) != self.route:
                    raise ValueError("Incomplete roadmap checklist")
            if relative.startswith(("exercises/", "sets/")) and relative.count("/") == 2:
                section, key = relative.rstrip("/").split("/")
                milestone = key if section == "exercises" else "set-" + key
                if milestone in self.route and (f'data-done="{milestone}"' not in body or
                                                 f'roadmap/#step-{milestone}' not in body):
                    raise ValueError(f"Missing roadmap navigation on {page}")
                lab = self.exercises[key] if section == "exercises" else self.sets[int(key)]
                if (body.count('<details class="solution">') != len(lab["steps"]) or
                        body.count('<details class="hint">') != len(lab["steps"]) or
                        KILLER + "course/" + lab["path"] not in body):
                    raise ValueError(f"Exercise content missing on {page}")
            for link in re.findall(r'(?:href|src)="([^"]+)"', body):
                if link.startswith("https://"):
                    if link != canonical and not link.startswith((RULES, KILLER, REPO, *SITES)):
                        raise ValueError("Unexpected external link " + link)
                    continue
                if link.startswith("#"):
                    if f'id="{link[1:]}"' not in body:
                        raise ValueError(f"Broken fragment {link} on {page}")
                    continue
                path = re.split(r"[?#]", link)[0]
                if path.startswith("/") or not path:
                    raise ValueError(f"Non-relative link {link} on {page}")
                pair = (page.parent, path)
                if pair in checked:
                    continue
                checked.add(pair)
                target = (page.parent / path).resolve()
                if target.is_dir():
                    target /= "index.html"
                if not target.is_relative_to(self.output) or not target.is_file():
                    raise ValueError(f"Broken local link {link} on {page}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, required=True, help="Empty output directory")
    cli.add_argument("--base-url", default=BASE_URL, help="Public HTTPS address for metadata and sitemap")
    args = cli.parse_args()
    Site(args.output.resolve(), args.base_url).build()
