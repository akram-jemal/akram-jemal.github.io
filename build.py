#!/usr/bin/env python3
"""Keeps the site's repeated parts in sync. Run it after adding or changing a page:

    python3 build.py

It fills in the menu on every page, the Writing list, the newest posts on the
home page and the link at the end of each post. Then it checks the site. If it
finds a mistake, it says what is wrong and changes nothing.

It needs only Python. The pages stay plain HTML, so the site works without it.
"""
import datetime, html, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

# The menu. To add a tab, add a line here and run the script.
MENU = [
    ("Home", "/"),
    ("Writing", "/writing/"),
    ("Certificates", "/certificates/"),
]
NEWEST_ON_HOME = 3
WORDS_PER_MINUTE = 230
ONWARD_LINK = r'\s*<p class="more">.*?</p>'
SITE = "https://akram-jemal.github.io"
ROOT = Path(__file__).resolve().parent

# The part every page shares, from the icon line to the end of the menu.
FRAME = """<link rel="icon" href="data:,">
<link rel="stylesheet" href="/assets/style.css">
<script>
  try { if (localStorage.dark) document.documentElement.className = "dark" } catch {}
  function dark() {
    const on = document.documentElement.classList.toggle("dark")
    try { localStorage.dark = on ? "1" : "" } catch {}
  }
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<nav>
MENU_LINKS
  <button onclick="dark()" aria-label="Switch between light and dark" title="Light / dark"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg></button>
</nav>"""

META_PARTS = {"name", "property", "content", "charset"}

errors = []


