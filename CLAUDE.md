# Portfolio site: context for Claude

Last updated: 29 December 2026

Manuel Villavieja Romero's portfolio, a static site on GitHub Pages at
https://manuelvillaviejaromero.github.io (repo `ManuelVillaviejaRomero/manuelvillaviejaromero.github.io`).
Manuel asked for it to go live on 8 December 2026, so the repo and the site are **public**. Every file
and every commit in this repo is public: never commit phone numbers, a home address, unmarked
coursework files or notes about other people.

Manuel works on the design with Claude in a Claude Code session in this folder (Claude Design became
part of Claude on 1 Dec 2026). Change the look only when he asks. Push to `main` and Pages republishes
the site in a minute or two.

Manuel is a second-year MEng Aerospace Engineering student at the University of Bath (2025 to 2030, with a year in industry), looking for a 12-month industrial placement in 2027–28.

## The look

Manuel chose it on 8 December 2026: option A "Blueprint" from his Design canvas, with option B's
"Terminal" font and touches. It is a black drawing sheet with terminal details.

- Black base with a faint grid. Yellow (`#ffd21f`) is for actions and links, orange (`#ff6a13`) for annotations and numbering. Dark only, with no light theme.
- JetBrains Mono for all text, loaded from Google Fonts.
- Section labels such as `[ 02 ] ~$ ls projects/`, window bars on the project cards, a blinking cursor after his name, and the contact section laid out as a drawing title block.
- Project pages number their sections (`[ 01 ]`) and figures (`FIG. 01`) with CSS counters, and draw orange crosshairs on the figure corners.
- The hero headline is just his name. He did not like "I build simulations, games and electronics", so do not bring it back.

## How the site is built

Plain HTML and CSS, with no build step and no JavaScript.

| Path | What it is |
|---|---|
| `index.html` | Home page: hero, Selected work strip, the snowmobile section, all projects, coursework, skills, about and contact |
| `about.html` | About page: Manuel outside engineering (sport, faith, growing up, grit and his vision), from his own exponential README |
| `projects/<name>.html` | One page per project, linked from its card |
| `templates/project.html` | A blank project page to copy. It is not linked, and `robots.txt` keeps it out of search results |
| `styles.css` | All the styling, in sections that follow the page from top to bottom |
| `assets/img/` | Card images (16:9 WebP) and one folder of images per project |
| `assets/cv.pdf` | Web copy of the CV, with the phone numbers removed. Linked from the header, the hero and the contact block |
| `tools/check_site.py` | Checks every page at the top level and in `projects/`: links, anchors, image sizes, alt text and the writing-style rules |
| `robots.txt` | Keeps `templates/` and `tools/` out of search results |
| `DESIGN_PROMPT.md` | An older prompt for starting a separate Design chat about the site |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

**Selected work** is a strip of tiles that scrolls sideways on its own, like a logo marquee (Manuel sent
a screen recording of the effect he wanted). The track holds two identical lists and slides left by one
list, so the loop has no gap. It pauses on hover, on keyboard focus and with its Pause button, which is
a checkbox, so no JavaScript is needed. It stands still for visitors who ask for reduced motion. Tiles
are greyscale until hovered, and in colour on touch screens.

**The snowmobile section** (`#snowmobile`) shows how a project can have its own section on the home page:
text and key numbers (`.feature` and `.stats`), a line drawing, then three pictures (`.shots`).

**Drawings and charts** are inline SVG inside a `<div class="sheet">`, so they use the site's font and
colours through the `dw-` and `ch-` classes. Wide ones scroll sideways inside their frame on a phone.

**Clips** are short silent MP4 files in a `<figure class="clip">`. Each is followed by a still picture with
the class `clip-still`, which replaces it for visitors who ask for reduced motion.

## Adding a project

1. Copy `templates/project.html` to `projects/<repo-name>.html`. Fill in everything in square brackets and delete the comment at the top.
2. Put its images in `assets/img/<repo-name>/` as WebP, and a 16:9 card image at `assets/img/<repo-name>.webp`. Every `<img>` needs `width` and `height` that match the file, and alt text.
3. In `index.html`, copy one `<article class="card">` under All projects and give it the next number in its window bar.
4. To feature it in Selected work, copy one `<li>` tile into **both** lists of the strip. The copy in the second list keeps `tabindex="-1"` on its link.
5. Update the previous and next links of its neighbours. The project pages link in a loop, in this order: missile-cfd, hollowpoint, worldgen, neurax, arduino-lcd-serial, python-mini-projects, snowmobile-shaft, titan-aerocapture, then back to missile-cfd. Their labels are numbered `[ 01 ]` to `[ 08 ]` in the same order.
6. Run the checks below, then commit and push.

## Projects

