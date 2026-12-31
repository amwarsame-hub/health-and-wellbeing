"""Builds the site's pages from data/. Run from anywhere: python tools/build.py"""
import json, re, shutil, unicodedata
from html import escape
from pathlib import Path
from urllib.parse import quote, urlparse

from policies import POLICIES, UPDATED
from social import ICONS, LINKS

ROOT = Path(__file__).resolve().parent.parent
SITE = NAME = "A&S Health and Wellbeing"
read = lambda f: json.loads((ROOT / "data" / f).read_text(encoding="utf8"))
POSTS, CREDITS = read("posts.json"), read("photo-credits.json")
FIELDS = {"id", "t", "c", "by", "q", "i", "x", "u", "photo"}  # nothing else may be published

# key, name, line under the name, photo that opens the topic
TOPICS = [
    ("mobility", "Morning mobility", "Wake-up routines and getting off the floor", "catcow"),
    ("strength", "Strength workouts", "Short sessions, with or without weights", "weights"),
    ("hips", "Hips and stretches", "For tight hips, shoulders and desk days", "stretch"),
    ("yoga", "Yoga and tai chi", "Slow movement with the breath", "taichi"),
    ("cardio", "Walking and running", "Get moving, and look after your feet", "run"),
    ("calm", "Calm nervous system", "Slow down, ground yourself and reset", "lotus"),
    ("sound", "Sound and breathing", "Put your headphones on for these", "bowls"),
    ("sleep", "Sleep and rest", "Night routines and real rest", "bed"),
    ("iron", "Iron and energy", "Food, tablets and blood tests", "spinach"),
    ("womens", "Women’s health", "Menopause, periods and fibroids", "flowers"),
    ("heart", "Heart and checks", "Questions for your GP", "steth"),
    ("food", "Food and supplements", "Fibre, vitamins and kitchen remedies", "fibre"),
    ("age", "Ageing well", "Balance, bones and staying independent", "path"),
    ("mind", "Mindset and burnout", "For heavy days and big Mondays", "journal"),
    ("beauty", "Beauty and tricks", "Night creams, make-up and a kitchen trick", "cream"),
    ("fun", "Just for fun", "Marriage, laughs and small things", "blossom"),
]
MOVES = {"mobility", "strength", "hips", "yoga", "cardio"}  # key points shown as a tick list

# Index headings: a post is listed when its title, creator or key points match.
SUBJECTS = {
    "Anxiety and overthinking": r"anxious|anxiety|overthinking|fight or flight",
    "Back and spine": r"back pain|spine|spinal|lower back",
    "Beginners": r"beginners?|new to strength|starting exercise|haven’t worked out",
    "Belly fat": r"belly fat",
    "Blood pressure": r"blood pressure",
    "Blood sugar": r"blood sugar|glucose|diabetes",
    "Breathing": r"breath\w*",
    "Burnout": r"burnout|running on empty",
    "Chair and wall exercises": r"chair|wall|sit-to-stands?",
    "Colds": r"cold guide",
    "Dr Amir Khan": r"amir khan|dr amir",
    "Dumbbells and weights": r"dumbbell|lift weights|lifts|shoulder press(es)?",
    "Feet": r"feet|foot|toe|heel lock|ankles",
    "Ferritin": r"ferritin",
    "Fibroids": r"fibroids?",
    "Hips": r"hips?|pelvis",
    "Iron tablets": r"iron tablets?|iron supplements|prescription tablet",
    "Kundalini": r"kundalini",
    "Menopause": r"\w*menopaus\w*",
    "Periods": r"periods?|menstrual",
    "Press-ups": r"(press|push)[ -]ups?",
    "Running": r"runn(er|ing)",
    "Sally Gunnell": r"sally gunnell",
    "Shoulders": r"shoulders?",
    "Sleep": r"sleep",
    "Somatic exercises": r"somatic",
    "Sound baths": r"sound bath|chimes|singing bowls",
    "Squats": r"squats?",
    "Vagus nerve": r"vagus|vagal",
    "Vitamins and minerals": r"vitamin|magnesium|calcium",
    "Walking": r"walk\w*",
    "Work": r"job|work emails?|desk",
}

E = lambda s: escape(str(s), quote=True)
plain = lambda s: unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
sortkey = lambda t: re.sub(r"[^a-z0-9 ]", "", plain(t).lower()).strip()


def slugs():
    seen = {}
    for r in POSTS:
        s = re.sub(r"[^a-z0-9]+", "-", plain(r["t"].replace("'", "").replace("’", "")).lower()).strip("-")
        seen[s] = seen.get(s, 0) + 1
        r["slug"] = s if seen[s] == 1 else f"{s}-{seen[s]}"


