# Builds the concept pages kite-night.html (minimal + 3D), kite-spec.html (maximal + 3D) and mini-glass.html (minimal + glass),
# from website/index.html's realistic-drone core plus each concept's own layout,
# loader and scroll choreography. index.html itself is never modified.
#   python tools/build_concepts.py        (run from the website folder)
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
src = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()

# ---------- pieces shared with index.html ----------
mod = src[src.index('<script type="module">'):]
CORE = mod[mod.index("import * as THREE from 'three';"):mod.index('function buildExplode(model) {')]
IMPORTMAP = src[src.index('<link rel="preconnect" href="https://cdn.jsdelivr.net"'):src.index('<style>')]
SIZE = re.search(r"SIZE = (\d+);", src).group(1)

ARROW = ''   # buttons say what they do; no decorative arrows
THEME_BTN = '''<button class="theme" id="theme" type="button" aria-label="Switch to dark mode">
      <svg class="sun" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="10" cy="10" r="3.6"/><path d="M10 1.8v2M10 16.2v2M1.8 10h2M16.2 10h2M4.2 4.2l1.4 1.4M14.4 14.4l1.4 1.4M4.2 15.8l1.4-1.4M14.4 5.6l1.4-1.4"/></svg>
      <svg class="moon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 12.4A7 7 0 0 1 7.6 3.5a7 7 0 1 0 8.9 8.9Z"/></svg>
    </button>'''
NAV = f'''<header class="nav" id="nav"><div class="wrap">
  <a class="logo" href="#top" aria-label="AtumX home">ATUM<b>X</b></a>
  <nav class="links" aria-label="Main">
    <a href="#features">Products</a><a href="#features">Resources</a><a href="#top">Blog</a><a href="#top">Compare Us</a><a href="#top">About Us</a><a href="#top">Constructa <span>Free</span></a>
  </nav>
  <div class="navr">
    {THEME_BTN}
    <details class="menu"><summary>Menu</summary><ul>
      <li><a href="#features">Products</a></li><li><a href="#features">Resources</a></li><li><a href="#top">Blog</a></li><li><a href="#top">Compare Us</a></li><li><a href="#top">About Us</a></li><li><a href="#top">Constructa (free)</a></li>
    </ul></details>
    <a class="btn" href="#enquiry"><span class="long">Apply for free demo</span><span class="short">Free demo</span></a>
  </div>
</div></header>'''
FEATURES = [
  ('One brain, many robots.', 'Connect sensors, attach servos, nothing stops the build. The WINGZ board that flies KITE also drives a desk robot, a robot arm and a walker.', 'img/lineup.jpg', 1100, 374, 'WINGZ board running a desk robot, a robot arm and a walker'),
  ('Practise before you fly.', 'Learning Space is a 3D drone simulator. Open the IMU Lab to see how the gyroscope and accelerometer steer the drone, explore PID, Fusion and Diag, then try the guided missions.', 'img/simulator.jpg', 900, 691, 'Learning Space simulator showing a 3D drone and the IMU Lab'),
  ('Code it your way.', 'Start with drag-and-drop block coding: read the accelerometer, set the LEDs, build a crash detector. Move up to Python (MicroPython) on the same board when you are ready.', 'img/blocks.jpg', 900, 697, 'Block coding editor with a crash detection program for WINGZ'),
]
BOX = [('WINGZ flight controller', '1'), ('Drone motors', '4'), ('Two-blade propellers', '4'), ('Main frame', '1'), ('Battery mount', '1'), ('Propeller guards', '4'), ('Canopy', '1'), ('Rechargeable battery', '1'), ('Assembly screws (M3, with spares)', '1 set'), ('Propeller removal tool', '1'), ('Screwdriver', '1')]
SPECS = [('Type', 'Quadcopter, 4 motors and props'), ('Flight controller', 'AtumX WINGZ'), ('Coding', 'Block coding, Python (MicroPython)'), ('Connectivity', 'Wi-Fi'), ('Battery', 'Li-Po 1S 3.7 V, 1200 mAh'), ('Flight / charge time', '~5 min / ~45 min'), ('Control range', '~30 m'), ('Assembled size', '17 × 17 × 4 cm'), ('Net weight', '75 g'), ('Material, colour', 'Nylon 6, orange and black'), ('Age, assembly', '14+, assembly required')]
INCL = ['Complete kit, ready to assemble', 'WINGZ flight controller, 4 motors, 4 propellers and 4 prop guards', 'Rechargeable 1S 1200 mAh battery included', 'Block coding and MicroPython', 'Simulator practice before you fly']
dl = lambda rows, cls='': f'<dl class="tbl {cls}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'
FORM = '''<!-- TODO: connect to the enquiry backend. The form only validates for now. -->
  <form id="form" novalidate>
    <fieldset>
      <legend>I am a</legend>
      <div class="seg"><button type="button" id="b-stu" aria-pressed="true">Student or parent</button><button type="button" id="b-sch" aria-pressed="false">School or lab</button></div>
    </fieldset>
    <div class="frow">
      <div class="fld"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="fld"><label for="f-phone">Phone number</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required></div>
    </div>
    <div class="fld"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" spellcheck="false"></div>
    <div class="frow org school">
      <div class="fld"><label for="f-org">School or institution</label><input id="f-org" name="org" type="text" autocomplete="organization"></div>
      <div class="fld"><label for="f-qty">Kits needed</label><input id="f-qty" name="qty" type="number" inputmode="numeric" min="1"></div>
    </div>
    <div class="fld"><label for="f-msg">Anything you want to ask?</label><textarea id="f-msg" name="message" rows="3"></textarea></div>
    <button class="btn" type="submit">Apply for free demo</button>
  </form>'''
DEMO_INTRO = '''<h2 class="h2" id="dh">Apply for a free demo.</h2>
    <p>Tell us who you are and we will set up a call. Watch KITE in action, explore the features with our team and ask your questions.</p>
    <ul class="points">
      <li><b>Live demo</b><span>See it in action.</span></li>
      <li><b>Explore features</b><span>Get guided by our team.</span></li>
      <li><b>Learn and build</b><span>Ask your questions.</span></li>
    </ul>'''
FOOTER = '''<footer><div class="wrap top">
  <div class="brand"><span class="logo">ATUM<b>X</b></span><p>Snap-together robotics kits for kids. Block coding &amp; Python. No soldering.</p></div>
  <div><h2>Pages</h2><ul><li><a href="#top">Resources</a></li><li><a href="#top">About</a></li><li><a href="#top">Privacy Policy</a></li></ul></div>
  <div><h2>Follow us</h2><ul><li><a href="#top">Instagram</a></li><li><a href="#top">YouTube</a></li><li><a href="#top">LinkedIn</a></li></ul></div>
  <div><h2>Contact</h2><ul><li><a href="mailto:info@atumx.in">info@atumx.in</a></li><li>Chennai, India</li></ul></div>
</div><div class="wrap bottom"><span>© 2026 AtumX Inc. All rights reserved.</span><span>Designed and built in Chennai.</span></div></footer>'''

# ---------- base CSS both concepts need (layout mechanics, form, nav, a11y) ----------
BASE_CSS = r'''
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:80px}
html,body{overflow-x:clip}
html.loading{overflow:hidden}
h1,h2,h3,p,ul,ol,dl,dd{margin:0}
ul,ol{padding:0;list-style:none}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%;height:auto}
button{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--orange);outline-offset:3px;border-radius:2px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.nav{position:fixed;inset:0 0 auto;z-index:20;transition:background-color .3s,box-shadow .3s}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;height:68px}
.links{display:flex;gap:28px;font-size:15px;font-weight:500}
.links a{padding:10px 0}
.navr{display:flex;align-items:center;gap:8px}
.menu{display:none}
.nav .btn{white-space:nowrap;min-height:42px;padding:0 18px;font-size:15px}
.nav .btn .short{display:none}
.theme{display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:999px;background:transparent;color:inherit;cursor:pointer;touch-action:manipulation}
.theme svg{width:20px;height:20px}
.theme .moon,[data-theme=dark] .theme .sun{display:none}
[data-theme=dark] .theme .moon{display:block}
#loader{display:none}
.js #loader{display:block;position:fixed;inset:0;z-index:50;transition:opacity .7s var(--ease)}
#loader.done{opacity:0;pointer-events:none}
.skip{position:absolute;left:var(--pad);bottom:clamp(20px,4vh,40px);min-height:44px;padding:0 4px;background:none;border:0;font-size:14px;font-weight:600;cursor:pointer;text-decoration:underline;text-underline-offset:4px;color:inherit;opacity:.75}
.stage{position:sticky;top:0;height:100vh;height:100svh;overflow:clip}
.stage canvas{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none}
.no-js .stage{position:relative;height:auto}
.no-js .stage canvas{display:none}
form{display:flex;flex-direction:column;gap:22px}
fieldset{border:0;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
legend{font-size:15px;font-weight:600;padding:0;margin-bottom:10px}
.frow{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.frow.org{grid-template-columns:2fr 1fr}
.fld{display:flex;flex-direction:column;gap:8px}
.fld label{font-size:15px;font-weight:600}
.fld input,.fld textarea{width:100%;min-height:50px;padding:12px 14px;border:1px solid var(--field-line);border-radius:var(--r);background:var(--field);font:inherit;font-size:16px;color:var(--ink);transition:border-color .15s,box-shadow .15s}
.fld textarea{resize:vertical;min-height:110px}
.fld input:focus,.fld textarea:focus{outline:none;border-color:var(--ink);box-shadow:0 0 0 3px rgba(249,106,6,.4)}
.fld input[aria-invalid=true]{border-color:#d9381e}
.school{display:none}
.is-school .school{display:grid}
form .btn{align-self:flex-start}
.seg{display:inline-flex;padding:4px;gap:4px;align-self:flex-start;flex-wrap:wrap;border-radius:calc(var(--r) + 4px)}
.seg button{min-height:44px;padding:0 18px;border:0;border-radius:var(--r);background:transparent;font-weight:600;font-size:15px;cursor:pointer;touch-action:manipulation}
@media (max-width:1080px){
  .links{display:none}
  .menu{display:block;position:relative}
  .menu summary{list-style:none;min-height:44px;display:flex;align-items:center;padding:0 6px;font-weight:600;font-size:15px;cursor:pointer}
  .menu summary::-webkit-details-marker{display:none}
  .menu ul{position:absolute;right:0;top:48px;padding:8px;min-width:200px;border-radius:12px;background:var(--panel);box-shadow:0 1px 2px rgba(0,0,0,.1),0 16px 40px -12px rgba(0,0,0,.35)}
  .menu li a{display:flex;min-height:44px;align-items:center;padding:0 12px}
}
@media (max-width:560px){
  .nav .btn .long{display:none}
  .nav .btn .short{display:inline}
  .frow,.frow.org{grid-template-columns:1fr}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important}}
'''