| Project | Page | Repo | Local folder |
|---|---|---|---|
| Mach 3 missile CFD | `projects/missile-cfd.html` | `missile-cfd` | `C:\Users\PC\missile-cfd` (the Ansys project itself is in OneDrive, `Escritorio\research progect`) |
| Hollowpoint | `projects/hollowpoint.html` | `hollowpoint` (release v1.0 holds the .exe) | `C:\Users\PC\Hollowpoint` |
| worldgen | `projects/worldgen.html` | `worldgen` | `C:\Users\PC\worldgen` |
| Neurax | `projects/neurax.html` | `neurax` | `C:\Users\PC\Neurax` |
| Arduino LCD and serial control | `projects/arduino-lcd-serial.html` | `arduino-lcd-serial` | `C:\Users\PC\arduino-lcd-serial` |
| Python mini-projects | `projects/python-mini-projects.html` | `python-mini-projects` | `C:\Users\PC\python-mini-projects` |
| Snowmobile drive shaft | `projects/snowmobile-shaft.html` | none, as it is coursework | OneDrive, `Escritorio\Y2 Course\Shaft design` |
| Titan aerocapture | `projects/titan-aerocapture.html` | none, as it is coursework | OneDrive, `Escritorio\Y2 Course\Computation` |

The project repos belong to `ManuelVillaviejaRomero`. On 8 December 2026 they were still private, so
their Code links only work for Manuel until he makes them public.

The snowmobile shaft (ME22007) was a group of four. Manuel did the drive, bearing and stiffness calculations and the FEA, so those are "I" and the rest is "we".

These are on his CV but not on the site yet, because there are no photos: the 3D-printed robot arm (CAD in OneDrive, `RobotARM`), the 5-inch FPV drone and the Team Bath Hydrobotics float probe caps. Add pages for them when Manuel provides photos or CAD screenshots.

## Rules for the content

- **Facts:** only what Manuel's CV, his notes or the project repos support. Never invent achievements, roles, numbers or motives. When unsure, ask him.
- **Voice:** plain and concrete, with British spelling. No contractions, semicolons or em dashes. "We" for team work and "I" only for his own part. Numbers one to nine in words, and digits with units (214 N, 30 cm, 87%).
- **Skills:** at the strength his CV states. For example, Autodesk Inventor is beginner level, so never write "extensive".
- **AI credit:** projects built with Claude Code say so on their page and in their README.
- **Coursework:** short summaries by default. Manuel chose to give the snowmobile shaft its own page with pictures (10 December 2026). Never publish reports, module briefs, code, calculation sheets, or the names or drawings of teammates. He asked for a page on the Titan aerocapture simulation on 29 December 2026. Its code and its density table, which the module supplied, stay off the site. The Team Bath Racing Electric card is a hidden placeholder. HTML comments are visible in the page source, so never put anything private in them.
- **About page:** only Manuel's life outside engineering and work, as he asked on 12 December 2026. Engineering belongs on the rest of the site. The text is his own, from his public exponential README. Keep his words and only bring them in line with the rules above (for example, no contractions). Update it when he updates the README.
- **Privacy:** no phone numbers or home address anywhere on the site or in the repo.

## How the images were made

- **Hollowpoint:** screenshots from the game's playtest bot in `Hollowpoint\build\shots`, converted to WebP.
- **worldgen:** rendered from worldgen's own code. The lab view runs `apps/tectonics_lab.py` headless (`SDL_VIDEODRIVER=dummy`) with Earth's radius, 120 km cells, nine plates, 29% land, seed 42 and 130 steps. Use worldgen's venv Python.
- **Neurax:** Playwright (`playwright-core` from `Neurax\node_modules`) driving local Chrome against the Vite dev server on port 5173.
- **Python mini-projects:** window captures with the Win32 `PrintWindow` call. The tkinter windows are not DPI-aware at 150% scaling, so crop each capture to its top-left 1/1.5.
- **Missile CFD:** Manuel's own Ansys screenshots, from `missile-cfd\images`.
- **Arduino:** hand-written SVG diagrams, based on the notes at the top of the sketch.
- **Snowmobile shaft:** the Ansys pictures are cropped from Manuel's own screenshots of 17 November 2026, keeping only the Ansys viewport. The clip is his Fusion recording of 18 November, cropped, nine times faster and without sound. The sketch is his, turned into white lines. The shaft drawing and the bending moment chart are inline SVG made from the group's numbers. Do not use the final drawings (a teammate drew them, on the university template) or the pictures in the module brief.
- **Titan aerocapture:** the two 3D pictures are crops of the graph that the group's program draws. The three-angle drawing is inline SVG. Its paths were rebuilt from the group's 2D results (orbit heights, landing sites and landing time), with a density curve fitted to match them.
- **CV:** `tools/update_cv.py` makes `assets/cv.pdf` from the official PDF, `CV/Villavieja_Manuel_CV_Bath_AeroEng.pdf` in the private `placements` repo, with the phone numbers removed. Manuel asked on 29 December 2026 for the site copy to follow that file. Never edit the official CV itself.

## Before every commit

1. Run `tools/check_site.py` with a Python that has Pillow (worldgen's venv works). Set `PYTHONIOENCODING=utf-8` first, or the console crashes on the arrows. Its "long sentence" warnings for tag lists, navigation and tables are false alarms.
2. Preview with `python -m http.server 8123 --bind 127.0.0.1 --directory C:\Users\PC\portfolio` and open http://127.0.0.1:8123 in Chrome. Look at every page you changed, at desktop and phone width.
3. Commit with a clear message and push. Remember that the repo is public.

## Open question for Manuel

- CFD nose pressure: the final screenshot's legend says 1.05 MPa, but his notes say 1.15 MPa. The site uses 1.05 until he confirms.
