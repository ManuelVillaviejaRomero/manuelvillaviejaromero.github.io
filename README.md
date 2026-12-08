# manuelvillaviejaromero.github.io

My portfolio site. Once this repo is public, it's live at
https://manuelvillaviejaromero.github.io

Plain HTML and CSS, with no build step. To change it:

- home page: `index.html` (each project is one `<article class="card">` block)
- project pages: `projects/<name>.html`, one per project, linked from the cards
- colours and layout: `styles.css`
- images: `assets/img/` (card images are 16:9, about 960×540, and each project page has its own folder)
- CV: `assets/cv.pdf` (web copy without phone numbers)

To add a project, copy a card in `index.html` and one of the pages in `projects/`,
then update the "previous" and "next" links at the bottom of the neighbouring pages.

`CLAUDE.md` explains the whole site to Claude, and `UPDATE_PROMPT.md` is the prompt
to paste into Claude Code when the site needs bringing up to date.
Run `python tools/check_site.py` before pushing.

Push to `main` and GitHub Pages republishes the site within a minute or two.
