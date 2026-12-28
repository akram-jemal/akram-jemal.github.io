# Pages and files

How the site is laid out and how every page is built. The look is in `design.md`.

## Files

```
index.html          Home
writing/index.html  List of posts
certificates/index.html  Certificates
404.html            Page not found
build.py            Fills in the repeated parts of every page and checks the site. Run it after any change
assets/style.css    All styling, for every page
assets/fonts/       JetBrains Mono regular and bold (.woff2) and its license, OFL.txt
assets/sorry.webp   Moving picture on the 404 page; sorry-still.webp is the still version
assets/card.png     Share card picture, 1200 by 630, shown when a link to the site is shared
assets/cv.pdf       Public CV, without his phone number or email address
assets/certificates/  One .webp per certificate
preview.command     Only on his Mac, not in Git. Double-click it to see the site locally
push.command        Only on his Mac, not in Git. Double-click it to send main to GitHub
.claude/            These rules. Public, in Git
AGENTS.md           A short pointer to `.claude/` for AI tools that are not Claude. Keep it a pointer; never copy rules into it
CLAUDE.local.md     His private notes. Only on his own computers, never in Git
writing/<name>/     One folder per post: index.html and its own pictures
```

No Markdown, Jekyll or framework. Add as few files as possible.

## The script

`python3 build.py` keeps the repeated parts in sync. It needs only Python, and it edits the HTML files in place, so the site works without it. It fills in:

- the shared frame on every page: icon line, stylesheet, dark mode script, skip link and menu
- the list on the Writing page, with reading times
- the three newest posts on the home page
- the "Next" link at the end of each post. The newest post gets "Previous"

Never edit those parts by hand, because the next run replaces them. To change the menu, edit `MENU` at the top of `build.py` and run it. It also checks links, images, post details and drafts. If it finds a mistake, it lists it and changes nothing.

## Every page

Copy the lines above the icon line from an existing page, and put `<!-- frame -->` where the shared part goes. `build.py` fills it in. A finished page has, in order:

1. `lang="en"`, charset, viewport, `<title>`, a description (not on the 404 page), `<link rel="icon" href="data:,">` (no favicon, on purpose) and the stylesheet.
2. The share card lines, right after the description (not on the 404 page): the `og:` and `twitter:` meta tags. They give the page a preview card when its link is shared on X, LinkedIn, WhatsApp or Discord. Copy them from an existing page and change `og:title`, `og:description` and `og:url` (the full address, starting with `https://akram-jemal.github.io`). `og:type` is `article` for a post and `website` for the rest. Every page uses the same picture, `/assets/card.png`.
3. The short dark mode script. The site opens light; dark only when the visitor presses the button.
4. `<a class="skip" href="#main">Skip to content</a>`. Hidden until a keyboard reaches it, then it takes its own line above the menu
5. The menu: Home, Writing, Certificates, then the light and dark button, which holds the moon and sun icons. The current page gets `aria-current=page`. Posts mark Writing with `aria-current=true`, so it looks the same.
6. `<main id="main" tabindex="-1">` around all the content, with one `<h1>`, then `<h2>`. Never skip a level.

The menu and dark mode script are repeated in every file. Change them only in `build.py`, then run it.

Addresses never show `.html`. Every page is an `index.html` inside its own folder, and links start with `/` and end with `/`: `/`, `/writing/`, `/certificates/`, `/writing/<name>/`. Shared files are `/assets/...`. A post's own pictures use just the file name.

Because of this, double-clicking an HTML file shows it without styling. Use `preview.command`, which serves the site at `http://localhost:8000/` and also shows the 404 page.

Links to other sites and to the CV open in a new tab: `target="_blank" rel="noopener"`. Links within the site stay in the same tab.

No footer, no location and no photo of him.

## Each page

**Home**, in this order: name, two bio paragraphs, links in `<p class="links">` (GitHub, LinkedIn and X as logos only; CV as a logo and the word), Recent writing (the three newest posts), What I do, Research interests, Publications, Education. Education is one line, "BS in Information Technology, Zayed University, 2027". He chose that wording: no "expected".

**Writing**: grouped by year. Each year is an `<h2>` (newest year first) with its own `<ul class="posts">` under it. One line per post, newest first: month and day (`<time datetime="YYYY-MM-DD">MM-DD</time>`), title, reading time. `build.py` writes this list.

**Certificates**: main ones only, newest first. Each has an `<h2>` name, a grey line with issuer, month and a verify link, then the large image, which is not a link:

```html
<h2>Name</h2>
<p class="date">Issuer, Month YYYY. <a href="LINK" target="_blank" rel="noopener">Verify on SITE</a></p>
<p><img src="/assets/certificates/name.webp" width="W" height="H" alt="Name certificate, Issuer"></p>
```

**Write-ups**, a possible future menu tab for Hack The Box write-ups. Add it only when he asks, once there are about three. Hack The Box has rules on publishing solutions to active machines, so check them first. How to turn one of his write-up notes into a page is in `.claude/skills/new-writeup/SKILL.md`.

## The CV

`assets/cv.pdf` is the public CV. He supplies it: he hands over a new file or points to one in his folders. Put it in place under the same name. Do not write or rebuild the CV yourself. Before committing, check it has nothing from "Never public" or `CLAUDE.local.md`, and tell him if it does.

## Terminals and pictures in posts

- Show commands and their output as real text in a code box (`<pre tabindex="0">`). It stays sharp, works in light and dark, can be copied and adds no file.
- If something cannot be shown well as text, such as a web page, a tool's window or a diagram, do not decide alone. Ask him whether he wants a screenshot and which one.

## Accessibility

- Every image has `width`, `height` and an `alt` that says what it shows.
- Table headings are `<th scope="col">`. Code boxes are `<pre tabindex="0">`.
- Keep the focus outline. Text contrast is at least 4.5 to 1 in light and dark.
- Nothing scrolls sideways on a 390px phone, except inside a code box.