def social():
    out = ""
    for name, path in ICONS.items():
        svg = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg>'
        url = LINKS[name]
        out += f'<li><a href="{E(url)}" rel="noopener" aria-label="{name}">{svg}</a></li>' if url else (
            f'<li><span role="img" aria-label="{name}, coming soon" title="{name}, coming soon">{svg}</span></li>')
    soon = "" if all(LINKS.values()) else "<p>Coming soon</p>"
    return f'<div class="social"><h2>Follow us</h2><ul>{out}</ul>{soon}</div>'


def page(path, title, body, desc, here=""):
    up = "../" * path.count("/")
    link = lambda h, t: f'<a href="{up}{h}"{" aria-current=page" if h == here else ""}>{t}</a>'
    search = "" if here == "a-z.html" else (
        f'<form action="{up}a-z.html" role="search"><input type="search" name="q" id="q" '
        f'placeholder="Topic, move or person" aria-label="Search posts"></form>')
    full = SITE if title == SITE else f"{title} | {NAME}"
    policy_links = "".join(link(f"{k}.html", n) for k, n, *_ in POLICIES)
    out = f"""<!DOCTYPE html>
<html lang="en-GB" data-root="{up}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/caslon.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="head"><a class="name" href="{up}index.html">{E(NAME)}</a>
{link("index.html#contents", "Contents")}{link("a-z.html", "Index")}{link("saved.html", "Saved")}{search}</header>
<main id="main">
{body}
</main>
<footer class="foot"><div><p>We are not doctors, and nothing here is medical advice. Speak to your GP or pharmacist before you start, stop or change any treatment, tablet or supplement. In the UK, call 111 for urgent advice and 999 in an emergency.</p>
<p>Key points are short summaries of other people’s posts. Photos beside posts are illustrations, not the creators’ own pictures.</p></div>
<nav aria-label="Policies"><h2>About this site</h2>{policy_links}<a href="{up}credits.html">Photo credits</a></nav>
{social()}
<p class="promise">We do not collect any information from anyone who visits this website. <span>GitHub, which hosts the site, logs visitors’ IP addresses for its own security. We can’t see them.</span> <a href="{up}privacy.html">Read our privacy page</a></p></footer>
<script src="{up}assets/book.js"></script>
</body>
</html>
"""
    f = ROOT / path
    f.parent.mkdir(exist_ok=True)
    f.write_text(out, encoding="utf8", newline="\n")


def credit(name):
    title, lic, url, who = CREDITS[name]
    src = "https://commons.wikimedia.org/wiki/File:" + quote(title.replace(" ", "_"))
    licence = f'<a href="{E(url.replace("http:", "https:"))}">{E(lic)}</a>' if url else E(lic)
    return f'<a href="{E(src)}">{E(who or "Wikimedia Commons")}</a>, {licence}, cropped'


def source(u):
    host = urlparse(u).hostname.replace("www.", "")
    return {"instagram.com": "Instagram", "facebook.com": "Facebook", "nhs.uk": "the NHS website"}.get(host, host)


def post_page(i, r, book):
    tp = next(c for c in TOPICS if c[0] == r["c"])
    links = "".join(f'<a href="{E(u)}" rel="noopener">{"Original on" if not k else "Also on"} {E(source(u))}</a>'
                    for k, u in enumerate(r["u"]))
    if not r["i"]:
        left = "<h2>Key points</h2><p>The post doesn’t explain itself in its text. Open the original to watch it.</p>"
    elif r["c"] in MOVES:
        left = "<h2>Key points</h2><ul>" + "".join(
            f'<li><label><input type="checkbox"><span>{E(x)}</span></label></li>' for x in r["i"]) + "</ul>"
    else:
        left = '<h2>Key points</h2><ul class="points">' + "".join(f"<li>{E(x)}</li>" for x in r["i"]) + "</ul>"
    right = f'<h2>In their words</h2><blockquote class="words">“{E(r["q"])}”</blockquote>' if r["q"] else ""
    if r["x"]:
        right += f'<p class="note"><b>Good to know:</b> {E(r["x"])}</p>'
    if r["c"] in MOVES:
        right += '<p class="note">Go at your own pace, and stop if anything hurts. Check with your GP or a physio first if you have an injury or a health condition.</p>'
    turn = ""
    if i:
        turn += f'<a href="{book[i-1]["slug"]}.html" rel="prev">← {E(book[i-1]["t"])}</a>'
    if i + 1 < len(book):
        turn += f'<a href="{book[i+1]["slug"]}.html" rel="next">{E(book[i+1]["t"])} →</a>'
    body = f"""<article class="recipe"><div class="top"><div><p class="no">{r["no"]} · <a href="../topics/{tp[0]}.html">{tp[1]}</a></p>
<h1>{E(r["t"])}</h1><p>From {E(r["by"])}</p>
<div class="act">{links}<button id="save" data-id="{r["id"]}" hidden>Save post</button><button id="print" hidden>Print</button></div></div>
<figure><img src="../img/{r["photo"]}.webp" width="660" height="440" alt=""></figure></div>
<div class="cook"><section>{left}</section><section>{right}</section></div>
<p class="credit">Illustration photo: {credit(r["photo"])}.</p>
<nav class="turn" aria-label="Neighbouring posts">{turn}</nav></article>"""
    page(f"posts/{r['slug']}.html", r["t"], body, f"{r['t']}, post {r['no']} in {NAME}.")


