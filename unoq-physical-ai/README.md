# UNO Q Physical AI Workshop

Docs for the one-day (about 3½ hour) Edge AI workshop with the Arduino UNO Q and Edge Impulse. Built with Docusaurus, using the same theme as [docs.edgeaicamp.in](https://docs.edgeaicamp.in).

## Run locally

Uses [Bun](https://bun.sh).

```bash
bun install
bun run start   # local dev server
bun run build   # production build in build/
```

`start` and `build` first zip each App in `apps/` into `static/apps/` for download.

### Slides

The deck is built from `slides/` (Arduino theme, reveal.js) into one offline file:

```bash
bun run slides   # writes static/slides/one-day/index.html
```

Edit `slides/deck.html` for content and `slides/theme.css` for styling.

## Structure

- `docs/`: workshop pages (`intro.mdx` is the home page)
- `FACILITATOR.md`: board, network and fallback prep for running the workshop
- `apps/`: App Lab Apps participants import (zipped automatically)
- `static/img/setup/`: board setup diagrams
- `slides/`: deck source (content, theme, reveal.js, fonts)
- `static/slides/one-day/`: the built deck (single HTML file)
