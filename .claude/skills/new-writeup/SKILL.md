---
name: new-writeup
description: Turn one of Akram's Obsidian lab write-up notes (Hack The Box, TryHackMe and similar) into a write-up page on this site. Use when he asks to add, convert or publish a write-up. Blog posts use the new-post skill instead.
---

# Add a write-up

A write-up is the story of one lab machine or challenge: how he got in, and what would have stopped him. It is a different kind of page from a blog post, with different properties. For a blog post, use `.claude/skills/new-post/SKILL.md`.

Follow `.claude/rules/writing.md` for the words, `.claude/rules/pages.md` for the page frame, `.claude/rules/design.md` for the look, and `.claude/CLAUDE.md` plus `CLAUDE.local.md` for what must stay private.

## 1. Read the note's properties

His write-up template in Obsidian:

```yaml
platform:
level:
done: false
completed:
```

| Property | What it means | Where it goes |
|---|---|---|
| `platform` | Where the lab is, such as Hack The Box or TryHackMe | The grey line under the title, and the list of write-ups |
| `level` | The difficulty the platform gives it, such as Easy or Medium | The same grey line, and the list |
| `done` | Whether he has finished the lab | If `false`, stop. Only `done: true` goes on the site. |
| `completed` | The day he finished it | The date of the write-up: `YYYY-MM-DD` in the date meta tag and the `<time>` |

The template has no title, description or tags, so:

- **Title:** the name of the note, which is the name of the machine or challenge. Ask him if it is not clear.
- **Description:** one sentence for the description meta tag and the share card. Write it from the note and show it to him before it goes in.
- **Tags:** none. Leave out the keywords meta tag.

If a property is empty, ask him. Do not guess a level or a date.

## 2. Check that it may be published

Do this before writing anything. Platforms have rules about publishing solutions.

- Hack The Box: only retired machines and challenges. Never an active one. Look up its current rules and the machine's status, and tell him what you found.
- TryHackMe and others: look up that platform's rule for the room or lab.
- Never publish flags, passwords from a live lab, or anything the platform asks to keep secret.

If the rules are not clear, ask him and do not publish.

## 3. Where it goes

The site does not have a Write-ups section yet. `.claude/rules/pages.md` says to add that menu tab only when he asks, once there are about three write-ups.

So for the first write-up, ask him one question: start the Write-ups section now, or wait. Do not add a menu tab, a new folder or a list page without his yes. When he says yes, write the decision into `pages.md` and into this file, so the next write-up needs no question.

## 4. Outline

A guide, not a form. Use headings that say something ("A login page that trusts the cookie"), not labels ("Enumeration").

1. **Opening, no heading:** what the machine is and what it pretends to be, in plain words, in two or three short paragraphs. A reader outside security should follow it.
2. **Looking around:** what he scanned, what answered, and what stood out.
3. **Getting in:** the weakness, why it is there, and the exact steps.
4. **Going further:** how he went from a normal user to full control.
5. **What would have stopped me:** the fix for each step. This section is what makes it his. Never leave it out.
6. **Limits:** what was a lab shortcut and would not be true on a real network.

Rules for the content:

- Real commands and real output, in `<pre tabindex="0">`. Exact values (ports, addresses, file names, user names) in `<code>`.
- Only what is in his note. If a step is missing, ask him. Never fill a gap with a guess.
- Pictures are `.webp`, in the write-up's own folder, with hidden data removed.

## 5. Build, check and commit

Use the page frame from `.claude/rules/pages.md`, copied from the newest post. Give it the share card lines, with `og:type` set to `article`.

`build.py` handles the posts in `writing/`. When the write-ups section is decided, decide with him how the script should list them too. Run `python3 build.py` after adding the page: it fills in the menu and checks the links.

Then do the "Before committing" list in `.claude/CLAUDE.md`, commit locally with a short plain message, and do not push. Tell him what to look at.
