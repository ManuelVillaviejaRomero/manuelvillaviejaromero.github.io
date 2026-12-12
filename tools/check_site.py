"""Check the portfolio: local links and anchors, tag balance, image sizes, alt text and style rules.

Run with a Python that has Pillow (worldgen's venv works):
    python tools/check_site.py
"Long sentence" warnings for tag lists and table cells are false alarms.
"""
import re
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PAGES = [*sorted(ROOT.glob("*.html")), *sorted((ROOT / "projects").glob("*.html"))]
VOID = {"meta", "link", "img", "br", "hr", "input", "source"}
AVOID = ["passionate", "leverage", "robust", "showcase", "innovative", "unique", "cutting-edge",
         "moreover", "furthermore", "additionally", "i believe", "truly", "excited", "thrive",
         "pivotal", "invaluable", "foster", "delve", "seamless"]
CONTRACTIONS = re.compile(r"\b(\w+n't|I'm|it's|that's|you're|we're|they're|I've|I'd|I'll|there's|what's)\b", re.I)
PHONE = re.compile(r"\+?\(?\d{2,3}\)?[\s-]?\d{3}[\s-]?\d{3}[\s-]?\d{3,4}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.errors, self.refs, self.ids, self.imgs, self.text = [], [], [], set(), [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if k in a:
                self.refs.append(a[k])
        if tag == "img":
            self.imgs.append(a)
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            self.errors.append(f"line {self.getpos()[0]}: </{tag}> but open is {self.stack[-1] if self.stack else None}")

    def handle_data(self, data):
        if self.stack and self.stack[-1][0] in ("style", "script"):
            return
        self.text.append(data)


parsed = {}
for p in PAGES:
    pg = Page()
    pg.feed(p.read_text(encoding="utf-8"))
    parsed[p.resolve()] = pg

problems = 0
for p, pg in parsed.items():
    name = p.relative_to(ROOT)
    for e in pg.errors + [f"unclosed {t}" for t in pg.stack]:
        print(f"[tags] {name}: {e}"); problems += 1
    for ref in pg.refs:
        if ref.startswith(("http://", "https://", "mailto:")):
            continue
        path, _, frag = ref.partition("#")
        target = (p.parent / path).resolve() if path else p
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            print(f"[link] {name}: missing {ref}"); problems += 1
        elif frag and target.suffix == ".html":
            tp = parsed.get(target.resolve())
            if tp and frag not in tp.ids:
                print(f"[anchor] {name}: #{frag} not in {target.name}"); problems += 1
    for im in pg.imgs:
        f = (p.parent / im["src"]).resolve()
        if not f.exists():
            continue
        if f.suffix == ".svg":
            vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', f.read_text(encoding="utf-8"))
            w, h = int(vb.group(1)), int(vb.group(2))
        else:
            w, h = Image.open(f).size
        if (int(im.get("width", 0)), int(im.get("height", 0))) != (w, h):
            print(f"[size] {name}: {im['src']} attrs {im.get('width')}x{im.get('height')} but file is {w}x{h}"); problems += 1
        if not im.get("alt"):
            print(f"[alt] {name}: {im['src']} has no alt text"); problems += 1
    text = " ".join(pg.text)
    for m in CONTRACTIONS.finditer(text):
        print(f"[style] {name}: contraction '{m.group(0)}'"); problems += 1
    for m in PHONE.finditer(text):
        print(f"[privacy] {name}: looks like a phone number: {m.group(0)}"); problems += 1
    for bad in ["—", ";", " %"]:
        for m in re.finditer(re.escape(bad), text):
            print(f"[style] {name}: '{bad}' in ...{text[max(0, m.start() - 40):m.end() + 20]!r}"); problems += 1
    low = text.lower()
    for w in AVOID:
        if re.search(rf"\b{re.escape(w)}\b", low):
            print(f"[style] {name}: avoid-word '{w}'"); problems += 1
    for m in re.finditer(r"[^.!?]*[.!?]", re.sub(r"\s+", " ", text)):
        n = len(m.group(0).split())
        if n > 40:
            print(f"[style] {name}: {n}-word sentence (false alarm if it is a tag list or table): {m.group(0).strip()[:70]}..."); problems += 1
print(f"checked {len(PAGES)} pages, {problems} item(s) to look at")
