---
name: new-post
description: Turn one of Akram's Obsidian notes into a blog post on this site, or edit an existing post. Use when he asks to add, convert, publish or update a post.
---

# Add a post

Follow `.claude/rules/writing.md` for the words, `.claude/rules/pages.md` for the page frame, `.claude/rules/design.md` for the look, and `.claude/CLAUDE.md` plus `CLAUDE.local.md` for what must stay private.

## 1. Read the note's properties

His blog post template in Obsidian. Lab write-ups have a different template and their own skill, `.claude/skills/new-writeup/SKILL.md`.

```yaml
title:
date:
description:
tags:
draft: true
```

| Property | Where it goes |
|---|---|
| `title` | `<title>`, `<h1>`, the Writing list, and the "Next" link of the post just older, if there is one |
| `date` | `YYYY-MM-DD` in the date meta tag, the `<time>` and the Writing list |
| `description` | description meta tag and `og:description`, one sentence |
| `tags` | keywords meta tag, not shown on the page |
| `draft` | If `true`, stop and ask. Only `false` goes on the site. |

Tags come only from this list: `penetration-testing`, `red-teaming`, `networking`, `web-security`, `active-directory`, `forensics`, `tools`, `research`. Ask before adding one.

If a property is missing, ask him.

## 2. Make the page

Create `writing/<short-name>/index.html` and put its pictures in the same folder. The short name is lowercase with hyphens, and never changes once online.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TITLE, Akram Jemal</title>
<meta name="description" content="DESCRIPTION">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Akram Jemal">
<meta property="og:title" content="TITLE">
<meta property="og:description" content="DESCRIPTION">
<meta property="og:url" content="https://akram-jemal.github.io/writing/SHORT-NAME/">
<meta property="og:image" content="https://akram-jemal.github.io/assets/card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Akram Jemal, security researcher">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@akrology">
<meta name="date" content="YYYY-MM-DD">
<meta name="keywords" content="tag, tag">
<meta name="draft" content="false">
<link rel="icon" href="data:,">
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
  <a href="/">Home</a>
  <a href="/writing/">Writing</a>
  <a href="/certificates/">Certificates</a>
  <button onclick="dark()" aria-label="Switch between light and dark" title="Light / dark"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg></button>
</nav>

<main id="main" tabindex="-1">
<h1>TITLE</h1>
<p class="date">Akram Jemal, <time datetime="YYYY-MM-DD">Month D, YYYY</time></p>

<p>OPENING</p>

<h2 id="section-name"><a href="#section-name">Section name</a></h2>
<p>TEXT</p>

<p class="more">Next: <a href="/writing/NEWER-POST/">NEWER POST TITLE</a></p>
</main>
</body>
</html>
```

If the live posts have changed since this was written, copy the newest post's frame instead and update this one.

## 3. Outline

A guide, not a form. Use headings that say something ("Catching a lying DNS"), not labels ("Methodology").

1. **Opening, no heading:** ease the reader in. Start with the situation in plain words and why it matters, in two or three short paragraphs, before anything he did. Then what he made or found, with the repo or paper link. If the project needs it, follow with a short section on the setup.
2. **How it works or what happened:** one idea per section, in order.
3. **The interesting part:** the quirk, the mistake or the surprise.
4. **Limits:** what it can't do or doesn't prove.
5. **The paper's full reference,** if there is one.

Building blocks:

```html
<pre tabindex="0">command or output</pre>
<code>short code</code>   (shown in the rust "technical words" color)
<figure><img src="picture.webp" width="W" height="H" alt="What it shows"><figcaption>Caption.</figcaption></figure>
<table>
  <tr><th scope="col">One</th><th scope="col">Two</th></tr>
  <tr><td>...</td><td>...</td></tr>
</table>
```

- Tables have two columns; the CSS gives each half the width.
- Inside code, write `<` as `&lt;` and `&` as `&amp;`.
- Heading ids are lowercase with hyphens and no apostrophes, unique in the page. Don't change them once online, because people may have linked to them.
- Pictures are `.webp`, or `.svg` for terminal recordings. Remove location and other hidden data from photos and screenshots.

## 4. Connect it

1. Add a line to `writing/index.html`, at the top of the list under its year's `<h2>`. If the year has no heading yet, add `<h2>YYYY</h2>` and a new `<ul class="posts">` above the other years:

```html
  <li><time datetime="YYYY-MM-DD">MM-DD</time> <span><a href="/writing/NAME/">TITLE</a> <small>N min</small></span></li>
```

2. Reading time is the words in the post divided by 230, rounded, at least 1.
3. "Next" points to the next newer post, the one above it on the Writing page. The newest post has none, so leave that line out of a new newest post. Then add a "Next" line to the post that was newest until now, pointing to the new one. A post dated between two others gets a "Next" to the newer one, and the older one's "Next" changes to point to it.

## Changing a post that is already online

He has no fixed rule for this. Before you change a published post, tell him what you want to change and ask whether it should get a visible "Updated" note or be changed quietly. He decides change by change.

## 5. Check and commit

Do the "Before committing" list in `.claude/CLAUDE.md`, then commit locally with a short plain message. Do not push. Tell him what to look at.
