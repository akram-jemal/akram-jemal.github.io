# Akram Jemal's website

Personal site of Akram Jemal, security researcher. Plain HTML and one CSS file, kept in sync by one small script, on GitHub Pages at `akram-jemal.github.io`. It should last for years with almost no upkeep.

## Read these first

The rules are split into small files, one job each. Read all of them before changing anything.

| File | What it covers |
|---|---|
| `.claude/rules/design.md` | Prompt, the design language: colors, font, sizes, menu, heading mark, icons |
| `.claude/rules/pages.md` | The files, the frame every page shares, what goes on each page, accessibility |
| `.claude/rules/writing.md` | How the words should sound |
| `.claude/skills/new-post/SKILL.md` | Adding or editing a blog post from his note, step by step |
| `.claude/skills/new-writeup/SKILL.md` | Adding a lab write-up (Hack The Box, TryHackMe) from his note. It has different properties from a post |
| `CLAUDE.local.md` | His private notes. In the site's top folder, only on his own computers, never in Git |

If `CLAUDE.local.md` is missing, you are on a computer without his private notes. Ask him what must stay private before you publish anything new.

## Ask Akram first

- **Do not push until he says yes to that change.** Commit locally on `main`. Pushing puts it online.
- Do not change the design, the menu or the bio unless he asks.
- Ask one question at a time.

## How to hand work over

- Save first, then show. Build the change, do the "Before committing" list, commit locally, then tell him what changed and what to look at. Do not wait for his okay before the local commit.
- If he wants something different, fix it in a new commit.

## When the rules say nothing

He keeps the fixed rules few on purpose, because he uses different AI tools. If something is not covered here, ask him. Do not invent a rule, and do not add one to these files unless he decides it. Several things are his call each time: naming teammates, notes on changed posts, and when to use a screenshot.

## Never public

This repo is public, with the whole history of `main`. Never put these on the site or in a commit:

- His phone number or email address.
- Unfinished drafts. They stay in his notes.
- `CLAUDE.local.md` and the `Claude outputs/` folder. Both are in `.gitignore`. `Claude outputs/` is only preview pictures from the Claude app and can be deleted any time.
- Anything `CLAUDE.local.md` lists.

## Before committing

1. `python3 build.py` was run after the last change and says "All good". It fills in the menu and post lists, and checks every local link and image.
2. Looked at the changed page on a wide screen and at 390px, in light and dark.
3. Nothing from "Never public" or `CLAUDE.local.md` is in it.
4. `git status` does not show `CLAUDE.local.md` or `Claude outputs/`.

If he changes a decision, update the file that covers it. A private decision goes in `CLAUDE.local.md`, never in `.claude/`.
