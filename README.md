# manuelvillaviejaromero.github.io

My portfolio site, live at https://manuelvillaviejaromero.github.io

Plain HTML and CSS, with no build step and no JavaScript. Push to `main` and GitHub Pages
republishes the site within a minute or two.

- home page: `index.html`
- project pages: `projects/<name>.html`, one per project
- a blank project page to copy: `templates/project.html`
- look and layout: `styles.css`
- images: `assets/img/` (card images are 16:9, and each project page has its own folder)
- CV: `assets/cv.pdf` (web copy without phone numbers)

To add a project, copy `templates/project.html` into `projects/`, add a card to `index.html`
(and a tile to the Selected work strip to feature it), then update the previous and next links
on the neighbouring pages. `CLAUDE.md` has the full checklist.

Run `python tools/check_site.py` before pushing.
