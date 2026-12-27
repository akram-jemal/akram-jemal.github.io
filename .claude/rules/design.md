# Prompt, the design language

The design language is called Prompt: one font, one accent, one mark. Everything else is dark text on paper. He built it with Claude on a design canvas on 2026-12-26. Change it only when he asks.

- Colors are variables at the top of `style.css`. Use them; don't add new ones without asking him.

| Use | Variable | Light | Dark |
|---|---|---|---|
| Page background | `--bg` | `#FAFAF7` | `#121514` |
| Code boxes, photo panel | `--surface` | `#F1F0EB` | `#1B1F1D` |
| Text and titles | `--text` | `#1B1F1D` | `#E6E9E7` |
| Dates, captions, reading times | `--grey` | `#5A625E` | `#9AA39E` |
| Borders and rules | `--line` | `#C4C8C1` | `#3A413D` |
| Links, heading mark, link logos | `--link` | `#13774F` | `#6EDFAE` |
| Visited link | `--visited` | `#4F6B5E` | `#9DB3A9` |
| Technical words (`<code>`) | `--code` | `#A8421A` | `#F0A77A` |
| Selected text, hover highlight | `--select` | `#D7F2E4` | `#1F5F47` |

- Mint is only for things you can click, plus the heading mark. Rust is only for exact technical values. No third color.
- One font everywhere: JetBrains Mono, regular and bold, from `assets/fonts/` (never a CDN). `OFL.txt` beside the files is its license and must stay. Fallback: Menlo, Consolas, monospace.
- Sizes: page title 1.6rem bold, section heading 1.15rem bold, body .9375rem with line height 1.7, dates and code .8125rem.
- Technical words: put literal values in `<code>`: bytes (`FF D8`), file names, addresses, ports, field names, commands. Inside a `<pre>`, wrap only the bytes the text is pointing at. Plain acronyms such as DNS or TLS stay as normal text.
- One column, 42rem wide, about 74 characters a line. Left-aligned, never justified.
- The menu stays at the top while scrolling. Each item is a 44px tall block so it is easy to tap. The current page is bold with a mint bar. A thin line runs under the menu. On phones, four or more tabs wrap onto a second row, and the menu then scrolls away with the page. No hamburger menu.
- The light and dark button is an icon at the right of the menu: a moon in light mode, a sun in dark mode. Both SVGs are in the page; `style.css` shows the right one.
- Every `<h2>` gets a mint `>` in the left margin, from `style.css`. On phones it sits closer to the heading, so it stays clear of the screen edge. Don't type it into the page. The page title (`<h1>`) has no mark.
- Links get the highlight color behind them on hover.
- The headshot is a cut-out with a see-through background. It sits on the surface color inside a thin line, so it works in both modes.
- The 404 page is the one exception: a joke and a moving picture, centered on the screen.
- No cards, shadows, gradients, rounded boxes, animated effects or banners. No site logo. A project's logo appears only in its own post.
- Icons appear in two places only: the light and dark button, and the row of four links on the home page. They are drawn inside the page as SVG, never loaded from a CDN. GitHub and X come from Simple Icons (CC0); LinkedIn and CV from Font Awesome Free (CC BY 4.0), so keep the credit comment above them. GitHub, LinkedIn and X are logo only, with `aria-label` and `title`; CV keeps its word.
- Styling goes in `style.css`, never inside a page.