def index_page(book):
    groups = {}
    put = lambda word, html: groups.setdefault(word[0].upper() if word[0].isalpha() else "#", []).append((word, html))
    ref = lambda r: f'<a href="posts/{r["slug"]}.html">{E(r["t"])}&nbsp;<i>{r["no"]}</i></a>'
    for r in book:
        put(sortkey(r["t"]) + f" {r['no']:03}", f"<li>{ref(r)}</li>")
    for name, rx in SUBJECTS.items():
        rx = re.compile(rf"\b({rx})\b", re.I)
        found = [r for r in book if rx.search(" / ".join([r["t"], r["by"], *r["i"]]))]
        assert found, f"index heading {name} has no posts"
        found.sort(key=lambda r: sortkey(r["t"]))
        rows = [f'<li class="in">{ref(r)}</li>' for r in found]
        rows[-1] = rows[-1].replace('"in"', '"in z"')
        put(sortkey(name), f'<li class="sub">{E(name)}</li>' + "".join(rows))
    letters = "#ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    label = lambda l: "0–9" if l == "#" else l
    anchor = lambda l: "letter-" + ("num" if l == "#" else l.lower())
    bar = "".join(f'<a href="#{anchor(l)}">{label(l)}</a>' if l in groups else f"<span>{label(l)}</span>" for l in letters)
    secs = "".join(f'<section id="{anchor(l)}"><h2>{label(l)}</h2><ul>' + "".join(h for _, h in sorted(groups[l])) + "</ul></section>"
                   for l in letters if l in groups)
    page("a-z.html", "Index", f"""<div class="plain"><h1>Index</h1>
<p>Every post by name, and main subjects in bold with the posts that cover them. The numbers are post numbers.</p>
<form class="find" role="search"><input type="search" id="find" name="q" placeholder="Search topic, move or person" aria-label="Search posts"></form>
<p id="say" role="status" class="soft"></p><ul class="list" id="results" hidden></ul>
<div id="book"><nav class="az" aria-label="Jump to letter">{bar}</nav><div class="idx">{secs}</div></div></div>""",
         "Every post by name and main subject.", "a-z.html")