# ---------- classic script both concepts share: download, theme, form ----------
def classic_common(theme_key):
    return r'''
(function () {
  const doc = document.documentElement;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const K = window.KITE = { ready: false, failed: false, real: 0, p: 0 };
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  scrollTo(0, 0);
  doc.classList.add('loading');
  /* model download: real progress over http, a script tag on file:// */
  const MODEL = 'kite_glb.js', SIZE = ''' + SIZE + r''';
  const viaScript = () => new Promise((res, rej) => {
    const s = document.createElement('script'); s.src = MODEL; s.async = true;
    const fake = setInterval(() => { K.real += (.95 - K.real) * .05; }, 60);
    s.onload = () => { clearInterval(fake); K.real = 1; window.KITE_GLB ? res(window.KITE_GLB) : rej(new Error('model missing')); };
    s.onerror = () => { clearInterval(fake); rej(new Error('model failed')); };
    document.head.appendChild(s);
  });
  K.b64 = (async () => {
    try {
      if (location.protocol === 'file:') throw 0;
      const r = await fetch(MODEL); if (!r.ok || !r.body) throw 0;
      const len = +r.headers.get('content-length'), total = r.headers.get('content-encoding') || !len ? SIZE : len;
      const reader = r.body.getReader(), chunks = []; let got = 0;
      for (;;) { const { done, value } = await reader.read(); if (done) break; chunks.push(value); got += value.length; K.real = clamp(got / total); }
      K.real = 1;
      const text = await new Blob(chunks).text();
      return text.slice(text.indexOf('"') + 1, text.lastIndexOf('"'));
    } catch (e) { return viaScript(); }
  })();
  K.b64.catch(() => { K.failed = true; });

  /* loader: the concept draws its own; this keeps time and decides when it ends */
  const loader = document.getElementById('loader'), pctEl = document.getElementById('pct');
  const t0 = performance.now(), MIN = matchMedia('(prefers-reduced-motion: reduce)').matches ? 400 : 2200;
  let shown = 0, over = false;
  K.finish = () => {
    if (over) return; over = true;
    loader.setAttribute('aria-valuenow', '100'); pctEl.textContent = '100';
    loader.classList.add('done'); doc.classList.remove('loading'); doc.classList.add('ready');
    K.introAt = performance.now();
    setTimeout(() => loader.remove(), 800);
  };
  document.getElementById('skip').addEventListener('click', K.finish);
  addEventListener('keydown', e => { if (e.key === 'Escape') K.finish(); });
  setTimeout(() => K.finish(), 30000);
  (function tick(now) {
    if (over) return;
    requestAnimationFrame(tick);
    const target = Math.min(K.real * .94 + (K.ready ? .06 : 0), (now - t0) / MIN);
    shown += (target - shown) * .12;
    if (target >= 1 && shown > .995) shown = 1;
    const n = Math.floor(shown * 100);
    if (pctEl.textContent != n) { pctEl.textContent = n; loader.setAttribute('aria-valuenow', n); }
    K.shown = shown;
    if (shown >= 1 || (K.failed && now - t0 > 1500)) K.finish();
  })(t0);

  /* light / dark */
  const themeBtn = document.getElementById('theme'), meta = document.querySelector('meta[name=theme-color]');
  function syncTheme() {
    const dark = doc.dataset.theme === 'dark';
    themeBtn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    meta.content = getComputedStyle(doc).getPropertyValue('--bg').trim();
    K.dark = dark; dispatchEvent(new Event('kitetheme'));
  }
  themeBtn.addEventListener('click', () => {
    doc.dataset.theme = doc.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem(''' + repr(theme_key) + r''', doc.dataset.theme); } catch (e) {}
    syncTheme();
  });
  syncTheme();

  /* solid nav once the page moves */
  const nav = document.getElementById('nav');
  addEventListener('scroll', () => nav.classList.toggle('solid', scrollY > 40), { passive: true });

  /* demo form */
  const f = document.getElementById('form'), a = document.getElementById('b-stu'), b = document.getElementById('b-sch');
  const set = s => { f.classList.toggle('is-school', s); a.setAttribute('aria-pressed', String(!s)); b.setAttribute('aria-pressed', String(s)); };
  a.onclick = () => set(false); b.onclick = () => set(true);
  f.addEventListener('submit', e => {
    e.preventDefault();
    const bad = [...f.querySelectorAll('[required]')].find(i => !i.value.trim());
    if (bad) { bad.setAttribute('aria-invalid', 'true'); bad.focus(); return; }
    // TODO: send to the enquiry backend
  });
  f.addEventListener('input', e => e.target.removeAttribute('aria-invalid'));
})();
'''

# ---------- 3D rig both concepts share, after the core ----------
RIG = r'''
/* ---------------- rig: placing the drone on screen ---------------- */
const stageEl = canvas.parentElement;
const TAN = 2 * Math.tan(15 * Math.PI / 180), DRONE_W = 225;
let W = 1, H = 1;
function resize() {
  W = stageEl.clientWidth; H = stageEl.clientHeight;
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setSize(W, H, false);
  camera.aspect = W / H;
}
addEventListener('resize', resize); resize();
// put the drone's centre at screen point (cx, cy), px wide, seen from elevation el / azimuth az (degrees)
function aim(cx, cy, px, el, az) {
  const d = DRONE_W * H / (Math.max(px, 20) * TAN);
  camera.setViewOffset(W, H, W / 2 - cx, H / 2 - cy, W, H); camera.updateProjectionMatrix();
  const e = el * Math.PI / 180, a = az * Math.PI / 180;
  camera.position.set(d * Math.cos(e) * Math.sin(a), d * Math.sin(e), d * Math.cos(e) * Math.cos(a));
  camera.lookAt(0, 0, 0); camera.updateMatrixWorld();
}
let spin = 0;
function spinProps(rate, dt) {
  spin += dt * rate;
  if (!kite) return;
  const blur = clamp(rate / 60);
  for (const pr of kite.props) {
    pr.prop.rotation.y = pr.dir * spin;
    pr.disc.material.opacity = blur; pr.disc.visible = rate > 4;
    for (const b of pr.blades) { b.material.opacity = 1 - blur; b.material.transparent = blur > .01; b.visible = blur < .9; }
  }
}
// a set of model nodes moved together; centre measured in model space (call before the model is scaled)
function unit(names) {
  const objs = names.map(n => kite.model.getObjectByName(n)).filter(Boolean).map(o => ({ o, base: o.position.clone() }));
  const box = new THREE.Box3(); objs.forEach(x => box.expandByObject(x.o));
  return { objs, c: box.getCenter(new THREE.Vector3()) };
}
function moveUnit(u, x, y, z) { for (const it of u.objs) it.o.position.set(it.base.x + x, it.base.y + y, it.base.z + z); }
const _p = new THREE.Vector3();
function toScreen(v) { _p.copy(v).applyMatrix4(kite.model.matrixWorld).project(camera); return [(_p.x * .5 + .5) * W, (-_p.y * .5 + .5) * H]; }
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
'''

def page(title, theme_key, default_theme, fonts, bg_meta, css, body, page_classic, page_module):
    boot = ("<script>(function(){var d=document.documentElement;d.classList.replace('no-js','js');var t=null;"
            f"try{{t=localStorage.getItem('{theme_key}')}}catch(e){{}}"
            + (f"if(!t)t='{default_theme}';" if default_theme else "if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';")
            + "d.dataset.theme=t;})();</script>")
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="KITE is a 75 g STEM drone kit from AtumX. Assemble it, code the WINGZ flight controller with blocks or Python, practise in a simulator, then fly.">
<meta name="theme-color" content="{bg_meta}">
<meta name="color-scheme" content="light dark">
{boot}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
{IMPORTMAP}<style>{css}{BASE_CSS}</style>
</head>
<body>
{body}
<script>{classic_common(theme_key)}{page_classic}</script>
<script type="module">
/* Realistic KITE core: shared with index.html (CAD model, studio HDRI, materials, printed finish, prop blur). */
{CORE}{RIG}{page_module}
</script>
</body>
</html>
'''

# =====================================================================================
# MINIMAL + 3D (kite-night.html): the drone alone in a quiet studio. One typeface,
# no colour but the drone's own, and a slow camera tour where every stop is one fact.
# =====================================================================================
MIN_CSS = r'''
/*
  KITE / Minimal
  A quiet grey studio and one object in it. Host Grotesk at a small, exact scale;
  the only colour on the page is the drone's own orange. Motion is the camera:
  it walks around the drone and stops wherever there is something worth saying.
*/
:root{
  --bg:#ebebe9;--surface:#f5f5f3;--ink:#151516;--body:#46484c;--muted:#76787c;
  --line:rgba(21,21,22,.12);--panel:#f5f5f3;--field:#f5f5f3;--field-line:rgba(21,21,22,.2);
  --orange:#f96a06;--r:14px;--pad:clamp(20px,5vw,80px);--max:1180px;--ease:cubic-bezier(.25,.6,.1,1);
}
[data-theme=dark]{
  --bg:#141414;--surface:#1c1c1c;--ink:#ececea;--body:#b4b5b7;--muted:#86888b;
  --line:rgba(236,236,234,.12);--panel:#1c1c1c;--field:#1a1a1a;--field-line:rgba(236,236,234,.2);
  color-scheme:dark;
}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 'Host Grotesk',system-ui,sans-serif;-webkit-font-smoothing:antialiased;transition:background-color .5s,color .5s}
.logo{font-weight:600;font-size:17px;letter-spacing:.06em;line-height:1}
.logo b{font-weight:600;color:inherit}
.links{gap:30px;font-size:15px;color:var(--muted)}
.links a span{color:var(--muted)}
@media (hover:hover){.links a:hover{color:var(--ink)}.theme:hover{background:var(--surface)}}
.nav.solid{background:var(--bg)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 22px;border-radius:999px;background:var(--ink);color:var(--bg);font-weight:500;font-size:15px;border:0;cursor:pointer;touch-action:manipulation;transition:opacity .2s,transform .2s var(--ease)}
.btn.alt{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--field-line)}
@media (hover:hover){.btn:hover{opacity:.86}}
.btn:active{transform:scale(.97)}
.nav .btn{min-height:38px;font-size:14px;padding:0 16px}

/* loader: the name and a hairline that fills */
#loader{background:var(--bg);color:var(--ink)}
.ld{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(280px,70vw);display:grid;gap:14px;justify-items:center}
.ld-mark{font-weight:600;letter-spacing:.3em;font-size:15px;padding-left:.3em}
.ld-bar{width:100%;height:1px;background:var(--line);overflow:hidden}
.ld-bar i{display:block;height:100%;width:0;background:var(--ink)}
.ld-cap{font-size:13px;color:var(--muted);font-variant-numeric:tabular-nums}

/* the tour */
#tour{position:relative;height:900vh}
.no-js #tour{height:auto}
.stage{background:var(--bg);transition:background-color .5s}
#gl{z-index:1;opacity:0;transition:opacity 1.2s var(--ease)}
#gl.on{opacity:1}
#ov{z-index:2}
.stop{position:absolute;z-index:3;opacity:0;visibility:hidden;width:min(380px,calc(100vw - 2*var(--pad)))}
.stop.live{visibility:visible}
.stop.l{left:max(var(--pad),calc((100vw - var(--max))/2 + var(--pad)));top:50%;transform:translateY(-50%);padding:26px 28px 28px;margin-left:-28px;border-radius:var(--r);background:var(--bg);transition:background-color .5s}   /* a label on the wall: close-ups fill the frame, the caption stays readable */
.stop.r{right:max(var(--pad),calc((100vw - var(--max))/2 + var(--pad)));top:50%;transform:translateY(-50%)}
.stop.hero{left:50%;bottom:clamp(36px,8vh,84px);transform:translateX(-50%);width:min(560px,calc(100vw - 2*var(--pad)));text-align:center}
.stop h1{font-weight:500;font-size:clamp(44px,4.4vw,64px);line-height:1;letter-spacing:-.03em}
.stop .tag{font-size:19px;color:var(--body);margin-top:10px}
.stop .ctas{display:flex;justify-content:center;gap:10px;margin-top:26px}
.stop.l .ctas,.stop.r .ctas{justify-content:flex-start}
.stop h2{font-weight:500;font-size:clamp(28px,2.4vw,36px);line-height:1.12;letter-spacing:-.02em;text-wrap:balance}
.stop p{color:var(--body);margin-top:12px;text-wrap:pretty}
.stop .num{font-weight:400;font-size:clamp(88px,9vw,144px);line-height:.9;letter-spacing:-.05em;font-variant-numeric:tabular-nums}
.stop .num small{font-size:.3em;letter-spacing:0;color:var(--muted);margin-left:.15em}
.stop dl{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:4px 32px;margin-top:22px}
.stop dl div{display:flex;flex-direction:column-reverse}
.stop dt{font-size:13px;color:var(--muted)}
.stop dd{font-size:19px;font-variant-numeric:tabular-nums}
.hint{position:absolute;left:50%;bottom:18px;transform:translateX(-50%);z-index:3;font-size:13px;color:var(--muted)}
.js .stop.hero>*,.js .hint{opacity:0;transition:opacity 1.4s var(--ease) .6s}
.js.ready .stop.hero>*,.js.ready .hint{opacity:1}
.no-js .stop{position:relative;inset:auto;transform:none;opacity:1;visibility:visible;margin:80px auto 0}

