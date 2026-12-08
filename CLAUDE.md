# Portfolio site: context for Claude

Last updated: 8 December 2026

Manuel Villavieja Romero's portfolio, a static site for GitHub Pages at
https://manuelvillaviejaromero.github.io (repo `ManuelVillaviejaRomero/manuelvillaviejaromero.github.io`).
The repo is **private** until Manuel says otherwise. Never make it public or turn on Pages without his clear go-ahead in chat.

**Manuel designs and edits the site's pages himself, in a Design chat** (see `DESIGN_PROMPT.md`). Do not change the pages, styles or images unless he asks. Repo housekeeping (this file, the prompt, the CV file, the checker) is fine when he asks for it.

Manuel is a second-year MEng Aerospace Engineering student at the University of Bath (2025 to 2030, with a year in industry), looking for a 12-month industrial placement in 2027–28.

## How the site is built

Plain HTML and CSS, with no build step and no JavaScript.

| Path | What it is |
|---|---|
| `index.html` | Home page: hero, project cards, coursework summaries, skills, about and contact |
| `projects/<name>.html` | One page per project, linked from its card |
| `styles.css` | All the styling. Light and dark follow the visitor's system setting. Project-page styles are under "Project pages" |
| `assets/img/` | Card images (16:9 WebP, 960×540 or 640×360) and one folder of images per project |
| `assets/cv.pdf` | Web copy of the CV, with the phone numbers removed. Not linked from the site yet |
| `tools/check_site.py` | Checks links, anchors, image sizes, alt text and the writing-style rules |
| `DESIGN_PROMPT.md` | The prompt Manuel uses to start a Design chat about the site |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

The project pages link to each other in a loop, in this order: missile-cfd, hollowpoint, worldgen, neurax, arduino-lcd-serial, python-mini-projects, then back to missile-cfd. When you add a page, update the previous and next links of its neighbours.

## Projects

| Project | Page | Repo | Local folder |
|---|---|---|---|
| Mach 3 missile CFD | `projects/missile-cfd.html` | `missile-cfd` | `C:\Users\PC\missile-cfd` (the Ansys project itself is in OneDrive, `Escritorio\research progect`) |
| Hollowpoint | `projects/hollowpoint.html` | `hollowpoint` (release v1.0 holds the .exe) | `C:\Users\PC\Hollowpoint` |
| worldgen | `projects/worldgen.html` | `worldgen` | `C:\Users\PC\worldgen` |
| Neurax | `projects/neurax.html` | `neurax` | `C:\Users\PC\Neurax` |
| Arduino LCD and serial control | `projects/arduino-lcd-serial.html` | `arduino-lcd-serial` | `C:\Users\PC\arduino-lcd-serial` |
| Python mini-projects | `projects/python-mini-projects.html` | `python-mini-projects` | `C:\Users\PC\python-mini-projects` |

All the repos belong to `ManuelVillaviejaRomero` and are private for now.

These are on his CV but not on the site yet, because there are no photos: the 3D-printed robot arm (CAD in OneDrive, `RobotARM`), the 5-inch FPV drone and the Team Bath Hydrobotics float probe caps. Add pages for them when Manuel provides photos or CAD screenshots.

## Rules for the content

- **Facts:** only what Manuel's CV, his notes or the project repos support. Never invent achievements, roles, numbers or motives. When unsure, ask him.
- **Voice:** plain and concrete, with British spelling. No contractions, semicolons or em dashes. "We" for team work and "I" only for his own part. Numbers one to nine in words, and digits with units (214 N, 30 cm, 87%).
- **Skills:** at the strength his CV states. For example, Autodesk Inventor is beginner level, so never write "extensive".
- **AI credit:** projects built with Claude Code say so on their page and in their README.
- **Coursework:** short summaries only, never reports, code or files. The Titan aerocapture card is hidden in an HTML comment until it has been marked (it was due on 11 Dec 2026). The Team Bath Racing Electric card is a hidden placeholder.
- **Privacy:** no phone numbers or home address anywhere on the site.

## How the images were made

- **Hollowpoint:** screenshots from the game's playtest bot in `Hollowpoint\build\shots`, converted to WebP.
- **worldgen:** rendered from worldgen's own code. The lab view runs `apps/tectonics_lab.py` headless (`SDL_VIDEODRIVER=dummy`) with Earth's radius, 120 km cells, nine plates, 29% land, seed 42 and 130 steps. Use worldgen's venv Python.
- **Neurax:** Playwright (`playwright-core` from `Neurax\node_modules`) driving local Chrome against the Vite dev server on port 5173.
- **Python mini-projects:** window captures with the Win32 `PrintWindow` call. The tkinter windows are not DPI-aware at 150% scaling, so crop each capture to its top-left 1/1.5.
- **Missile CFD:** Manuel's own Ansys screenshots, from `missile-cfd\images`.
- **Arduino:** hand-written SVG diagrams, based on the notes at the top of the sketch.
- **CV:** the newest PDF export of his master CV with the phone-number line replaced by his email, using PyMuPDF (the Store Python 3.12 has it). Never edit the master CV itself.

## Before every commit

1. Run `tools/check_site.py` with a Python that has Pillow (worldgen's venv works). Its "long sentence" warnings for tag lists and tables are false alarms.
2. Preview with `python -m http.server 8123 --directory C:\Users\PC\portfolio` and look at every page you changed, at desktop and phone width.
3. Commit with a clear message and push. The repo stays private.

## Open question for Manuel

- CFD nose pressure: the final screenshot's legend says 1.05 MPa, but his notes say 1.15 MPa. The site uses 1.05 until he confirms.