def main():
    for r in POSTS:
        assert set(r) == FIELDS, f"unexpected field in {r['id']}: {set(r) ^ FIELDS}"
    for d in ("posts", "topics"):
        shutil.rmtree(ROOT / d, ignore_errors=True)
    slugs()
    book, contents = [], ""
    for key, name, line, star in TOPICS:
        rs = sorted((r for r in POSTS if r["c"] == key), key=lambda r: sortkey(r["t"]))
        for r in rs:
            book.append(r)
            r["no"] = len(book)
        span = f"{rs[0]['no']} to {rs[-1]['no']}"
        contents += f'<li><a href="topics/{key}.html"><span class="ld">{name}<b>{span}</b></span><span>{line}</span></a></li>'
        pics = "".join(
            f'<li><a href="../posts/{r["slug"]}.html"><img src="../img/{r["photo"]}.webp" alt="" loading="lazy" width="660" height="440">'
            f'<b>{E(r["t"])}</b><small><span class="no">{r["no"]}</span> · {E(r["by"])}</small></a></li>' for r in rs)
        page(f"topics/{key}.html", name, f"""<div class="opener"><div><h1>{name}</h1><p>{line}. Posts {span}.</p></div>
<img src="../img/{star}.webp" alt="" width="660" height="440"></div><ul class="pics">{pics}</ul>""", f"{name}: {line}.")
    assert len(book) == len(POSTS), "a post has an unknown topic"

    for i, r in enumerate(book):
        post_page(i, r, book)
    page("index.html", SITE, f"""<div class="welcome"><img src="assets/welcome.webp" width="1024" height="1536" fetchpriority="high" alt="Ahmed smiling in gym clothes, arms folded and a towel over one shoulder, under the words Sinead &amp; Ahmed, From our Fitness Journey">
<div><h1>Welcome</h1><p class="sub">From Our Fitness Journey to Yours</p><p>Real People. Real Life. Small Steps. Feeling Better Together.</p><div class="act"><a href="#contents">See the topics</a><a href="a-z.html">Index</a></div></div></div>
<section class="letter"><p class="lead">We’re Sinead &amp; Ahmed. No personal trainers, no medical experts, just an ordinary couple trying to be healthy, feel good and look after each other.</p>
<div><p>We believe looking after yourself doesn’t need an expensive gym or a perfect routine. Just a little time, a bit of patience and the willingness to give something new a go.</p>
<p>From morning stretches and simple home workouts to better sleep, calmer minds and questions worth asking your GP, these are the posts we’ve saved along the way. Each one has the key points and a link to the person who made it.</p>
<p>Our approach is simple: move a little more, rest a little better and be kind to yourself, one small step at a time.</p>
<p>We’re not experts, and this isn’t medical advice. We haven’t tried or checked everything here, so look for the “Good to know” notes, go at your own pace and speak to your GP or pharmacist about your own health.</p>
<p><b>Small Steps. Shared Journey. Healthier Together.</b></p>
<p>Made with love, and shared from our journey to yours.</p>
<p class="sign">Sinead &amp; Ahmed</p></div></section>
<section class="contents" id="contents"><div><h2>Contents</h2><p class="soft">{len(book)} posts in {len(TOPICS)} topics</p></div><div><ol>{contents}
<li><a href="a-z.html"><span class="ld">Index<b>A to Z</b></span><span>Every post, and every main subject</span></a></li></ol></div></section>""",
         f"{len(book)} health and wellbeing posts in {len(TOPICS)} topics, with a full A to Z index.")
    index_page(book)
    page("saved.html", "Saved posts", """<div class="plain"><h1>Saved posts</h1>
<p id="empty">Nothing saved yet. Open a post and choose Save post. Saved posts stay in this browser only.</p><ul class="list" id="saved"></ul></div>""",
         "Posts saved in this browser.", "saved.html")
    for key, name, first, text in POLICIES:
        page(f"{key}.html", name, f'<article class="plain policy"><h1>{name}</h1><p class="lead">{first}</p>{text}<p class="soft">Last updated {UPDATED}</p></article>', first, f"{key}.html")
    used = sorted({r["photo"] for r in POSTS} | {t[3] for t in TOPICS})
    page("credits.html", "Photo credits", f"""<div class="plain"><h1>Photo credits</h1>
<p>Apart from our own photo on the welcome page, photos come from Wikimedia Commons, under open licences or in the public domain. All of those are cropped.</p>
<ul class="credits">{"".join(f"<li>{E(CREDITS[n][0])}: {credit(n)}</li>" for n in used)}</ul></div>""", "Photographers and licences.")
    page("404.html", "Page not found", '<div class="plain"><h1>That page isn’t here</h1><p>Try the <a href="/a-z.html">index</a> or the <a href="/index.html">contents</a>.</p></div>', "Page not found.")
    f = ROOT / "404.html"  # served at any depth, so its links must be absolute
    f.write_text(re.sub(r'(href|src|action)="(?!https?:|#|/)', r'\1="/', f.read_text(encoding="utf8")).replace('data-root=""', 'data-root="/"'),
                 encoding="utf8", newline="\n")

    names = {c[0]: c[1] for c in TOPICS}
    rows = [{"i": r["id"], "n": r["no"], "t": r["t"], "s": r["slug"], "p": r["photo"], "c": names[r["c"]],
             "x": " ".join([r["t"], r["by"], names[r["c"]], *r["i"]])} for r in book]
    (ROOT / "data/search.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    (ROOT / "assets/icon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#1b3a24"/><path fill="#d3ecbd" d="M52 12C26 12 12 24 12 40c0 4 1 8 3 11 6-13 15-21 27-27-10 8-18 17-22 30 20 4 34-10 32-42z"/></svg>\n', encoding="utf8", newline="\n")
    print(f"{len(book)} posts, {len(TOPICS)} topics")


main()
