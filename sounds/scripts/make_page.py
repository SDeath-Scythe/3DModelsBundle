"""python3 sounds/scripts/make_page.py   puts the three sounds in one page, sounds.html, that opens without anything else. Needs numpy and ffmpeg, as make_sounds.py does."""
import base64, html, subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]; FONTS = HERE.parent / 'walkthrough' / 'page' / 'fonts'
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
SOUNDS = [('fountain', 'Courtyard fountain', 'Thin jets falling into a stone bowl. Louder as you walk up to it, and soft from behind the door.', 9),
          ('lobby-music', 'Lobby music', 'A slow tune for an electric piano and a soft bass, made for this hotel. Also in the lifts and the lounges.', 16 * 4 * 60 / 69),
          ('lift-bell', 'Lift bell', 'Two soft notes when the lift has come.', 0)]


def bars(key, n=96):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', HERE / f'{key}.mp3', '-f', 'f32le', '-ac', '1', '-ar', '22050', '-'], capture_output=True, check=True).stdout
    x = np.abs(np.frombuffer(raw, 'f4')); v = np.array([np.sqrt((c ** 2).mean()) for c in np.array_split(x, n)]); v = v / v.max()
    return ''.join(f'<rect x="{i * 6}" y="{30 - 28 * a:.1f}" width="3.4" height="{56 * a + 4:.1f}" rx="1.7"/>' for i, a in enumerate(v))


cards = ''.join(f'''<article data-loop="{loop}"><button aria-label="Play {html.escape(name.lower())}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="p" d="M8 5l11 7-11 7z"/><path class="s" d="M8 6v12M16 6v12"/></svg></button>
<div><h2>{name}</h2><p>{text}</p><svg class="wave" viewBox="0 0 576 64" preserveAspectRatio="none" aria-hidden="true">{bars(key)}</svg></div><script type="text/plain">{b64(HERE / f"{key}.mp3")}</script></article>''' for key, name, text, loop in SOUNDS)
faces = ''.join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(data:font/woff2;base64,{b64(f)})}}" for w, f in ((int(f.stem.split('-')[-2]), f) for f in sorted(FONTS.glob('*.woff2')) if f.stem.split('-')[-2].isdigit()))
(HERE / 'sounds.html').write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hotel sounds</title><style>{faces}
:root{{--bg:#f1eeea;--card:#fffdfa;--ink:#292521;--soft:#6d665e;--accent:#b5502b;--line:#e2dcd4}}*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.5 Poppins,system-ui,sans-serif;min-height:100vh;display:grid;place-content:center;padding:32px max(16px,4vw)}}main{{width:min(720px,92vw)}}
h1{{font-size:clamp(30px,6vw,52px);line-height:1.1;font-weight:600;letter-spacing:-.02em;margin:0 0 28px}}h1 span{{display:block;color:var(--accent)}}
article{{display:flex;gap:20px;align-items:center;background:var(--card);border-radius:26px;padding:22px 24px;margin:0 0 16px;box-shadow:0 10px 30px rgb(60 45 30/.09)}}article>div{{flex:1;min-width:0}}h2{{font-size:19px;font-weight:600;margin:0}}p{{margin:2px 0 12px;color:var(--soft);font-size:15px}}
button{{flex:none;width:60px;height:60px;border-radius:50%;border:0;background:var(--ink);color:#fff;cursor:pointer;display:grid;place-items:center}}button:focus-visible{{outline:3px solid var(--accent);outline-offset:3px}}button svg{{width:24px;height:24px;fill:currentColor;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}.p{{stroke-width:1}}.s,.on .p{{display:none}}.on .s{{display:inline}}.on button{{background:var(--accent)}}
.wave{{display:block;width:100%;height:44px;fill:var(--line)}}.on .wave{{fill:var(--accent)}}.foot{{font-size:14px;margin:20px 4px 0}}
</style></head><body><main><h1>Hotel sounds <span>for the walk through</span></h1>{cards}<p class="foot">Made from numbers alone by <b>sounds/scripts/make_sounds.py</b>. No recording, no sample and nobody else's tune is in them.</p></main><script>
let ctx; const E = .25;
for (const a of document.querySelectorAll('article')) {{
  const b = a.querySelector('button'), loop = +a.dataset.loop, say = b.getAttribute('aria-label'); let src = null, buf = null;
  const off = () => {{ src = null; a.classList.remove('on'); b.setAttribute('aria-label', say); }};
  b.onclick = async () => {{
    if (a.classList.contains('on')) {{ const s = src; off(); s?.stop(); return; }}
    ctx ||= new (window.AudioContext || window.webkitAudioContext)(); ctx.resume(); a.classList.add('on'); b.setAttribute('aria-label', say.replace('Play', 'Stop'));
    try {{ buf ||= await ctx.decodeAudioData(Uint8Array.from(atob(a.querySelector('script').textContent), c => c.charCodeAt(0)).buffer); }} catch {{ off(); return; }}
    if (!a.classList.contains('on')) return; const s = src = ctx.createBufferSource(), g = ctx.createGain(); g.gain.value = .6; s.buffer = buf; s.connect(g).connect(ctx.destination);
    if (loop) {{ s.loop = true; s.loopStart = E; s.loopEnd = E + loop; }} s.onended = () => {{ if (src === s) off(); }}; s.start(0, loop ? E : 0);
  }};
}}
</script></body></html>''', encoding='utf-8')
print('sounds.html', round((HERE / 'sounds.html').stat().st_size / 1e6, 2), 'MB')
