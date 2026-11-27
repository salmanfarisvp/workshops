"""Build the workshop deck into one offline HTML file.

    python3 slides/build.py

Inputs (all in slides/): deck.html (slide content), theme.css (Arduino theme),
vendor/ (reveal.js 5.1.0, MIT), fonts/ (Open Sans, Roboto Mono, OFL), speaker.png.
Setup diagrams come from static/img/setup/. Output: static/slides/one-day/index.html
"""
import base64
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
OUT = SITE / "static" / "slides" / "one-day" / "index.html"


def read(p):
    return (HERE / p).read_text(encoding="utf-8")


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def inline_svg(name):
    svg = (SITE / "static" / "img" / "setup" / name).read_text(encoding="utf-8")
    return re.sub(r"<\?xml[^>]*\?>", "", svg).strip()


theme = read("theme.css")
theme = theme.replace("url(fonts/OpenSans.ttf)", "url(" + data_uri(HERE / "fonts/OpenSans.ttf", "font/ttf") + ")")
theme = theme.replace("url(fonts/RobotoMono.ttf)", "url(" + data_uri(HERE / "fonts/RobotoMono.ttf", "font/ttf") + ")")

slides = read("deck.html")
slides = slides.replace("{{SPEAKER}}", data_uri(HERE / "speaker.png", "image/png"))
slides = slides.replace("{{SVG_USB}}", inline_svg("mode-usb.svg"))
slides = slides.replace("{{SVG_HUB}}", inline_svg("mode-network-hub.svg"))

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}
# {{IMG:img/arduino/mode-pc.jpg}} -> data URI of static/img/arduino/mode-pc.jpg
slides = re.sub(r"\{\{IMG:([^}]+)\}\}",
                lambda m: data_uri(SITE / "static" / m.group(1), MIME[pathlib.Path(m.group(1)).suffix.lower()]),
                slides)

FS_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>'

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>UNO Q Physical AI Workshop · Slides</title>
<style>{read("vendor/reveal.css")}</style>
<style>{theme}</style>
</head>
<body>
<button id="fsbtn" type="button" aria-label="Full screen">{FS_ICON}<span>Full screen</span></button>
<div class="reveal"><div class="slides">
{slides}
</div></div>
<div id="brandbar"><span>UNO Q Physical AI Workshop</span><span>salmanfarisvp.com/workshops</span></div>
<script>{read("vendor/reveal.js")}</script>
<script>{read("vendor/notes.js")}</script>
<script>
Reveal.initialize({{width:1920,height:1080,margin:0,center:false,hash:true,slideNumber:'c/t',transition:'fade',backgroundTransition:'fade',plugins:[RevealNotes]}});
function bar(e){{const s=e.currentSlide;document.body.classList.toggle('no-bar',s.classList.contains('nobar'));document.body.classList.toggle('on-dark',s.classList.contains('dark'));}}
Reveal.on('ready',bar);Reveal.on('slidechanged',bar);
// Full-screen button (also works inside the docs iframe: it has allowfullscreen)
const fsbtn=document.getElementById('fsbtn');
fsbtn.addEventListener('click',()=>{{
  if(document.fullscreenElement){{document.exitFullscreen();}}
  else{{document.documentElement.requestFullscreen().catch(()=>{{window.open(location.href,'_blank');}});}}
}});
document.addEventListener('fullscreenchange',()=>{{
  fsbtn.querySelector('span').textContent=document.fullscreenElement?'Exit full screen':'Full screen';
}});
</script>
</body></html>
"""

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"wrote {OUT.relative_to(SITE)} ({len(html) // 1024} KB)")
