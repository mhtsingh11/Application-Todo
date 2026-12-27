import base64
import html
import io


def _uri(img):
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{status}: {name}</title>
<style>
:root{{color-scheme:light dark;--bg:#fff;--fg:#182026;--line:#c9d1d8}}
@media(prefers-color-scheme:dark){{:root{{--bg:#14181c;--fg:#e8edf1;--line:#3a444d}}}}
body{{margin:0;font:15px/1.5 system-ui,sans-serif;background:var(--bg);color:var(--fg)}}
header{{padding:20px 24px;color:#fff;background:{color}}}
h1{{margin:0;font-size:22px}} header p{{margin:4px 0 0}}
main{{padding:24px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}}
figure{{margin:0}} img{{max-width:100%;display:block;border:1px solid var(--line)}}
.overlay{{position:relative;display:inline-block;max-width:100%}}
.overlay img+img{{position:absolute;left:0;top:0;opacity:.5}}
input{{width:min(400px,100%)}}
</style></head><body>
<header><h1>{status}: {name}</h1><p>{message}</p></header>
<main>
<div class="grid">
<figure><figcaption>Baseline</figcaption><a href="{base}" download="baseline.png"><img src="{base}" alt="Baseline"></a></figure>
<figure><figcaption>Actual</figcaption><a href="{act}" download="actual.png"><img src="{act}" alt="Actual"></a></figure>
<figure><figcaption>Difference (red = changed, blue = ignored)</figcaption><a href="{diff}" download="diff.png"><img src="{diff}" alt="Difference"></a></figure>
</div>
<h2>Overlay</h2>
<p><label>Baseline to actual <input type="range" min="0" max="100" value="50"
 oninput="document.getElementById('top').style.opacity=this.value/100"></label></p>
<div class="overlay"><img src="{base}" alt=""><img id="top" src="{act}" alt=""></div>
</main></body></html>
"""


def write_report(result, base, act, diff):
    result.report_path.parent.mkdir(parents=True, exist_ok=True)
    result.report_path.write_text(TEMPLATE.format(
        status="PASSED" if result.passed else "FAILED",
        color="#17663a" if result.passed else "#a8132f",
        name=html.escape(result.name), message=html.escape(result.message),
        base=_uri(base), act=_uri(act), diff=_uri(diff)), encoding="utf-8")