/* below the tour */
.sec{padding:clamp(110px,14vw,200px) 0}
.h2{font-weight:500;font-size:clamp(32px,3.4vw,48px);line-height:1.08;letter-spacing:-.025em;text-wrap:balance;max-width:20ch}
.feat{display:flex;flex-direction:column;gap:clamp(80px,10vw,140px);margin-top:clamp(64px,8vw,110px)}
.feat figure{margin:0}
.feat .shot{border-radius:var(--r);overflow:hidden;position:relative;background:var(--surface)}
.feat .shot::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px oklch(0 0 0 / .08);pointer-events:none}
.feat .shot img{width:100%}
.feat figcaption{display:grid;grid-template-columns:1fr 1.4fr;gap:24px 64px;margin-top:28px}
.feat h3{font-weight:500;font-size:22px;line-height:1.25;letter-spacing:-.01em}
.feat p{color:var(--body);max-width:52ch}
.specs .cols{display:grid;grid-template-columns:1fr 1fr;gap:clamp(40px,7vw,120px)}
.specs h2{font-weight:500;font-size:22px;margin-bottom:22px}
.tbl div{display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding:12px 0;border-bottom:1px solid var(--line);font-size:16px}
.tbl dt{color:var(--muted)}
.tbl dd{text-align:right;font-variant-numeric:tabular-nums}
.price .wrap{display:grid;grid-template-columns:1fr 1fr;gap:clamp(40px,7vw,120px);align-items:end}
.price .amt{font-weight:400;font-size:clamp(72px,9vw,132px);line-height:.9;letter-spacing:-.05em;margin-top:18px;font-variant-numeric:tabular-nums}
.price .gst{color:var(--muted);margin-top:14px}
.price ul{display:flex;flex-direction:column;gap:10px;color:var(--body);margin-bottom:28px}
.demo .wrap{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(40px,7vw,120px)}
.demo .intro p{color:var(--body);max-width:40ch;margin-top:18px}
.points{margin-top:28px;display:flex;flex-direction:column;gap:8px}
.points li{display:grid;grid-template-columns:9em 1fr;gap:12px;font-size:16px}
.points span{color:var(--muted)}
.seg{background:var(--surface)}
.seg button{color:var(--muted)}
.seg button[aria-pressed=true]{background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px var(--field-line)}
footer .top{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px;padding-top:80px;padding-bottom:48px;border-top:1px solid var(--line)}
footer .brand p{color:var(--muted);max-width:30ch;margin-top:14px}
footer h2{font-size:14px;font-weight:500;color:var(--muted);margin-bottom:10px}
footer li a,footer li{display:inline-block;padding:4px 0;font-size:15px}
footer .bottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-bottom:32px;font-size:14px;color:var(--muted)}
@media (max-width:900px){
  .stop.l,.stop.r{left:var(--pad);right:var(--pad);width:auto;top:auto;bottom:clamp(28px,6vh,56px);transform:none}
  .stop .num{font-size:72px}
  .stop dl{grid-template-columns:repeat(3,auto);gap:4px 20px}
  .feat figcaption,.specs .cols,.price .wrap,.demo .wrap{grid-template-columns:1fr}
  footer .top{grid-template-columns:1fr 1fr}
  footer .brand{grid-column:1/-1}
  .hint{display:none}
}
@media (max-width:560px){.points li{grid-template-columns:1fr;gap:0}.stop .ctas .alt{display:none}}
'''
MIN_STOPS = [  # (side, window start, window end, inner html)
  ('hero', -1, .07, '''<h1 id="top">KITE</h1><p class="tag">Build it. Fly it.</p><p>Assemble the frame, code the WINGZ flight controller with blocks or Python, practise in a simulator, then fly. A STEM drone kit for ages 14 and up.</p><div class="ctas"><a class="btn" href="#enquiry">Apply for free demo</a><a class="btn alt" href="#price">See price</a></div>'''),
  ('l', .13, .25, '''<p class="num">75<small>g</small></p><p>Net weight. A quadcopter with four motors and four propellers.</p><dl><div><dt>Flight time</dt><dd>~5 min</dd></div><div><dt>Wi-Fi range</dt><dd>~30 m</dd></div><div><dt>Ages</dt><dd>14+</dd></div></dl>'''),
  ('l', .30, .42, '''<h2>Four 8520 coreless motors.</h2><p>Each turns a 65 mm two-blade propeller, inside its own guard.</p>'''),
  ('l', .47, .59, '''<h2>One brain, many robots.</h2><p>The WINGZ flight controller sits under the canopy. Connect sensors, attach servos, and the same board runs a desk robot, a robot arm or a walker too.</p>'''),
  ('l', .63, .75, '''<h2>Every part built to be fixed.</h2><p>A crash is a repair, not the end.</p>'''),
  ('l', .79, .89, '''<h2>17 × 17 × 4 cm.</h2><p>Nylon 6, orange and black. Assembly required.</p>'''),
  ('l', .93, 2, '''<h2>Code it. Practise it. Fly it.</h2><p>Block coding first, MicroPython when you are ready. Rehearse every move in the Learning Space simulator before the first real flight.</p><div class="ctas"><a class="btn" href="#enquiry">Apply for free demo</a><a class="btn alt" href="#price">See price</a></div>'''),
]
min_stops_html = '\n'.join(f'      <div class="stop {side}" data-a="{a}" data-b="{b}">{inner}</div>' for side, a, b, inner in MIN_STOPS)
min_feat_html = '\n'.join(f'''    <figure>
      <div class="shot"><img src="{src_}" width="{w}" height="{hh}" loading="lazy" alt="{alt}"></div>
      <figcaption><h3>{h}</h3><p>{p}</p></figcaption>
    </figure>''' for h, p, src_, w, hh, alt in FEATURES)
MIN_BODY = f'''{NAV}

<div id="loader" role="progressbar" aria-label="Loading KITE" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
  <div class="ld"><span class="ld-mark">KITE</span><span class="ld-bar" aria-hidden="true"><i id="bar"></i></span><span class="ld-cap" aria-hidden="true"><span id="pct">0</span>%</span></div>
  <button class="skip" id="skip" type="button">Skip intro</button>
</div>

<main>
<section id="tour" aria-label="A closer look at KITE">
  <div class="stage" id="stage">
    <canvas id="gl" role="img" aria-label="The KITE drone in a quiet studio. As you scroll the camera moves around it: from above, close to a motor, under the lifted canopy to the flight controller, through an exploded view, along its side with its dimensions, and up as it lifts off."></canvas>
    <canvas id="ov" aria-hidden="true"></canvas>
{min_stops_html}
    <p class="hint" aria-hidden="true">Scroll to look closer</p>
  </div>
</section>

<section class="sec" id="features" aria-labelledby="fh"><div class="wrap">
  <h2 class="h2" id="fh">One kit. Three ways to learn.</h2>
  <div class="feat">
{min_feat_html}
  </div>
</div></section>

<section class="sec specs" aria-label="What's in the box and specifications"><div class="wrap cols">
  <div><h2>What’s in the box</h2>{dl(BOX)}</div>
  <div><h2>Specifications</h2>{dl(SPECS)}</div>
</div></section>

<section class="sec price" id="price" aria-labelledby="prh"><div class="wrap">
  <div><h2 class="h2" id="prh">Pick your crew.</h2><p class="amt">₹7,999</p><p class="gst">KITE drone kit, complete. Inclusive of GST.</p></div>
  <div><ul aria-label="Everything to build and fly">{''.join(f'<li>{x}</li>' for x in INCL)}</ul><a class="btn" href="#enquiry">Buy KITE</a></div>
</div></section>

<section class="sec demo" id="enquiry" aria-labelledby="dh"><div class="wrap">
  <div class="intro">{DEMO_INTRO}</div>
  {FORM}
</div></section>
</main>

{FOOTER}'''
MIN_CLASSIC = r'''
(function () {
  const K = window.KITE, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), smooth = x => x * x * (3 - 2 * x);
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bar = document.getElementById('bar');
  (function fill() { if (!document.getElementById('loader')) return; bar.style.width = ((K.shown || 0) * 100).toFixed(1) + '%'; requestAnimationFrame(fill); })();
  const tour = document.getElementById('tour'), hint = document.querySelector('.hint');
  const stops = [...document.querySelectorAll('.stop')].map(el => ({ el, a: +el.dataset.a, b: +el.dataset.b }));
  const win = (p, a, b, f = .025) => smooth(clamp((p - a) / f)) * smooth(clamp((b - p) / f));
  let ps = 0;
  (function loop() {
    requestAnimationFrame(loop);
    const r = tour.getBoundingClientRect();
    ps += (clamp(-r.top / Math.max(1, r.height - innerHeight)) - ps) * (RM ? 1 : .12); K.p = ps;
    for (const s of stops) { const o = win(ps, s.a, s.b); s.el.style.opacity = o.toFixed(3); s.el.classList.toggle('live', o > .02); }
    hint.style.opacity = document.documentElement.classList.contains('ready') ? (1 - clamp(ps / .02)).toFixed(3) : '';
  })();
})();
'''
MIN_MODULE = r'''
/* ---------------- Minimal: a camera tour ---------------- */
catcher.visible = false;
const ov = document.getElementById('ov'), octx = ov.getContext('2d');
let odpr = 1;
function sizeOv() { odpr = Math.min(devicePixelRatio, 2); ov.width = W * odpr; ov.height = H * odpr; }
addEventListener('resize', sizeOv); sizeOv();

