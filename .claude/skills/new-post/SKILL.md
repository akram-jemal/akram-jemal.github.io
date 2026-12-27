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
| `title` | `<title>`, `<h1>` and `og:title`. The script copies it to the lists and links |
| `date` | `YYYY-MM-DD` in the date meta tag and the `<time>` under the title. The script sorts the posts by it |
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
<!-- frame -->

<main id="main" tabindex="-1">
<h1>TITLE</h1>
<p class="date">Akram Jemal, <time datetime="YYYY-MM-DD">Month D, YYYY</time></p>

<p>OPENING</p>

<h2 id="section-name"><a href="#section-name">Section name</a></h2>
<p>TEXT</p>
</main>
</body>
</html>
```

Leave the `<!-- frame -->` line as it is. The script in step 4 puts the shared part of the page there: the stylesheet, the dark mode script and the menu.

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

Run the script from the site's top folder:

```
python3 build.py
```

It replaces the `<!-- frame -->` line with the menu, adds the post to the Writing list with its reading time, updates the newest posts on the home page, and sets the "Next" and "Previous" links. Never edit those parts by hand, because the next run replaces them.

If it says "Nothing was changed", fix what it lists and run it again. Run it after every change to a page, not only for a new post.

## Changing a post that is already online

He has no fixed rule for this. Before you change a published post, tell him what you want to change and ask whether it should get a visible "Updated" note or be changed quietly. He decides change by change.

## 5. Check and commit

Do the "Before committing" list in `.claude/CLAUDE.md`, then commit locally with a short plain message. Do not push. Tell him what to look at.