class Page(HTMLParser):
    """Collects what the script needs from one page: meta tags, links, ids, words and where <main> is."""

    def __init__(self, text):
        super().__init__()
        self.meta, self.links, self.ids, self.words, self.in_main = {}, [], [], 0, False
        self.main_tags, self.cut_meta = [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_main = True
            self.main_tags.append("start")
        if tag == "meta":
            what = a.get("name") or a.get("property")
            self.meta[what] = a.get("content") or ""
            # A " inside content="..." ends it early, and the words after it look like extra parts of the tag.
            if set(a) - META_PARTS:
                self.cut_meta.append(what)
        if a.get("id"):
            self.ids.append(a["id"])
        self.links += [a[k] for k in ("href", "src", "srcset") if a.get(k)]

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
            self.main_tags.append("end")

    def handle_data(self, data):
        if self.in_main:
            self.words += len(data.split())


def name(path):
    return path.relative_to(ROOT).as_posix()


def address(path):
    folder = path.parent.relative_to(ROOT).as_posix()
    return "/" if folder == "." else f"/{folder}/"


def swap(path, text, pattern, new, what):
    """Replaces the one place that matches pattern."""
    if len(re.findall(pattern, text, re.S)) != 1:
        errors.append(f"{name(path)}: expected exactly one {what}")
        return text
    return re.sub(pattern, lambda m: new, text, flags=re.S)


def exists(file):
    """True if the file is in the site under exactly this name. GitHub cares about capitals; a Mac does not."""
    if not file.is_file() or ROOT not in file.parents:
        return False
    while file != ROOT:
        if file.name not in {f.name for f in file.parent.iterdir()}:
            return False
        file = file.parent
    return True


def read_date(text):
    """Turns 2026-12-24 into a date, or None if it is written differently or is not a real day."""
    try:
        return datetime.date.fromisoformat(text) if re.fullmatch(r"\d{4}-\d\d-\d\d", text) else None
    except ValueError:
        return None


def add_frame(path, text):
    here = address(path) if path.name == "index.html" else None

    def mark(url):
        """The page you are on is "page". The section a page sits in, such as Writing for a post, is "true"."""
        if url == here:
            return " aria-current=page"
        return " aria-current=true" if here and url != "/" and here.startswith(url) else ""

    links = "\n".join(f'  <a href="{url}"{mark(url)}>{label}</a>' for label, url in MENU)
    return swap(path, text, r'<link rel="icon".*?</nav>|<!-- frame -->',
                FRAME.replace("MENU_LINKS", links), "page frame, or <!-- frame --> line")


def read_post(path, text):
    """Reads a post's details and reports anything missing or left over from another post."""
    # The onward link is left out, so it never counts toward the reading time.
    page, where = Page(re.sub(ONWARD_LINK, "", text, flags=re.S)), name(path)
    h1 = re.search(r"<h1>(.*?)</h1>", text, re.S)
    title = h1.group(1).strip() if h1 else ""
    plain = html.unescape(re.sub(r"<[^>]+>", "", title))
    tab = re.search(r"<title>(.*?)</title>", text, re.S)
    date = page.meta.get("date", "")
    day = read_date(date)
    if not title:
        errors.append(f"{where}: no <h1> title")
    if not day:
        errors.append(f"{where}: the date meta tag must be a real day, written like 2026-12-24")
    else:
        shown = f'<time datetime="{date}">{day:%B} {day.day}, {day.year}</time>'
        if shown not in text:
            errors.append(f"{where}: the date under the title should be {shown}")
    if page.meta.get("draft") != "false":
        errors.append(f"{where}: still a draft. Only draft \"false\" goes on the site")
    if not page.meta.get("description"):
        errors.append(f"{where}: no description")
    if page.meta.get("og:title") != plain or not tab or html.unescape(tab.group(1)) != f"{plain}, Akram Jemal":
        errors.append(f"{where}: <title>, og:title and <h1> do not match. Only <h1> can have tags such as <code>")
    if page.meta.get("og:description") != page.meta.get("description"):
        errors.append(f"{where}: og:description and description do not match")
    if page.meta.get("og:url") != SITE + address(path):
        errors.append(f"{where}: og:url should be {SITE + address(path)}")
    return {"path": path, "url": address(path), "title": title, "date": date,
            "minutes": max(1, round(page.words / WORDS_PER_MINUTE))}


def line(post, with_date=True):
    date = f'<time datetime="{post["date"]}">{post["date"][5:]}</time> ' if with_date else ""
    return (f'  <li>{date}<span><a href="{post["url"]}">{post["title"]}</a>'
            f' <small>{post["minutes"]} min</small></span></li>\n')


def writing_list(posts):
    out, year = "", None
    for post in posts:
        if post["date"][:4] != year:
            out += "</ul>\n\n" if year else ""
            year = post["date"][:4]
            out += f'<h2>{year}</h2>\n<ul class="posts">\n'
        out += line(post)
    return out + "</ul>\n" if posts else ""


def add_onward_link(text, posts, i):
    """Every post links to the next newer one. The newest links back to the one before it."""
    text = re.sub(ONWARD_LINK, "", text, flags=re.S)
    if len(posts) < 2:
        return text
    label, other = ("Next", posts[i - 1]) if i else ("Previous", posts[1])
    more = f'<p class="more">{label}: <a href="{other["url"]}">{other["title"]}</a></p>'
    return re.sub(r"\s*</main>", lambda m: f"\n\n{more}\n</main>", text)


def check_page(path, text, pages):
    page = Page(text)
    if page.main_tags != ["start", "end"]:
        errors.append(f"{name(path)}: needs one <main> and one </main>. Look for a missing one or an unclosed <!--")
    for what in page.cut_meta:
        errors.append(f"{name(path)}: the {what} meta tag is cut short. Inside it, write \" as &quot;")
    for i in sorted({i for i in page.ids if page.ids.count(i) > 1}):
        errors.append(f"{name(path)}: the id \"{i}\" is used more than once")
    for link in page.links:
        if re.match(r"[a-z]+:|//", link):
            continue
        target, _, part = link.partition("#")
        file = path
        if target:
            target = unquote(target.partition("?")[0])
            file = ROOT / target.lstrip("/") if target.startswith("/") else path.parent / target
            if target.endswith("/"):
                file = file / "index.html"
            file = file.resolve()
        if not exists(file):
            errors.append(f"{name(path)}: broken link or missing file (capitals count): {link}")
        elif part and file in pages and part not in Page(pages[file]).ids:
            errors.append(f"{name(path)}: no section called #{part} for the link {link}")


def main():
    paths = [ROOT / "404.html"] + sorted(
        p for p in ROOT.rglob("index.html")
        if not any(d.startswith(".") or d == "Claude outputs" for d in p.relative_to(ROOT).parts))
    for p in sorted((ROOT / "writing").rglob("*.html")):
        if p != ROOT / "writing/index.html" and (p.name != "index.html" or p.parent.parent != ROOT / "writing"):
            errors.append(f"{name(p)}: in the wrong place. A post must be writing/<name>/index.html")
    old = {p: p.read_text(encoding="utf-8") for p in paths}
    new = {p: add_frame(p, text) for p, text in old.items()}

    posts = [read_post(p, new[p]) for p in paths if p.parent.parent == ROOT / "writing"]
    posts.sort(key=lambda post: (post["date"], post["url"]), reverse=True)
    for i, post in enumerate(posts):
        new[post["path"]] = add_onward_link(new[post["path"]], posts, i)

    writing, home = ROOT / "writing/index.html", ROOT / "index.html"
    marks = "<!-- {0}: filled in by build.py -->\n", "<!-- end {0} -->"
    for path, what, body in (
        (writing, "posts", writing_list(posts)),
        (home, "newest posts",
         '<ul class="posts">\n' + "".join(line(p, False) for p in posts[:NEWEST_ON_HOME]) + "</ul>\n"),
    ):
        start, end = (m.format(what) for m in marks)
        new[path] = swap(path, new[path], re.escape(start) + ".*?" + re.escape(end),
                         start + body + end, f'"{what}" block')

    for path, text in new.items():
        check_page(path, text, new)
    if errors:
        print("Nothing was changed. Fix these first:")
        print("\n".join(f"  - {e}" for e in errors))
        return 1

    changed = [p for p in paths if new[p] != old[p]]
    try:
        for path in changed:
            path.write_text(new[path], encoding="utf-8")
    except OSError as e:
        print(f"Could not save every page: {e}\nSome pages may already be updated. Fix this and run it again.")
        return 1
    print(f"All good: {len(paths)} pages, {len(posts)} posts.")
    print("Updated: " + ", ".join(map(name, changed)) if changed else "Everything was already up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