// a camera that orbits any point of the drone and puts it at screen point (cx, cy)
function orbit(target, d, el, az, cx, cy) {
  camera.setViewOffset(W, H, W / 2 - cx, H / 2 - cy, W, H); camera.updateProjectionMatrix();
  const e = el * Math.PI / 180, a = az * Math.PI / 180;
  camera.position.set(target.x + d * Math.cos(e) * Math.sin(a), target.y + d * Math.sin(e), target.z + d * Math.cos(e) * Math.cos(a));
  camera.lookAt(target); camera.updateMatrixWorld();
}
const EX = [];
let TGT = {}, LID = null;
function setup() {
  kite.model.updateMatrixWorld(true);
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const add = (names, fn) => { const u = unit(names); const out = V(u.c.x, 0, u.c.z); out.lengthSq() > 1 ? out.normalize() : out.set(0, 0, 0); EX.push({ u, off: fn(out) }); return u; };
  LID = add(['KITE_canopy'], () => V(0, 80, 0));
  const board = add(['KITE_pcb_edge', 'KITE_pcb_board', 'KITE_pcb_conn', 'KITE_pcb_tin', 'KITE_pcb_dark', 'KITE_pcb_metal', 'KITE_pcb_cap'], () => V(0, 38, 0));
  add(['KITE_mount'], () => V(0, -34, 0));
  add(['KITE_battery', 'KITE_battery_label'], () => V(0, -66, 0));
  let motor = null;
  for (let i = 0; i < 4; i++) {
    add(['KITE_guard' + i], o => o.clone().multiplyScalar(52).add(V(0, -14, 0)));
    const m = add(['KITE_motor_' + i, 'KITE_motorcap_' + i], o => o.clone().multiplyScalar(24).add(V(0, 24, 0)));
    if (!motor || m.c.x + m.c.z > motor.c.x + motor.c.z) motor = m;   // the back-right motor faces the macro camera
    add(['KITE_prop_' + i], o => o.clone().multiplyScalar(24).add(V(0, 72, 0)));
  }
  const top = new THREE.Box3(); motor.objs.forEach(x => top.expandByObject(x.o));
  TGT = { c: V(0, 0, 0), m: V(motor.c.x, top.max.y + 2, motor.c.z).multiplyScalar(1.25), b: board.c.clone().multiplyScalar(1.25) };
}
// the tour: what the camera looks at, how big the drone reads (px = drone width / screen width), from where
const KEYS = [
  { p: 0,   t: 'c', px: .5,  el: 20, az: -32, cx: .5,  cy: .38, e: 0, lid: 0, spin: 1, lift: 0 },
  { p: .07, t: 'c', px: .5,  el: 20, az: -32, cx: .5,  cy: .38, e: 0, lid: 0, spin: 1, lift: 0 },
  { p: .15, t: 'c', px: .34, el: 88, az: 0,   cx: .66, cy: .5,  e: 0, lid: 0, spin: 1, lift: 0 },
  { p: .24, t: 'c', px: .34, el: 88, az: 12,  cx: .66, cy: .5,  e: 0, lid: 0, spin: 1, lift: 0 },
  { p: .32, t: 'm', px: 1.45, el: 14, az: 40,  cx: .68, cy: .52,  e: 0, lid: 0, spin: 0, lift: 0 },
  { p: .41, t: 'm', px: 1.5, el: 18, az: 64,  cx: .68, cy: .52,  e: 0, lid: 0, spin: 0, lift: 0 },
  { p: .49, t: 'b', px: .78, el: 56, az: -20, cx: .68, cy: .56, e: 0, lid: 1, spin: 0, lift: 0 },
  { p: .58, t: 'b', px: .82, el: 60, az: -4,  cx: .68, cy: .56, e: 0, lid: 1, spin: 0, lift: 0 },
  { p: .66, t: 'c', px: .44, el: 20, az: 26,  cx: .68, cy: .5,  e: 1, lid: 0, spin: 0, lift: 0 },
  { p: .74, t: 'c', px: .44, el: 22, az: 40,  cx: .68, cy: .5,  e: 1, lid: 0, spin: 0, lift: 0 },
  { p: .81, t: 'c', px: .46, el: 1,  az: 90,  cx: .64, cy: .52, e: 0, lid: 0, spin: 0, lift: 0 },
  { p: .88, t: 'c', px: .46, el: 1,  az: 90,  cx: .64, cy: .52, e: 0, lid: 0, spin: 0, lift: 0 },
  { p: .95, t: 'c', px: .40, el: 24, az: 150, cx: .65, cy: .42, e: 0, lid: 0, spin: 1, lift: 1 },
  { p: 1,   t: 'c', px: .40, el: 28, az: 200, cx: .65, cy: .40, e: 0, lid: 0, spin: 1, lift: 1 },
];
const _t = new THREE.Vector3();
function keyAt(p) {
  let i = 0; while (i < KEYS.length - 2 && p > KEYS[i + 1].p) i++;
  const a = KEYS[i], b = KEYS[i + 1], u = ease(clamp((p - a.p) / (b.p - a.p)));
  const o = {}; for (const k of ['el', 'az', 'cx', 'cy', 'e', 'lid', 'spin', 'lift']) o[k] = lerp(a[k], b[k], u);
  o.px = Math.exp(lerp(Math.log(a.px), Math.log(b.px), u));   // zoom evenly
  o.t = _t.copy(TGT[a.t]).lerp(TGT[b.t], u);
  return o;
}
let COL = '#151516', MUTED = '#76787c';
function readCols() { const cs = getComputedStyle(document.documentElement); COL = cs.getPropertyValue('--ink').trim(); MUTED = cs.getPropertyValue('--muted').trim(); }
readCols(); addEventListener('kitetheme', () => setTimeout(readCols, 30));
const box = new THREE.Box3(), corner = new THREE.Vector3();
function dimension(alpha) {
  // drawing-office dimension lines from the drone's real outline
  box.setFromObject(kite.model);
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (let i = 0; i < 8; i++) {
    corner.set(i & 1 ? box.max.x : box.min.x, i & 2 ? box.max.y : box.min.y, i & 4 ? box.max.z : box.min.z).project(camera);
    const sx = (corner.x * .5 + .5) * W, sy = (-corner.y * .5 + .5) * H;
    x0 = Math.min(x0, sx); x1 = Math.max(x1, sx); y0 = Math.min(y0, sy); y1 = Math.max(y1, sy);
  }
  octx.globalAlpha = alpha; octx.strokeStyle = COL; octx.fillStyle = COL; octx.lineWidth = 1;
  const g = 26, tick = 6;
  const line = (ax, ay, bx, by) => { octx.beginPath(); octx.moveTo(ax, ay); octx.lineTo(bx, by); octx.stroke(); };
  line(x0, y1 + g, x1, y1 + g); line(x0, y1 + g - tick, x0, y1 + g + tick); line(x1, y1 + g - tick, x1, y1 + g + tick);
  line(x1 + g, y0, x1 + g, y1); line(x1 + g - tick, y0, x1 + g + tick, y0); line(x1 + g - tick, y1, x1 + g + tick, y1);
  octx.font = "500 14px 'Host Grotesk', sans-serif"; octx.textAlign = 'center'; octx.textBaseline = 'top';
  octx.fillText('17 cm', (x0 + x1) / 2, y1 + g + 10);
  octx.textAlign = 'left'; octx.textBaseline = 'middle'; octx.fillText('4 cm', x1 + g + 12, (y0 + y1) / 2);
  octx.globalAlpha = 1;
}
let last = performance.now();
const t0 = last;
function frame(now) {
  requestAnimationFrame(frame);
  const dt = Math.min((now - last) / 1000, .1); last = now;
  const t = (now - t0) / 1000, p = K.p || 0, mob = W <= 900;
  const k = keyAt(p);
  const heroW = 1 - smooth(clamp(p / .1));
  const az = k.az + (reduce ? 0 : Math.sin(t * .22) * 22 * heroW);
  let cx = k.cx * W, cy = k.cy * H, px = k.px * W;
  if (mob) { cx = W * .5; cy = H * (k.cy < .45 ? .36 : .34); px = Math.min(k.px * W * 1.7, k.px * H * 1.3); }
  else px = Math.min(px, k.px * H * 1.6);
  const appear = reduce || !K.introAt ? 1 : easeOut(clamp((now - K.introAt) / 1800));
  const d = DRONE_W * H / (Math.max(px, 20) * TAN) * (1 + (1 - appear) * .35);
  pivot.position.y = k.lift * 30 + (reduce ? 0 : Math.sin(t * 1.8) * 2.5 * k.lift);
  _t.copy(k.t); _t.y += pivot.position.y;
  orbit(_t, d, k.el, az, cx, cy);
  for (const x of EX) moveUnit(x.u, x.off.x * k.e, x.off.y * k.e + (x.u === LID ? 56 * k.lid : 0), x.off.z * k.e);
  spinProps(reduce ? 0 : 60 * k.spin * appear, dt);
  shadow.visible = true;
  shadow.material.opacity = .16 * (1 - k.e) * clamp(1 - Math.abs(k.el - 20) / 60) * (1 - k.lift * .6);
  octx.setTransform(odpr, 0, 0, odpr, 0, 0); octx.clearRect(0, 0, W, H);
  const dimA = smooth(clamp((p - .8) / .02)) * smooth(clamp((.885 - p) / .02));
  if (dimA > .01) dimension(dimA);
  renderer.render(scene, camera);
}
loadModel().then(k => {
  kite = k;
  k.wires.group.visible = false;
  setup();
  k.model.scale.setScalar(1.25);
  pivot.add(k.model);
  applyTheme();
  renderer.compile(scene, camera);
  canvas.classList.add('on');
  K.ready = true;
  requestAnimationFrame(frame);
}).catch(e => { console.error(e); K.failed = true; });
'''
open(os.path.join(SITE, 'kite-night.html'), 'w', encoding='utf-8').write(page(
    'KITE · AtumX', 'kite-theme-minimal', None,
    'https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600&display=swap',
    '#ebebe9', MIN_CSS, MIN_BODY, MIN_CLASSIC, MIN_MODULE))

# =====================================================================================
# MAXIMAL + 3D (kite-spec.html): every scene floods the screen with a colour from the
# robot lineup's track stripes; a swarm of KITEs and 3D stripe ribbons fly through it.
# =====================================================================================
MAX_CSS = r'''
/*
  KITE / Maximal
  Loud on purpose, built from the kit's own world: the drone's orange and black,
  and the yellow, red and brown track stripes the WINGZ robot lineup is photographed
  on. Bowlby One for the shouting, Atkinson Hyperlegible (made for young readers)
  for the reading. Every scene floods the screen with one of those colours.
*/
:root{
  --bg:#ffffff;--paper:#ffffff;--ink:#000000;--body:#1f1f1f;--muted:#4a4a4a;
  --orange:#f96a06;--yellow:#f6c33b;--red:#e2442b;--brown:#6d3b1d;
  --panel:#ffffff;--field:#ffffff;--field-line:#000;
  --r:14px;--pad:clamp(18px,3.5vw,56px);--max:1440px;--ease:cubic-bezier(.3,1.4,.4,1);--out:cubic-bezier(.2,.7,.1,1);
  --D:'Bowlby One',Impact,sans-serif;
}
[data-theme=dark]{--bg:#000;--paper:#0d0d0d;--ink:#fff;--body:#e6e6e6;--muted:#b9b9b9;--panel:#0d0d0d;--field:#0d0d0d;--field-line:#fff;color-scheme:dark}
body{margin:0;background:var(--paper);color:var(--ink);font:400 18px/1.55 'Atkinson Hyperlegible',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.D{font-family:var(--D);font-weight:400;line-height:.86;letter-spacing:-.01em}
.logo{font-family:var(--D);font-size:24px;line-height:1}
.logo b{color:var(--orange);font-weight:400}
.links{font-weight:700}
.links a span{background:var(--yellow);color:#000;padding:1px 7px;border-radius:999px;font-size:13px}
.nav{color:#000}
.nav:not(.solid) .logo b{color:#fff}
.nav.solid{background:var(--paper);color:var(--ink);box-shadow:0 3px 0 var(--ink)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 26px;border-radius:999px;background:#000;color:#fff;font:700 18px/1 'Atkinson Hyperlegible',sans-serif;border:3px solid #000;cursor:pointer;touch-action:manipulation;box-shadow:4px 4px 0 #000;transition:transform .15s var(--out),box-shadow .15s var(--out)}
.btn.alt{background:#fff;color:#000}
.btn.hot{background:var(--orange);color:#000}
@media (hover:hover){.btn:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 #000}.theme:hover{background:rgba(0,0,0,.08)}}
.btn:active{transform:translate(3px,3px);box-shadow:1px 1px 0 #000}
.nav .btn{min-height:42px;font-size:15px;box-shadow:3px 3px 0 #000;border-width:2.5px}

/* loader: the count, flooding through the colours */
#loader{background:var(--orange);color:#000;transition:opacity .5s,background-color .25s}
.count{position:absolute;inset:0;display:grid;place-items:center;text-align:center}
.count b{display:block;font-family:var(--D);font-weight:400;font-size:clamp(140px,30vw,420px);line-height:.8;font-variant-numeric:tabular-nums}
.count span{display:block;font-weight:700;font-size:18px;margin-top:18px}

/* the show */
#show{position:relative;height:820vh}
.no-js #show{height:auto}
.stage{background:var(--orange);transition:color .3s}
.back,.front{position:absolute;inset:0;pointer-events:none}
.back{z-index:0}
#gl{z-index:1;opacity:0;transition:opacity .6s}
#gl.on{opacity:1}
.front{z-index:2}
.front a,.front button{pointer-events:auto}
.scene{position:absolute;inset:0;opacity:0;visibility:hidden}
.scene.live{visibility:visible}
.giant{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-align:center;font-family:var(--D);line-height:.82;letter-spacing:-.015em;white-space:nowrap}
.kite-word{top:50%;transform:translateY(-54%);font-size:min(31vw,62vh);color:#000}
.kite-word .shadow{position:absolute;inset:0;color:transparent;-webkit-text-stroke:3px #fff;transform:translate(.035em,.035em);z-index:-1}
.say{top:14vh;font-size:min(9.4vw,15vh)}
.sticker{position:absolute;display:grid;place-items:center;text-align:center;font-family:var(--D);line-height:.9;border:3px solid #000;box-shadow:5px 5px 0 #000}
.st-a{left:7%;top:20%;width:150px;height:150px;border-radius:50%;background:var(--yellow);font-size:44px;transform:rotate(-12deg)}
.st-a small{display:block;font-family:'Atkinson Hyperlegible',sans-serif;font-weight:700;font-size:15px;line-height:1.2}
.st-b{right:8%;top:17%;padding:12px 20px;border-radius:999px;background:#000;color:#fff;font-size:30px;transform:rotate(7deg)}
.st-c{right:11%;top:62%;padding:12px 18px;border-radius:12px;background:#fff;font-size:26px;transform:rotate(-5deg)}
.st-c small,.st-d small{display:block;font-family:'Atkinson Hyperlegible',sans-serif;font-weight:700;font-size:14px}
.st-d{left:10%;top:64%;padding:12px 18px;border-radius:12px;background:var(--red);color:#fff;font-size:26px;transform:rotate(6deg)}
.intro-card{position:absolute;left:50%;bottom:clamp(18px,4vh,40px);transform:translateX(-50%);width:min(720px,calc(100vw - 2*var(--pad)));display:grid;grid-template-columns:auto 1fr;gap:14px 26px;align-items:start;padding:20px 22px 20px 26px;background:#fff;color:#000;border:3px solid #000;border-radius:var(--r);box-shadow:6px 6px 0 #000}
.intro-card strong{font-family:var(--D);font-weight:400;font-size:32px;line-height:.95}
.intro-card p{font-size:16px;line-height:1.4}
.intro-card .ctas{grid-column:2;display:flex;flex-wrap:wrap;gap:10px}
.copy{position:absolute;width:min(440px,calc(100vw - 2*var(--pad)));padding:22px 24px;border:3px solid #000;border-radius:var(--r);box-shadow:6px 6px 0 #000;background:#fff;color:#000;font-size:18px}
.copy .ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.c-b{left:var(--pad);bottom:8vh;transform:rotate(-1.5deg)}
.c-c{right:var(--pad);bottom:9vh;transform:rotate(1.2deg)}
.c-d{left:var(--pad);bottom:8vh;transform:rotate(-1deg)}
.tag-l{position:absolute;left:0;top:0;padding:7px 14px;border:2.5px solid #000;border-radius:999px;background:#fff;color:#000;font-weight:700;font-size:15px;white-space:nowrap;box-shadow:3px 3px 0 #000;opacity:0;will-change:transform}
.js .s-a .sticker{transform:scale(0) rotate(-40deg);transition:transform .7s var(--ease)}
.js.ready .s-a .st-a{transform:rotate(-12deg);transition-delay:.5s}
.js.ready .s-a .st-b{transform:rotate(7deg);transition-delay:.62s}
.js.ready .s-a .st-c{transform:rotate(-5deg);transition-delay:.74s}
.js.ready .s-a .st-d{transform:rotate(6deg);transition-delay:.86s}
.no-js .scene{position:relative;opacity:1;visibility:visible;min-height:100vh}

/* sections */
.sec{position:relative;padding:clamp(80px,10vw,150px) 0}
.h2{font-family:var(--D);font-weight:400;font-size:clamp(56px,8.6vw,150px);line-height:.86;letter-spacing:-.015em;text-wrap:balance}
.features{background:var(--paper)}
.collage{position:relative;display:grid;grid-template-columns:repeat(12,1fr);gap:clamp(36px,4vw,56px) clamp(16px,2vw,28px);margin-top:clamp(48px,6vw,80px)}
.cl{position:relative}
.cl .shot{border:4px solid #000;border-radius:16px;overflow:hidden;background:#fff}
.cl .shot img{width:100%}
.cl:nth-child(1){grid-column:1/9;transform:rotate(-1.6deg)}
.cl:nth-child(1) .shot{box-shadow:14px 14px 0 var(--yellow),14px 14px 0 3px #000}
.cl:nth-child(2){grid-column:7/13;margin-top:-8%;transform:rotate(2deg)}
.cl:nth-child(2) .shot{box-shadow:-14px 14px 0 var(--red),-14px 14px 0 3px #000}
.cl:nth-child(3){grid-column:2/8;margin-top:-4%;transform:rotate(-1deg)}
.cl:nth-child(3) .shot{box-shadow:14px 14px 0 var(--orange),14px 14px 0 3px #000}
.cl .note{position:relative;z-index:1;width:min(420px,92%);margin:-36px 0 0 22px;padding:16px 20px;border:3px solid #000;border-radius:12px;background:#fff;color:#000;box-shadow:5px 5px 0 #000}
.cl:nth-child(2) .note{margin-left:auto;margin-right:22px}
.cl h3{font-family:var(--D);font-weight:400;font-size:clamp(26px,2.4vw,36px);line-height:.95;margin-bottom:8px}
.cl p{font-size:17px;line-height:1.45}
/* specs as a wall of tiles */
.wall{background:#000;color:#fff}
.tiles{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:minmax(150px,auto);gap:14px;margin-top:clamp(40px,5vw,64px)}
.tile{border-radius:20px;padding:22px;display:flex;flex-direction:column;justify-content:space-between;color:#000;border:3px solid #000}
.tile b{font-family:var(--D);font-weight:400;font-size:clamp(44px,5vw,80px);line-height:.85;font-variant-numeric:tabular-nums}
.tile span{font-weight:700;font-size:17px}
.t1{grid-column:span 2;background:var(--orange)}.t2{grid-column:span 2;background:var(--yellow)}.t3{grid-column:span 2;background:#fff}
.t4{grid-column:span 3;background:var(--red);color:#fff}.t5{grid-column:span 3;background:#fff}
.t6{grid-column:span 2;background:var(--yellow)}
.list{grid-column:span 4;grid-row:span 2;background:#fff;color:#000}
.list h3,.t6 h3{font-family:var(--D);font-weight:400;font-size:32px;line-height:.95;margin-bottom:14px}
.tbl div{display:flex;justify-content:space-between;gap:18px;padding:7px 0;border-bottom:2px dashed rgba(0,0,0,.25);font-size:16px}
.tbl dd{font-weight:700;text-align:right;font-variant-numeric:tabular-nums}
.speclist{grid-column:span 6;background:var(--brown);color:#fff}
.speclist h3{font-family:var(--D);font-weight:400;font-size:32px;line-height:.95;margin-bottom:14px}
.speclist .tbl{display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
.speclist .tbl div{border-bottom-color:rgba(255,255,255,.3)}
/* price: one big burst */
.price{background:var(--orange);color:#000;overflow:hidden}
.price .wrap{display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(32px,5vw,80px);align-items:center}
.burst{position:relative;aspect-ratio:1;display:grid;place-items:center;max-width:560px;width:100%}
.burst svg{position:absolute;inset:0;width:100%;height:100%}
.burst .amt{position:relative;font-family:var(--D);font-size:clamp(52px,6.2vw,100px);line-height:.85;text-align:center;font-variant-numeric:tabular-nums;transform:rotate(-6deg)}
.burst .amt small{display:block;font-family:'Atkinson Hyperlegible',sans-serif;font-size:17px;font-weight:700;margin-top:10px}
.price ul{display:flex;flex-direction:column;gap:10px;margin:24px 0 30px}
.price li{display:flex;gap:12px;align-items:baseline;font-weight:700;font-size:19px}
.price li::before{content:"";flex:none;width:14px;height:14px;border-radius:50%;background:#000;transform:translateY(1px)}
.demo{background:var(--yellow);color:#000}
.demo .wrap{display:grid;grid-template-columns:1fr 1.05fr;gap:clamp(40px,6vw,100px);align-items:start}
.demo .intro p{max-width:40ch;margin-top:22px}
.points{margin-top:28px;display:flex;flex-direction:column;gap:10px}
.points li{display:grid;grid-template-columns:9.5em 1fr;gap:12px}
.points b{font-weight:700}
form{padding:clamp(22px,3vw,36px);border:3px solid #000;border-radius:20px;background:#fff;color:#000;box-shadow:10px 10px 0 #000}
.fld input,.fld textarea{border-width:2.5px;border-color:#000;background:#fff;color:#000}
.seg{background:#f1f1f1}
.seg button{color:#333}
.seg button[aria-pressed=true]{background:#000;color:#fff}
footer{background:#000;color:#fff;overflow:hidden}
footer .top{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px;padding-top:72px;padding-bottom:40px}
footer .brand p{opacity:.8;max-width:30ch;margin-top:14px}
footer h2{font-weight:700;font-size:15px;color:var(--yellow);margin-bottom:10px}
footer li a,footer li{display:inline-block;padding:4px 0}
footer .bottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-bottom:20px;font-size:15px;opacity:.75}
.big-word{font-family:var(--D);font-size:33vw;line-height:.75;color:var(--orange);text-align:center;margin-bottom:-4vw;user-select:none}
[data-theme=dark] .features,[data-theme=dark] .cl .note{background:#0d0d0d;color:#fff}
[data-theme=dark] .cl .note{border-color:#fff;box-shadow:5px 5px 0 #fff}
@media (max-width:900px){
  .kite-word{font-size:min(30vw,40vh);transform:translateY(-80%)}
  .sticker{transform-origin:center}
  .st-a{width:104px;height:104px;font-size:30px;left:4%;top:13%}
  .st-b{font-size:20px;right:4%;top:12%}
  .st-c,.st-d{display:none}
  .intro-card{grid-template-columns:1fr;padding:16px}
  .intro-card .ctas{grid-column:1}
  .intro-card .ctas .alt{display:none}
  .say{top:11vh;font-size:min(13vw,8vh)}
  .copy{left:var(--pad);right:var(--pad);width:auto;bottom:4vh;font-size:16px;padding:16px}
  .collage{display:flex;flex-direction:column}
  .cl:nth-child(n){margin-top:0}
  .tiles{grid-template-columns:repeat(2,1fr)}
  .tile,.t1,.t2,.t3,.t4,.t5,.t6{grid-column:span 1}
  .list,.speclist{grid-column:1/-1;grid-row:auto}
  .speclist .tbl{grid-template-columns:1fr}
  .price .wrap,.demo .wrap{grid-template-columns:1fr}
  footer .top{grid-template-columns:1fr 1fr}
  footer .brand{grid-column:1/-1}
}
@media (max-width:560px){.points li{grid-template-columns:1fr;gap:0}}
@media (prefers-reduced-motion:reduce){.js .s-a .sticker{transform:none}}
'''
max_collage = '\n'.join(f'''    <figure class="cl">
      <div class="shot"><img src="{src_}" width="{w}" height="{hh}" loading="lazy" alt="{alt}"></div>
      <figcaption class="note"><h3>{h}</h3><p>{p}</p></figcaption>
    </figure>''' for h, p, src_, w, hh, alt in FEATURES)
BURST = '<svg viewBox="0 0 200 200" aria-hidden="true"><path fill="#fff" stroke="#000" stroke-width="2.5" stroke-linejoin="round" d="' + ' '.join(
    ('M' if i == 0 else 'L') + '%.1f %.1f' % (100 + (96 if i % 2 == 0 else 78) * __import__('math').cos(i * __import__('math').pi / 16), 100 + (96 if i % 2 == 0 else 78) * __import__('math').sin(i * __import__('math').pi / 16)) for i in range(32)) + ' Z"/></svg>'
MAX_BODY = f'''{NAV}

<div id="loader" role="progressbar" aria-label="Loading KITE" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
  <div class="count" aria-hidden="true"><div><b id="pct">0</b><span>Loading the KITE 3D model</span></div></div>
  <button class="skip" id="skip" type="button">Skip intro</button>
</div>

<main>
<section id="show" aria-label="KITE">
  <div class="stage" id="stage">
    <div class="back" aria-hidden="true">
      <div class="scene s-a" data-a="-1" data-b=".17"><div class="giant kite-word">KITE<span class="giant shadow" style="position:absolute">KITE</span></div></div>
      <div class="scene s-b" data-a=".21" data-b=".43"><div class="giant say"><span>Every part</span><span>built to</span><span>be fixed.</span></div></div>
      <div class="scene s-c" data-a=".47" data-b=".66"><div class="giant say"><span>One brain,</span><span>many</span><span>robots.</span></div></div>
      <div class="scene s-d" data-a=".7" data-b="2"><div class="giant say"><span>Code it.</span><span>Practise it.</span><span>Fly it.</span></div></div>
    </div>
    <canvas id="gl" role="img" aria-label="The KITE drone with a swarm of smaller KITEs and coloured ribbons flying around it. As you scroll it comes apart into labelled parts, comes back together, and flies off."></canvas>
    <div class="front">
      <div class="scene s-a" data-a="-1" data-b=".17">
        <h1 class="sr" id="top">KITE</h1>
        <div class="sticker st-a">75 g<small>net weight</small></div>
        <div class="sticker st-b">Ages 14+</div>
        <div class="sticker st-c">~30 m<small>Wi-Fi range</small></div>
        <div class="sticker st-d">~5 min<small>flight time</small></div>
        <div class="intro-card"><strong>Build it.<br>Fly it.</strong><p>Assemble the frame, code the WINGZ flight controller with blocks or Python, practise in a simulator, then fly. A STEM drone kit for ages 14 and up.</p><div class="ctas"><a class="btn hot" href="#enquiry">Apply for free demo</a><a class="btn alt" href="#price">See price</a></div></div>
      </div>
      <div class="scene s-b" data-a=".21" data-b=".43">
        <div class="copy c-b"><h2 class="sr">Every part built to be fixed.</h2><p>A crash is a repair, not the end.</p></div>
        <div id="tags"></div>
      </div>
      <div class="scene s-c" data-a=".47" data-b=".66">
        <div class="copy c-c"><h2 class="sr">One brain, many robots.</h2><p>The WINGZ flight controller sits under the canopy. Connect sensors, attach servos, and the same board runs a desk robot, a robot arm or a walker too.</p></div>
      </div>
      <div class="scene s-d" data-a=".7" data-b="2">
        <div class="copy c-d"><h2 class="sr">Code it. Practise it. Fly it.</h2><p>Block coding first, MicroPython when you are ready. Rehearse every move in the Learning Space simulator before the first real flight.</p><div class="ctas"><a class="btn hot" href="#enquiry">Apply for free demo</a><a class="btn alt" href="#price">See price</a></div></div>
      </div>
    </div>
  </div>
</section>

<section class="sec features" id="features" aria-labelledby="fh"><div class="wrap">
  <h2 class="h2" id="fh">One kit. Three ways to learn.</h2>
  <div class="collage">
{max_collage}
  </div>
</div></section>

<section class="sec wall" aria-labelledby="wh"><div class="wrap">
  <h2 class="h2" id="wh" style="color:var(--yellow)">What’s inside.</h2>
  <div class="tiles">
    <div class="tile t1"><b>75 g</b><span>Net weight</span></div>
    <div class="tile t2"><b>~5 min</b><span>Flight time, ~45 min to charge</span></div>
    <div class="tile t3"><b>~30 m</b><span>Wi-Fi control range</span></div>
    <div class="tile list"><h3>What’s in the box</h3>{dl(BOX)}</div>
    <div class="tile t6"><b>1200</b><span>mAh Li-Po 1S 3.7 V battery</span></div>
    <div class="tile t4"><b>17×17×4</b><span>cm assembled, Nylon 6, orange and black</span></div>
    <div class="tile t5"><b>14+</b><span>Ages, assembly required</span></div>
    <div class="tile speclist"><h3>Specifications</h3>{dl(SPECS)}</div>
  </div>
</div></section>

<section class="sec price" id="price" aria-labelledby="prh"><div class="wrap">
  <div class="burst">{BURST}<p class="amt">₹7,999<small>Inclusive of GST</small></p></div>
  <div>
    <h2 class="h2" id="prh">Pick your crew.</h2>
    <p style="font-weight:700;margin-top:14px">KITE drone kit, complete.</p>
    <ul aria-label="Everything to build and fly">{''.join(f'<li>{x}</li>' for x in INCL)}</ul>
    <a class="btn" href="#enquiry">Buy KITE</a>
  </div>
</div></section>

<section class="sec demo" id="enquiry" aria-labelledby="dh"><div class="wrap">
  <div class="intro">{DEMO_INTRO}</div>
  {FORM}
</div></section>
</main>

{FOOTER.replace('</footer>', '<div class="big-word" aria-hidden="true">KITE</div></footer>')}'''
MAX_CLASSIC = r'''
(function () {
  const K = window.KITE, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), smooth = x => x * x * (3 - 2 * x);
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const loader = document.getElementById('loader'), LC = ['#f96a06', '#f6c33b', '#e2442b', '#ffffff'];
  (function flood() { if (!document.getElementById('loader')) return; loader.style.backgroundColor = LC[Math.min(3, Math.floor((K.shown || 0) * 4))]; requestAnimationFrame(flood); })();
  const show = document.getElementById('show'), stage = document.getElementById('stage');
  const scenes = [...document.querySelectorAll('.scene')].map(el => ({ el, a: +el.dataset.a, b: +el.dataset.b }));
  // each scene floods the screen with its own colour; text colour follows
  const BG = [[0, [249, 106, 6], '#000'], [.19, [246, 195, 59], '#000'], [.45, [0, 0, 0], '#f96a06'], [.68, [226, 68, 43], '#fff']];
  const win = (p, a, b, f = .02) => smooth(clamp((p - a) / f)) * smooth(clamp((b - p) / f));
  let ps = 0;
  (function loop() {
    requestAnimationFrame(loop);
    const r = show.getBoundingClientRect();
    ps += (clamp(-r.top / Math.max(1, r.height - innerHeight)) - ps) * (RM ? 1 : .14); K.p = ps;
    for (const s of scenes) { const o = win(ps, s.a, s.b); s.el.style.opacity = o.toFixed(3); s.el.classList.toggle('live', o > .02); }
    let i = 0; while (i < BG.length - 1 && ps > BG[i + 1][0]) i++;
    const nx = BG[Math.min(i + 1, BG.length - 1)], u = i < BG.length - 1 ? smooth(clamp((ps - nx[0] + .02) / .04)) : 0;
    const c = BG[i][1].map((v, k) => Math.round(v + (nx[1][k] - v) * u));
    stage.style.backgroundColor = `rgb(${c})`;
    stage.style.color = u > .5 ? nx[2] : BG[i][2];
    K.scene = i;
  })();
})();
'''
MAX_MODULE = r'''
/* ---------------- Maximal: main drone, a swarm, stripe ribbons ---------------- */
catcher.visible = false; shadow.visible = false;
const tagsEl = document.getElementById('tags');
const EX = [], TAGS = [];
function setupExplode() {
  kite.model.updateMatrixWorld(true);
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const add = (names, fn, label) => {
    const u = unit(names); const out = V(u.c.x, 0, u.c.z); out.lengthSq() > 1 ? out.normalize() : out.set(0, 0, 0);
    const ex = { u, off: fn(out) }; EX.push(ex);
    if (label) { const el = document.createElement('span'); el.className = 'tag-l'; el.textContent = label; el.style.rotate = ((TAGS.length % 2 ? 1 : -1) * (2 + TAGS.length % 3)) + 'deg'; tagsEl.appendChild(el); TAGS.push({ ex, el }); }
  };
  add(['KITE_canopy'], () => V(0, 90, 0), 'Canopy');
  add(['KITE_pcb_edge', 'KITE_pcb_board', 'KITE_pcb_conn', 'KITE_pcb_tin', 'KITE_pcb_dark', 'KITE_pcb_metal', 'KITE_pcb_cap'], () => V(0, 44, 0), 'WINGZ flight controller');
  add(['KITE_frame'], () => V(0, 0, 0), 'Frame');
  add(['KITE_mount'], () => V(0, -40, 0), 'Battery mount');
  add(['KITE_battery', 'KITE_battery_label'], () => V(0, -76, 0), 'Battery');
  for (let i = 0; i < 4; i++) {
    add(['KITE_guard' + i], o => o.clone().multiplyScalar(62).add(V(0, -16, 0)), i === 0 ? 'Prop guards ×4' : null);
    add(['KITE_motor_' + i, 'KITE_motorcap_' + i], o => o.clone().multiplyScalar(30).add(V(0, 28, 0)), i === 1 ? 'Motors ×4' : null);
    add(['KITE_prop_' + i], o => o.clone().multiplyScalar(30).add(V(0, 84, 0)), i === 2 ? 'Propellers ×4' : null);
  }
}

// the swarm: five smaller KITEs sharing the main drone's geometry and materials
const SWARM = [];
function makeSwarm() {
  for (let i = 0; i < 5; i++) {
    const g = new THREE.Group(), m = kite.model.clone(true);
    m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; } });
    m.scale.setScalar(1.25 * .42); g.add(m); scene.add(g);
    const holders = []; for (let j = 0; j < 4; j++) { const h = m.getObjectByName('KITE_prop_' + j); if (h) holders.push(h); }
    SWARM.push({ g, holders, ph: i / 5 * Math.PI * 2, last: new THREE.Vector3() });
  }
}
// ribbons in the lineup's track-stripe colours, sweeping through the scene
const RIB = new THREE.Group(); scene.add(RIB);
function ribbon(color, offset) {
  const pts = []; for (let i = 0; i <= 14; i++) { const u = i / 14; pts.push(new THREE.Vector3(-1300 + 2600 * u, Math.sin(u * Math.PI * 2.2) * 90 - 300 + offset, -520 + Math.cos(u * Math.PI * 1.6) * 140)); }   // well behind the main drone
  const curve = new THREE.CatmullRomCurve3(pts), N = 240, w = 22, pos = [], idx = [];
  const up = new THREE.Vector3(0, 1, 0), side = new THREE.Vector3(), tan = new THREE.Vector3();
  for (let i = 0; i <= N; i++) {
    const u = i / N, p = curve.getPointAt(u); curve.getTangentAt(u, tan);
    side.crossVectors(tan, up).normalize().applyAxisAngle(tan, Math.sin(u * 9) * .9);   // the ribbon twists as it travels
    const n = new THREE.Vector3().crossVectors(side, tan);
    pos.push(p.x + n.x * w, p.y + n.y * w, p.z + n.z * w, p.x - n.x * w, p.y - n.y * w, p.z - n.z * w);
    if (i < N) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  const mesh = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ color, roughness: .45, clearcoat: .6, clearcoatRoughness: .25, side: THREE.DoubleSide }));
  RIB.add(mesh); return mesh;
}
ribbon(0xf6c33b, 58); ribbon(0xe2442b, 0); ribbon(0x6d3b1d, -58);

// scenes: framing of the main drone (screen position, size as a fraction of width, view), explode, swarm and ribbon presence
const KEYS = [
  { p: 0,   cx: .5,  cy: .5,  px: .40, el: 16, az: -26, e: 0, sw: 1, rb: 1 },
  { p: .15, cx: .5,  cy: .5,  px: .40, el: 18, az: -14, e: 0, sw: 1, rb: 1 },
  { p: .25, cx: .6,  cy: .56, px: .56, el: 22, az: 30,  e: 1, sw: 0, rb: 0 },
  { p: .41, cx: .6,  cy: .56, px: .56, el: 24, az: 52,  e: 1, sw: 0, rb: 0 },
  { p: .50, cx: .38, cy: .58, px: .40, el: 30, az: -40, e: 0, sw: 1, rb: 1 },
  { p: .64, cx: .38, cy: .58, px: .40, el: 26, az: -8,  e: 0, sw: 1, rb: 1 },
  { p: .74, cx: .66, cy: .6,  px: .34, el: 14, az: 70,  e: 0, sw: 1, rb: .7 },
  { p: 1,   cx: .62, cy: .52, px: .40, el: 26, az: 200, e: 0, sw: 1, rb: .7 },
];
function keyAt(p) {
  let i = 0; while (i < KEYS.length - 2 && p > KEYS[i + 1].p) i++;
  const a = KEYS[i], b = KEYS[i + 1], u = ease(clamp((p - a.p) / (b.p - a.p)));
  const o = {}; for (const k of Object.keys(a)) o[k] = lerp(a[k], b[k], u);
  return o;
}
const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), FWD = new THREE.Vector3(0, 0, -1);
let last = performance.now();
const t0 = last;
function frame(now) {
  requestAnimationFrame(frame);
  const dt = Math.min((now - last) / 1000, .1); last = now;
  const t = (now - t0) / 1000, p = K.p || 0, mob = W <= 900;
  const k = keyAt(p);
  const appear = reduce || !K.introAt ? 1 : easeOut(clamp((now - K.introAt) / 1400));
  let cx = k.cx * W, cy = k.cy * H, px = Math.min(k.px * W, H * k.px * 1.45);
  if (mob) { cx = W * .5; cy = H * (k.e > .5 ? .5 : .46); px = Math.min(k.px * W * 1.8, H * .4); }
  // the main drone pops in big, overshooting slightly
  const pop = reduce ? 1 : 1 + Math.sin(appear * Math.PI) * .08;
  aim(cx, cy, px * appear * pop, k.el, k.az + (reduce ? 0 : Math.sin(t * .4) * 6));
  pivot.position.y = reduce ? 0 : Math.sin(t * 2) * 4;
  pivot.rotation.set(reduce ? 0 : Math.sin(t * 1.2) * .05, 0, reduce ? 0 : Math.sin(t * 1.5) * .06);
  for (const x of EX) moveUnit(x.u, x.off.x * k.e, x.off.y * k.e, x.off.z * k.e);
  spinProps(reduce ? 0 : 60 * (1 - clamp(k.e * 2.5)) * appear, dt);
  // swarm: a figure-of-eight around the main drone, banking into the turns; flies off-stage when not wanted
  const sw = smooth(k.sw), loop = reduce ? 0 : t * .45;
  for (const s of SWARM) {
    const a = loop + s.ph;
    _v.set(Math.sin(a) * 330, Math.sin(a * 2) * 70 + 30, Math.sin(a * 2) * 160 - 60);
    _v.x += (1 - sw) * (s.ph < Math.PI ? 1600 : -1600); _v.y += (1 - sw) * 300;
    s.g.position.copy(_v).multiplyScalar(appear);
    const vel = _v.clone().sub(s.last); s.last.copy(_v);
    s.g.rotation.set(-vel.z * .02, 0, -clamp(vel.x * .02, -.6, .6));
    s.g.visible = sw > .01 && appear > .05;
    for (const h of s.holders) h.rotation.y += dt * 40;
  }
  RIB.visible = k.rb > .02;
  RIB.position.set(reduce ? 0 : Math.sin(t * .25) * 60, (1 - k.rb) * -600, 0);
  RIB.rotation.y = reduce ? 0 : Math.sin(t * .15) * .12;
  // part stickers while it is apart
  const show = mob ? 0 : clamp((k.e - .6) / .4);
  if (TAGS.length && (show > .01 || TAGS[0].el.style.opacity !== '0')) {
    kite.model.updateMatrixWorld(true);
    for (const tg of TAGS) {
      const c = tg.ex.u.c.clone().add(tg.ex.off.clone().multiplyScalar(k.e));
      const [sx, sy] = toScreen(c);
      tg.el.style.opacity = show.toFixed(3);
      tg.el.style.transform = `translate(${(sx + 16).toFixed(1)}px,${(sy - 18).toFixed(1)}px)`;
    }
  }
  renderer.render(scene, camera);
}
loadModel().then(k => {
  kite = k;
  k.wires.group.visible = false;
  setupExplode();
  k.model.scale.setScalar(1.25);
  pivot.add(k.model);
  makeSwarm();
  applyTheme();
  scene.environmentIntensity = Math.max(scene.environmentIntensity, .6);
  renderer.compile(scene, camera);
  canvas.classList.add('on');
  K.ready = true;
  requestAnimationFrame(frame);
}).catch(e => { console.error(e); K.failed = true; });
'''
open(os.path.join(SITE, 'kite-spec.html'), 'w', encoding='utf-8').write(page(
    'KITE · AtumX', 'kite-theme-maximal', 'light',
    'https://fonts.googleapis.com/css2?family=Bowlby+One&family=Atkinson+Hyperlegible:wght@400;700&display=swap',
    '#f96a06', MAX_CSS, MAX_BODY, MAX_CLASSIC, MAX_MODULE))
print('built kite-night.html (minimal + 3D) and kite-spec.html (maximal + 3D)')

# =====================================================================================
# MINIMAL + GLASS (mini-glass.html): a premium product page. The drone is pinned on the
# left, lit by its own orange glow; chapters arrive on the right as frosted-glass cards
# that stack into a deck as you scroll.
# =====================================================================================
GLASS_CSS = r'''
/*
  KITE / Glass
  Minimal, with frosted glass that has something real to frost: three very soft
  colour fields drift behind the page (the drone's orange glow, a cool blue, a warm
  white). Figtree in light weights, a lot of air, and orange only on the drone and
  the main action. Glass panels: blur, a 1px highlight edge, nested radii.
*/
:root{
  --bg:#eef0f4;--ink:#0f1218;--body:#4a5161;--muted:#6f7686;
  --glass:rgba(255,255,255,.46);--glass-2:rgba(255,255,255,.62);--glass-line:rgba(255,255,255,.75);--edge:rgba(15,18,24,.08);
  --o1:rgba(249,106,6,.42);--o2:rgba(120,160,235,.45);--o3:rgba(255,214,170,.6);
  --panel:rgba(255,255,255,.85);--field:rgba(255,255,255,.7);--field-line:rgba(15,18,24,.16);
  --orange:#f96a06;--r:28px;--pad:clamp(18px,4vw,64px);--max:1280px;--ease:cubic-bezier(.22,.8,.2,1);
}
[data-theme=dark]{
  --bg:#0a0c11;--ink:#eef1f6;--body:#b3bac8;--muted:#8890a0;
  --glass:rgba(255,255,255,.06);--glass-2:rgba(255,255,255,.1);--glass-line:rgba(255,255,255,.14);--edge:rgba(255,255,255,.06);
  --o1:rgba(249,106,6,.34);--o2:rgba(70,100,200,.38);--o3:rgba(150,90,60,.3);
  --panel:rgba(22,26,34,.92);--field:rgba(255,255,255,.06);--field-line:rgba(255,255,255,.16);
  color-scheme:dark;
}
body{margin:0;background:var(--bg);color:var(--ink);font:300 17px/1.6 'Figtree',system-ui,sans-serif;-webkit-font-smoothing:antialiased;transition:background-color .6s,color .6s}
b,strong{font-weight:600}
/* the colour fields behind everything */
.aura{position:fixed;inset:-10%;z-index:-1;pointer-events:none;overflow:hidden}
.aura i{position:absolute;border-radius:50%;filter:blur(70px);transition:background-color .6s}
.aura .o1{left:6%;top:24%;width:46vw;height:46vw;background:var(--o1);animation:drift1 38s ease-in-out infinite alternate}
.aura .o2{right:2%;top:2%;width:42vw;height:42vw;background:var(--o2);animation:drift2 44s ease-in-out infinite alternate}
.aura .o3{right:16%;bottom:-6%;width:50vw;height:40vw;background:var(--o3);animation:drift1 52s ease-in-out infinite alternate-reverse}
@keyframes drift1{to{transform:translate(6vw,-4vh) scale(1.08)}}
@keyframes drift2{to{transform:translate(-8vw,6vh) scale(.94)}}
.glass{background:var(--glass);-webkit-backdrop-filter:blur(26px) saturate(1.5);backdrop-filter:blur(26px) saturate(1.5);border-radius:var(--r);box-shadow:inset 0 0 0 1px var(--glass-line),inset 0 1px 0 var(--glass-line),0 1px 2px var(--edge),0 24px 60px -28px rgba(10,20,50,.35);transition:background-color .6s,box-shadow .6s}
/* floating glass nav */
.nav{top:12px}
.nav .wrap{height:58px;max-width:calc(var(--max) - 2*var(--pad));margin:0 auto;padding:0 10px 0 24px;border-radius:999px;background:var(--glass);-webkit-backdrop-filter:blur(26px) saturate(1.5);backdrop-filter:blur(26px) saturate(1.5);box-shadow:inset 0 0 0 1px var(--glass-line),0 12px 40px -20px rgba(10,20,50,.3)}
@media (max-width:1360px){.nav .wrap{margin:0 var(--pad)}}
.logo{font-weight:600;font-size:18px;letter-spacing:.04em;line-height:1}
.logo b{color:var(--orange)}
.links{gap:26px;font-size:15px;font-weight:400;color:var(--body)}
.links a span{color:var(--muted)}
@media (hover:hover){.links a:hover{color:var(--ink)}.theme:hover{background:var(--glass-2)}}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border-radius:999px;background:var(--orange);color:#160b02;font:500 16px/1 'Figtree',sans-serif;border:0;cursor:pointer;touch-action:manipulation;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 8px 24px -10px rgba(249,106,6,.7);transition:transform .2s var(--ease),filter .2s}
.btn.alt{background:var(--glass-2);color:var(--ink);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:inset 0 0 0 1px var(--glass-line)}
@media (hover:hover){.btn:hover{filter:brightness(1.06);transform:translateY(-1px)}}
.btn:active{transform:scale(.97)}
.nav .btn{min-height:40px;font-size:14px;padding:0 18px}

/* loader: a glass pill over the colour fields */
#loader{background:transparent;color:var(--ink);-webkit-backdrop-filter:blur(30px);backdrop-filter:blur(30px)}
#loader::before{content:"";position:absolute;inset:0;background:var(--bg);opacity:.55}
.ldp{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(320px,76vw);padding:20px 24px;display:grid;gap:12px}
.ldp .row{display:flex;justify-content:space-between;align-items:baseline;font-size:15px}
.ldp .row b{font-weight:600;letter-spacing:.06em}
.ldp .row span{color:var(--muted);font-variant-numeric:tabular-nums}
.ldp .bar{height:4px;border-radius:4px;background:var(--edge);overflow:hidden}
.ldp .bar i{display:block;height:100%;width:0;border-radius:4px;background:var(--orange)}

/* the deck */
#deck{position:relative;height:700vh}
.no-js #deck{height:auto}
.stage{background:transparent}
#gl{z-index:1;opacity:0;transition:opacity 1.2s var(--ease)}
#gl.on{opacity:1}
.col{position:absolute;z-index:2;top:0;bottom:0;right:max(var(--pad),calc((100vw - var(--max))/2 + var(--pad)));width:min(470px,40vw);display:flex;align-items:center}
.hero{width:100%}
.hero h1{font-weight:200;font-size:clamp(88px,9vw,148px);line-height:.85;letter-spacing:-.05em}
.hero .tag{font-weight:400;font-size:clamp(22px,1.9vw,28px);margin-top:18px;letter-spacing:-.01em}
.hero p{color:var(--body);margin-top:12px;max-width:40ch}
.hero .ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.dock{display:grid;grid-template-columns:repeat(4,1fr);margin-top:30px;padding:16px 8px}
.dock div{display:flex;flex-direction:column-reverse;align-items:center;text-align:center;gap:2px}
.dock div+div{box-shadow:-1px 0 0 var(--edge)}
.dock dt{font-size:13px;color:var(--muted)}
.dock dd{font-size:22px;font-weight:500;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.js .hero>*{opacity:0;transform:translateY(18px);transition:opacity 1s var(--ease),transform 1s var(--ease)}
.js.ready .hero>*{opacity:1;transform:none}
.js.ready .hero>:nth-child(2){transition-delay:.08s}.js.ready .hero>:nth-child(3){transition-delay:.16s}.js.ready .hero>:nth-child(4){transition-delay:.24s}.js.ready .hero>:nth-child(5){transition-delay:.32s}
.cards{position:absolute;left:0;right:0;top:50%;height:0}
.card{position:absolute;left:0;right:0;top:0;padding:30px 32px 32px;opacity:0;visibility:hidden;transform-origin:50% 0;will-change:transform,opacity}
.card.live{visibility:visible}
.card h2{font-weight:400;font-size:clamp(30px,2.6vw,40px);line-height:1.08;letter-spacing:-.03em;text-wrap:balance}
.card p{color:var(--body);margin-top:12px;text-wrap:pretty}
.card .ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.card .parts{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.card .parts li{font-size:14px;font-weight:400;padding:6px 12px;border-radius:999px;background:var(--glass-2);box-shadow:inset 0 0 0 1px var(--glass-line)}
.card .stats{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:20px}
.card .stats div{padding:16px 18px;border-radius:calc(var(--r) - 12px);background:var(--glass-2);box-shadow:inset 0 0 0 1px var(--glass-line)}
.card .stats dd{font-size:30px;font-weight:400;letter-spacing:-.03em;line-height:1.05;font-variant-numeric:tabular-nums}
.card .stats dt{font-size:14px;color:var(--muted)}
.card .stats div{display:flex;flex-direction:column-reverse}
.no-js .col{position:relative;width:auto;padding:110px var(--pad) 40px;display:block}
.no-js .cards{position:static;height:auto}
.no-js .card{position:relative;opacity:1;visibility:visible;margin-top:20px}

/* below the deck */
.sec{position:relative;padding:clamp(90px,11vw,160px) 0}
.h2{font-weight:300;font-size:clamp(40px,4.6vw,68px);line-height:1;letter-spacing:-.04em;text-wrap:balance;max-width:16ch}
.fx{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:clamp(44px,6vw,72px)}
.fx .glass{padding:14px;display:flex;flex-direction:column}
.fx .glass:first-child{grid-column:1/-1;display:grid;grid-template-columns:1.6fr 1fr;align-items:center;gap:8px}
.fx .shot{border-radius:calc(var(--r) - 14px);overflow:hidden;position:relative}
.fx .shot::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px oklch(0 0 0 / .08);pointer-events:none}
.fx .shot img{width:100%}
.fx .txt{padding:18px 18px 10px}
.fx h3{font-weight:500;font-size:22px;letter-spacing:-.02em;line-height:1.2}
.fx p{color:var(--body);margin-top:8px;font-size:16px}
.specs .wrap{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.specs .glass{padding:30px 32px}
.specs h2{font-weight:400;font-size:24px;letter-spacing:-.02em;margin-bottom:16px}
.tbl div{display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding:11px 0;font-size:16px}
.tbl div+div{box-shadow:0 -1px 0 var(--edge)}
.tbl dt{color:var(--muted)}
.tbl dd{font-weight:400;text-align:right;font-variant-numeric:tabular-nums}
.price .glass{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,80px);align-items:center;padding:clamp(30px,4.5vw,64px)}
.price .amt{font-weight:200;font-size:clamp(76px,9vw,136px);line-height:.9;letter-spacing:-.05em;margin-top:16px;font-variant-numeric:tabular-nums}
.price .gst{color:var(--muted);margin-top:12px}
.price ul{display:flex;flex-direction:column;gap:12px;margin-bottom:28px;color:var(--body)}
.price li{display:flex;gap:12px}
.price li::before{content:"";flex:none;width:6px;height:6px;margin-top:.62em;border-radius:50%;background:var(--orange)}
.demo .wrap{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(36px,6vw,96px);align-items:start}
.demo .intro p{color:var(--body);max-width:40ch;margin-top:20px}
.points{margin-top:28px;display:flex;flex-direction:column;gap:8px}
.points li{display:grid;grid-template-columns:9em 1fr;gap:12px;font-size:16px}
.points b{font-weight:500}
.points span{color:var(--muted)}
form.glass{padding:clamp(24px,3vw,36px)}
.fld label{font-weight:500}
.fld input,.fld textarea{border-radius:14px;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
legend{font-weight:500}
.seg{background:var(--glass);box-shadow:inset 0 0 0 1px var(--glass-line);border-radius:999px}
.seg button{border-radius:999px;color:var(--body);font-weight:500}
.seg button[aria-pressed=true]{background:var(--glass-2);color:var(--ink);box-shadow:inset 0 0 0 1px var(--glass-line),0 2px 8px -2px rgba(0,0,0,.15)}
footer{padding:0 var(--pad) 16px}
footer .top,footer .bottom{max-width:var(--max);margin:0 auto}
footer .top{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px;padding:48px 40px 36px;border-radius:var(--r) var(--r) 0 0;background:var(--glass);-webkit-backdrop-filter:blur(26px);backdrop-filter:blur(26px);box-shadow:inset 0 0 0 1px var(--glass-line)}
footer .bottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:16px 40px;border-radius:0 0 var(--r) var(--r);background:var(--glass);box-shadow:inset 0 0 0 1px var(--glass-line);font-size:14px;color:var(--muted)}
footer .brand p{color:var(--body);max-width:30ch;margin-top:14px}
footer h2{font-size:14px;font-weight:500;color:var(--muted);margin-bottom:10px}
footer li a,footer li{display:inline-block;padding:4px 0;font-size:15px}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){.glass,.nav .wrap,footer .top,footer .bottom{background:var(--panel)}}
@media (max-width:900px){
  .col{left:var(--pad);right:var(--pad);width:auto;top:auto;bottom:clamp(16px,3vh,28px);align-items:flex-end}
  .hero h1{font-size:clamp(68px,20vw,96px)}
  .hero p,.dock{display:none}
  .cards{top:auto;bottom:0}
  .card{top:auto;bottom:0;padding:22px 22px 24px;transform-origin:50% 100%}
  .card h2{font-size:clamp(26px,7vw,32px)}
  .fx,.fx .glass:first-child,.specs .wrap,.price .glass,.demo .wrap{grid-template-columns:1fr}
  .fx .glass:first-child{grid-column:auto}
  footer .top{grid-template-columns:1fr 1fr;padding:32px 24px}
  footer .brand{grid-column:1/-1}
  footer .bottom{padding:14px 24px}
}
@media (max-width:560px){.points li{grid-template-columns:1fr;gap:0}.hero .ctas .alt{display:none}}
@media (prefers-reduced-motion:reduce){.aura i{animation:none}}
'''
GLASS_CARDS = [
  ('''<h2>Small, light, quick to learn.</h2><dl class="stats"><div><dt>Net weight</dt><dd>75 g</dd></div><div><dt>Flight time</dt><dd>~5 min</dd></div><div><dt>Wi-Fi range</dt><dd>~30 m</dd></div><div><dt>Ages</dt><dd>14+</dd></div></dl>'''),
  ('''<h2>One brain, many robots.</h2><p>The WINGZ flight controller sits under the canopy. Connect sensors, attach servos, and the same board runs a desk robot, a robot arm or a walker too.</p>'''),
  ('''<h2>Every part built to be fixed.</h2><p>A crash is a repair, not the end.</p><ul class="parts" aria-label="Parts"><li>Canopy and frame</li><li>WINGZ board on its standoffs</li><li>Battery and battery mount</li><li>4 motors and 4 propellers</li><li>4 prop guards</li></ul>'''),
  ('''<h2>Code it. Practise it. Fly it.</h2><p>Block coding first, MicroPython when you are ready. Rehearse every move in the Learning Space simulator before the first real flight.</p><div class="ctas"><a class="btn" href="#enquiry">Apply for free demo</a><a class="btn alt" href="#price">See price</a></div>'''),
]
glass_cards_html = '\n'.join(f'        <section class="card glass" aria-label="Chapter {i + 1}">{c}</section>' for i, c in enumerate(GLASS_CARDS))
glass_fx = '\n'.join(f'''    <figure class="glass" style="margin:0">
      <div class="shot"><img src="{src_}" width="{w}" height="{hh}" loading="lazy" alt="{alt}"></div>
      <figcaption class="txt"><h3>{h}</h3><p>{p}</p></figcaption>
    </figure>''' for h, p, src_, w, hh, alt in FEATURES)
GLASS_BODY = f'''<div class="aura" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i></div>
{NAV}

<div id="loader" role="progressbar" aria-label="Loading KITE" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
  <div class="ldp glass" aria-hidden="true"><div class="row"><b>KITE</b><span><span id="pct">0</span>%</span></div><div class="bar"><i id="bar"></i></div></div>
  <button class="skip" id="skip" type="button" style="z-index:1">Skip intro</button>
</div>

<main>
<section id="deck" aria-label="KITE">
  <div class="stage" id="stage">
    <canvas id="gl" role="img" aria-label="The KITE drone on the left, turning as you scroll: seen from above, with its canopy lifted to show the flight controller, apart into its parts, and lifting off."></canvas>
    <div class="col">
      <div class="hero" id="hero">
        <h1 id="top">KITE</h1>
        <p class="tag">Build it. Fly it.</p>
        <p>Assemble the frame, code the WINGZ flight controller with blocks or Python, practise in a simulator, then fly. A STEM drone kit for ages 14 and up.</p>
        <div class="ctas"><a class="btn" href="#enquiry">Apply for free demo</a><a class="btn alt" href="#price">See price</a></div>
      </div>
      <div class="cards" id="cards">
{glass_cards_html}
      </div>
    </div>
  </div>
</section>

<section class="sec" id="features" aria-labelledby="fh"><div class="wrap">
  <h2 class="h2" id="fh">One kit. Three ways to learn.</h2>
  <div class="fx">
{glass_fx}
  </div>
</div></section>

<section class="sec specs" aria-label="What's in the box and specifications"><div class="wrap">
  <div class="glass"><h2>What’s in the box</h2>{dl(BOX)}</div>
  <div class="glass"><h2>Specifications</h2>{dl(SPECS)}</div>
</div></section>

<section class="sec price" id="price" aria-labelledby="prh"><div class="wrap"><div class="glass">
  <div><h2 class="h2" id="prh">Pick your crew.</h2><p class="amt">₹7,999</p><p class="gst">KITE drone kit, complete. Inclusive of GST.</p></div>
  <div><ul aria-label="Everything to build and fly">{''.join(f'<li>{x}</li>' for x in INCL)}</ul><a class="btn" href="#enquiry">Buy KITE</a></div>
</div></div></section>

<section class="sec demo" id="enquiry" aria-labelledby="dh"><div class="wrap">
  <div class="intro">{DEMO_INTRO}</div>
  {FORM.replace('<form id="form" novalidate>', '<form id="form" class="glass" novalidate>')}
</div></section>
</main>

{FOOTER}'''
GLASS_CLASSIC = r'''
(function () {
  const K = window.KITE, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), smooth = x => x * x * (3 - 2 * x);
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bar = document.getElementById('bar');
  (function fill() { if (!document.getElementById('loader')) return; bar.style.width = ((K.shown || 0) * 100).toFixed(1) + '%'; requestAnimationFrame(fill); })();
  /* the deck: each chapter card rises into place; the one before tucks behind it,
     smaller and softer, so the cards build up like a stack */
  const deck = document.getElementById('deck'), hero = document.getElementById('hero');
  const cards = [...document.querySelectorAll('.card')];
  const S = window.DECK = [.12, .33, .55, .77, 1.2];   // where each card arrives
  let ps = 0;
  (function loop() {
    requestAnimationFrame(loop);
    const r = deck.getBoundingClientRect(), H = innerHeight;
    ps += (clamp(-r.top / Math.max(1, r.height - H)) - ps) * (RM ? 1 : .12); K.p = ps;
    const h = 1 - smooth(clamp((ps - S[0] + .05) / .05));
    hero.style.opacity = h.toFixed(3); hero.style.transform = `translateY(${(-(1 - h) * 40).toFixed(1)}px)`;
    hero.style.visibility = h < .01 ? 'hidden' : '';
    const mob = innerWidth <= 900;
    cards.forEach((c, i) => {
      const inn = smooth(clamp((ps - S[i] + .06) / .06));           // arriving
      const back = smooth(clamp((ps - S[i + 1] + .06) / .06));      // tucked behind the next card
      const gone = smooth(clamp((ps - S[i + 1] - .02) / .06));      // two deep: leaves
      const y = (1 - inn) * H * .45 - back * (mob ? -14 : 26);
      const s = 1 - back * .06;
      c.style.transform = `translateY(calc(${mob ? '0%' : '-50%'} + ${y.toFixed(1)}px)) scale(${s.toFixed(3)})`;
      c.style.opacity = (inn * (1 - gone)).toFixed(3);
      c.style.filter = back > .01 ? `blur(${(back * 3).toFixed(2)}px)` : '';
      c.style.zIndex = 10 + i;
      c.classList.toggle('live', inn * (1 - gone) > .01);
    });
  })();
})();
'''
GLASS_MODULE = r'''
/* ---------------- Glass: the drone pinned on the left, posing for each card ---------------- */
catcher.visible = false;
const EX = [];
let LID = null;
function setup() {
  kite.model.updateMatrixWorld(true);
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const add = (names, fn) => { const u = unit(names); const out = V(u.c.x, 0, u.c.z); out.lengthSq() > 1 ? out.normalize() : out.set(0, 0, 0); EX.push({ u, off: fn(out) }); return u; };
  LID = add(['KITE_canopy'], () => V(0, 80, 0));
  add(['KITE_pcb_edge', 'KITE_pcb_board', 'KITE_pcb_conn', 'KITE_pcb_tin', 'KITE_pcb_dark', 'KITE_pcb_metal', 'KITE_pcb_cap'], () => V(0, 38, 0));
  add(['KITE_mount'], () => V(0, -34, 0));
  add(['KITE_battery', 'KITE_battery_label'], () => V(0, -66, 0));
  for (let i = 0; i < 4; i++) {
    add(['KITE_guard' + i], o => o.clone().multiplyScalar(52).add(V(0, -14, 0)));
    add(['KITE_motor_' + i, 'KITE_motorcap_' + i], o => o.clone().multiplyScalar(24).add(V(0, 24, 0)));
    add(['KITE_prop_' + i], o => o.clone().multiplyScalar(24).add(V(0, 72, 0)));
  }
}
// one pose per card; the drone also keeps turning through the whole deck
const S = window.DECK;
const POSES = [
  { p: 0,    el: 18, az: -24, px: .44, cy: .5,  e: 0, lid: 0, lift: 0, spin: 1 },
  { p: S[0], el: 84, az: 0,   px: .38, cy: .5,  e: 0, lid: 0, lift: 0, spin: 1 },
  { p: S[1], el: 46, az: -30, px: .48, cy: .52, e: 0, lid: 1, lift: 0, spin: 0 },
  { p: S[2], el: 20, az: 24,  px: .34, cy: .5,  e: 1, lid: 0, lift: 0, spin: 0 },
  { p: S[3], el: 16, az: 140, px: .42, cy: .44, e: 0, lid: 0, lift: 1, spin: 1 },
  { p: 1,    el: 24, az: 210, px: .42, cy: .42, e: 0, lid: 0, lift: 1, spin: 1 },
];
function poseAt(p) {
  // hold each pose while its card is up, move between them as the next card rises
  let i = 0; while (i < POSES.length - 2 && p > POSES[i + 1].p - .06) i++;
  const a = POSES[i], b = POSES[i + 1], u = ease(clamp((p - (b.p - .06)) / .06));
  const o = {}; for (const k of Object.keys(a)) o[k] = lerp(a[k], b[k], u);
  return o;
}
let last = performance.now();
const t0 = last;
function frame(now) {
  requestAnimationFrame(frame);
  const dt = Math.min((now - last) / 1000, .1); last = now;
  const t = (now - t0) / 1000, p = K.p || 0, mob = W <= 900;
  const k = poseAt(p);
  const appear = reduce || !K.introAt ? 1 : easeOut(clamp((now - K.introAt) / 1600));
  // pinned on the left half; above the card on mobile
  const cx = mob ? W * .5 : Math.min(W * .3, W / 2 - 120);
  const cy = mob ? H * .3 : H * k.cy;
  const px = (mob ? Math.min(W * .86, H * .42) : Math.min(W * k.px, H * k.px * 1.55)) * (.82 + .18 * appear);
  const turn = reduce ? 0 : Math.sin(t * .3) * 6 + p * 60;   // a slow turntable that scroll keeps winding
  aim(cx, cy, px, k.el, k.az + turn);
  pivot.position.y = k.lift * 34 + (reduce ? 0 : Math.sin(t * 1.6) * 3);
  pivot.rotation.set(reduce ? 0 : Math.sin(t * 1.1) * .03, 0, reduce ? 0 : Math.sin(t * 1.4) * .035);
  for (const x of EX) moveUnit(x.u, x.off.x * k.e, x.off.y * k.e + (x.u === LID ? 58 * k.lid : 0), x.off.z * k.e);
  spinProps(reduce ? 0 : 60 * k.spin * appear, dt);
  shadow.visible = true;
  shadow.material.opacity = .14 * (1 - k.e) * clamp(1 - Math.abs(k.el - 18) / 50) * appear;
  renderer.render(scene, camera);
}
loadModel().then(k => {
  kite = k;
  k.wires.group.visible = false;
  setup();
  k.model.scale.setScalar(1.25);
  pivot.add(k.model);
  applyTheme();
  renderer.compile(scene, camera);
  canvas.classList.add('on');
  K.ready = true;
  requestAnimationFrame(frame);
}).catch(e => { console.error(e); K.failed = true; });
'''
open(os.path.join(SITE, 'mini-glass.html'), 'w', encoding='utf-8').write(page(
    'KITE · AtumX', 'kite-theme-glass', None,
    'https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;500;600&display=swap',
    '#eef0f4', GLASS_CSS, GLASS_BODY, GLASS_CLASSIC, GLASS_MODULE))
print('built mini-glass.html (minimal + glass)')
