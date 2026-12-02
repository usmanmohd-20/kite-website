# Builds two new design versions of the KITE page from website/index.html.
# The engine (loader, scroll story, 3D, feature flight, form, theme) is reused verbatim;
# head, styles and markup are new per design.
import sys, re
SRC = sys.argv[1]
OUT = sys.argv[2]
src = open(SRC + '/index.html', encoding='utf-8').read()

# shared blocks lifted from index.html
loader_block = src[src.index('<!-- Loader: a kite climbs'):src.index('<main>')]
scripts = src[src.index('<script>\n/* ======'):src.index('</body>')]
head_common = src[src.index('<link rel="preconnect" href="https://cdn.jsdelivr.net"'):src.index('<style>')]

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
THEME_BTN = '''<button class="theme" id="theme" type="button" aria-label="Switch to dark mode">
      <svg class="sun" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="10" cy="10" r="3.6"/><path d="M10 1.8v2M10 16.2v2M1.8 10h2M16.2 10h2M4.2 4.2l1.4 1.4M14.4 14.4l1.4 1.4M4.2 15.8l1.4-1.4M14.4 5.6l1.4-1.4"/></svg>
      <svg class="moon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 12.4A7 7 0 0 1 7.6 3.5a7 7 0 1 0 8.9 8.9Z"/></svg>
    </button>'''
NAV = f'''<header class="nav" id="nav"><div class="wrap">
  <a class="logo" href="#top" aria-label="AtumX home">ATUM<b>X</b></a>
  <nav class="links" aria-label="Main">
    <a href="#features">Products</a><a href="#features">Resources</a><a href="#top">Blog</a><a href="#top">Compare Us</a><a href="#top">About Us</a>
    <a class="free" href="#top">Constructa<span>Free</span></a>
  </nav>
  <div class="navr">
    {THEME_BTN}
    <details class="menu"><summary>Menu</summary><ul>
      <li><a href="#features">Products</a></li><li><a href="#features">Resources</a></li><li><a href="#top">Blog</a></li><li><a href="#top">Compare Us</a></li><li><a href="#top">About Us</a></li><li><a href="#top">Constructa (free)</a></li>
    </ul></details>
    <a class="btn" href="#enquiry"><span class="long">Apply for free demo</span><span class="short">Free demo</span></a>
  </div>
</div></header>'''
WORD = '''    <h1 class="word" id="top" aria-label="KITE">
      <span class="half" aria-hidden="true"><span>KI</span></span>
      <span class="gap" id="gap"><img id="poster" src="img/sketch-drone.png" width="1000" height="800" alt=""></span>
      <span class="half" aria-hidden="true"><span>TE</span></span>
    </h1>'''
HERO_COPY = f'''    <div class="hero-copy" id="heroCopy"><div class="wrap">
      <div class="lead">
        <strong>Build it. Fly it.</strong>
        <p>Assemble the frame, code the WINGZ flight controller with blocks or Python, practise in a simulator, then fly. A STEM drone kit for ages 14 and up.</p>
      </div>
      <dl class="facts">
        <div><dt>Weight</dt><dd>75 g</dd></div>
        <div><dt>Flight time</dt><dd>~5 min</dd></div>
        <div><dt>Wi-Fi range</dt><dd>~30 m</dd></div>
        <div><dt>Ages</dt><dd>14+</dd></div>
      </dl>
      <div class="ctas">
        <a class="btn" href="#enquiry">Apply for free demo{ARROW}</a>
        <a class="btn alt" href="#price">See price</a>
      </div>
    </div></div>'''
PANELS = f'''    <section class="panel" id="p1" aria-labelledby="p1h">
      <h2 id="p1h">One brain, many robots.</h2>
      <p>The WINGZ flight controller sits under the canopy. Connect sensors, attach servos, and the same board runs a desk robot, a robot arm or a walker too.</p>
    </section>
    <section class="panel" id="p2" aria-labelledby="p2h">
      <h2 id="p2h">Every part built to be fixed.</h2>
      <p>A crash is a repair, not the end.</p>
      <ul class="parts" aria-label="Parts">
        <li>Canopy and frame</li><li>WINGZ board on its standoffs</li><li>Battery and battery mount</li><li>4 motors and 4 propellers</li><li>4 prop guards</li>
      </ul>
    </section>
    <section class="panel" id="p3" aria-labelledby="p3h">
      <h2 id="p3h">Code it. Practise it. <span class="soft">Fly it.</span></h2>
      <p>Block coding first, MicroPython when you are ready. Rehearse every move in the Learning Space simulator before the first real flight.</p>
      <div class="ctas"><a class="btn" href="#enquiry">Apply for free demo{ARROW}</a><a class="btn alt" href="#price">See price</a></div>
    </section>'''
STORY = f'''<div id="story">
  <div id="stage">
{WORD}

{HERO_COPY}

{PANELS}
  </div>
</div>'''
ROWS = '''<div class="rows">
    <div class="row">
      <div class="txt"><h3>One brain, many robots.</h3><p>Connect sensors, attach servos, nothing stops the build. The WINGZ board that flies KITE also drives a desk robot, a robot arm and a walker.</p></div>
      <div class="shot"><img src="img/lineup.jpg" width="1100" height="374" loading="lazy" alt="WINGZ board running a desk robot, a robot arm and a walker"></div>
    </div>
    <div class="row flip">
      <div class="txt"><h3>Practise before you fly.</h3><p>Learning Space is a 3D drone simulator. Open the IMU Lab to see how the gyroscope and accelerometer steer the drone, explore PID, Fusion and Diag, then try the guided missions.</p></div>
      <div class="shot"><img src="img/simulator.jpg" width="900" height="691" loading="lazy" alt="Learning Space simulator showing a 3D drone and the IMU Lab"></div>
    </div>
    <div class="row dock">
      <div class="txt"><div><h3>Code it your way.</h3><p>Start with drag-and-drop block coding: read the accelerometer, set the LEDs, build a crash detector. Move up to Python (MicroPython) on the same board when you are ready.</p></div><div class="slot" id="slot" aria-hidden="true"></div></div>
      <div class="shot"><img src="img/blocks.jpg" width="900" height="697" loading="lazy" alt="Block coding editor with a crash detection program for WINGZ"></div>
    </div>
  </div>'''
BOX = '''<dl class="tbl box">
      <div><dt>WINGZ flight controller</dt><dd>1</dd></div>
      <div><dt>Drone motors</dt><dd>4</dd></div>
      <div><dt>Two-blade propellers</dt><dd>4</dd></div>
      <div><dt>Main frame</dt><dd>1</dd></div>
      <div><dt>Battery mount</dt><dd>1</dd></div>
      <div><dt>Propeller guards</dt><dd>4</dd></div>
      <div><dt>Canopy</dt><dd>1</dd></div>
      <div><dt>Rechargeable battery</dt><dd>1</dd></div>
      <div><dt>Assembly screws (M3, with spares)</dt><dd>1 set</dd></div>
      <div><dt>Propeller removal tool</dt><dd>1</dd></div>
      <div><dt>Screwdriver</dt><dd>1</dd></div>
    </dl>'''
SPECS = '''<dl class="tbl">
      <div><dt>Type</dt><dd>Quadcopter, 4 motors and props</dd></div>
      <div><dt>Flight controller</dt><dd>AtumX WINGZ</dd></div>
      <div><dt>Coding</dt><dd>Block coding, Python (MicroPython)</dd></div>
      <div><dt>Connectivity</dt><dd>Wi-Fi</dd></div>
      <div><dt>Battery</dt><dd>Li-Po 1S 3.7 V, 1200 mAh</dd></div>
      <div><dt>Flight / charge time</dt><dd>~5 min / ~45 min</dd></div>
      <div><dt>Control range</dt><dd>~30 m</dd></div>
      <div><dt>Assembled size</dt><dd>17 × 17 × 4 cm</dd></div>
      <div><dt>Net weight</dt><dd>75 g</dd></div>
      <div><dt>Material, colour</dt><dd>Nylon 6, orange and black</dd></div>
      <div><dt>Age, assembly</dt><dd>14+, assembly required</dd></div>
    </dl>'''
INCL = '''<li>Complete kit, ready to assemble</li>
      <li>WINGZ flight controller, 4 motors, 4 propellers and 4 prop guards</li>
      <li>Rechargeable 1S 1200 mAh battery included</li>
      <li>Block coding and MicroPython</li>
      <li>Simulator practice before you fly</li>'''
DEMO_INTRO = '''<h2 class="h2" id="dh">Apply for a free demo.</h2>
    <p>Tell us who you are and we will set up a call. Watch KITE in action, explore the features with our team and ask your questions.</p>
    <ul class="points">
      <li><b>Live demo</b><span>See it in action.</span></li>
      <li><b>Explore features</b><span>Get guided by our team.</span></li>
      <li><b>Learn and build</b><span>Ask your questions.</span></li>
    </ul>'''
FORM = f'''<!-- TODO: connect to the enquiry backend. The form only validates for now. -->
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
    <button class="btn" type="submit">Apply for free demo{ARROW}</button>
  </form>'''
FOOT_COLS = '''<div class="brand"><span class="logo">ATUM<b>X</b></span><p>Snap-together robotics kits for kids. Block coding &amp; Python. No soldering.</p></div>
  <div><h2>Pages</h2><ul><li><a href="#top">Resources</a></li><li><a href="#top">About</a></li><li><a href="#top">Privacy Policy</a></li></ul></div>
  <div><h2>Follow us</h2><ul><li><a href="#top">Instagram</a></li><li><a href="#top">YouTube</a></li><li><a href="#top">LinkedIn</a></li></ul></div>
  <div><h2>Contact</h2><ul><li><a href="mailto:info@atumx.in">info@atumx.in</a></li><li>Chennai, India</li></ul></div>'''

# CSS both designs share: mechanics the engine depends on
ENGINE_CSS = r'''
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:80px}
html,body{overflow-x:clip}
html.loading{overflow:hidden}
h1,h2,h3,p,ul,dl,dd{margin:0}
ul{padding:0;list-style:none}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%;height:auto}
button{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--orange);outline-offset:3px;border-radius:2px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.nav{position:fixed;inset:0 0 auto;z-index:20;transition:background-color .3s,box-shadow .3s}
.nav.solid{background:var(--paper)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;gap:24px;height:68px}
.navr{display:flex;align-items:center;gap:8px}
.menu{display:none}
.nav .btn{white-space:nowrap}
.nav .btn .short{display:none}
.theme{display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:var(--r);background:transparent;color:var(--ink);cursor:pointer;touch-action:manipulation}
.theme svg{width:20px;height:20px}
@media (hover:hover){.theme:hover{background:var(--paper-2)}}
.theme .moon,[data-theme=dark] .theme .sun{display:none}
[data-theme=dark] .theme .moon{display:block}
#loader{display:none}
.js #loader{display:block;position:fixed;inset:0;z-index:50}
#loader .bg{position:absolute;inset:0;background:var(--paper);transition:opacity .8s var(--ease)}
#kitecv{position:absolute;inset:0;width:100%;height:100%}
#loader .logo{position:absolute;left:var(--pad);top:24px}
.count{position:absolute;right:var(--pad);bottom:clamp(20px,4vh,40px);text-align:right;transition:opacity .4s}
.count b{display:block;font-variant-numeric:tabular-nums}
.count b i{font-style:normal;font-size:.36em;letter-spacing:0;vertical-align:top;margin-left:.08em}
.count>span{display:block;margin-top:14px;font-size:14px;color:var(--muted)}
.skip{position:absolute;left:var(--pad);bottom:clamp(20px,4vh,40px);min-height:44px;padding:0 4px;background:none;border:0;font-size:14px;font-weight:600;color:var(--muted);cursor:pointer;text-decoration:underline;text-underline-offset:4px;transition:opacity .4s}
#loader.cut .bg,#loader.cut .count,#loader.cut .skip,#loader.cut .logo{opacity:0}
#loader.cut{pointer-events:none}
#story{position:relative;height:640vh}
.no-js #story{height:auto}
#stage{position:sticky;top:0;z-index:1;height:100vh;height:100svh;overflow:clip}
.no-js #stage{position:relative;height:auto;padding:120px 0 40px}
#gl{position:fixed;inset:0;width:100%;height:100%;display:block;z-index:2;pointer-events:none;opacity:0;transition:opacity .6s}
#gl.on{opacity:1}
#labs{position:fixed;inset:0;z-index:4;pointer-events:none}
.features .wrap,.specs,.price,.demo,footer{position:relative;z-index:3}
.demo,footer{background:var(--paper)}
.word{position:absolute;left:0;right:0;top:45%;transform:translateY(-50%);display:flex;justify-content:center;align-items:center;line-height:.8;z-index:1;pointer-events:none;user-select:none;transition:color .4s}
.no-js .word{position:relative;top:auto;transform:none}
.word .half{display:block;flex:none;overflow:hidden;padding:.06em .02em .04em}
.word .half span{display:block;transition:transform 1.1s var(--ease)}
.js .word .half span{transform:translateY(105%)}
.js.ready .word .half span{transform:none}
.js.ready .word .half:last-child span{transition-delay:.1s}
.word .gap{width:.02em;flex:none;position:relative;align-self:stretch}
#poster{position:absolute;left:50%;top:50%;width:2.4em;max-width:none;transform:translate(-50%,-50%);opacity:0;transition:opacity .6s}
.show-poster #poster,.no-js #poster{opacity:1}
.hero-copy{position:absolute;left:0;right:0;bottom:clamp(20px,4vh,44px);z-index:3}
.js .hero-copy .wrap>*{opacity:0;transform:translateY(14px);transition:opacity .8s var(--ease),transform .8s var(--ease)}
.js.ready .hero-copy .wrap>*{opacity:1;transform:none}
.js.ready .hero-copy .wrap>:nth-child(2){transition-delay:.1s}
.js.ready .hero-copy .wrap>:nth-child(3){transition-delay:.2s}
.panel{position:absolute;z-index:3;left:max(var(--pad),calc((100vw - var(--max))/2 + var(--pad)));top:50%;transform:translateY(-50%);width:min(540px,calc(100vw - 2*var(--pad)));display:flex;flex-direction:column;gap:18px;opacity:0;visibility:hidden}
.panel.live{visibility:visible}
.no-js .panel{position:relative;left:auto;top:auto;transform:none;opacity:1;visibility:visible;margin:64px var(--pad) 0}
.panel .ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:6px}
.lab{position:absolute;left:0;top:0;z-index:3;opacity:0;pointer-events:none;font-size:13px;font-weight:600;line-height:1;white-space:nowrap;padding:7px 11px;background:var(--paper);color:var(--ink);box-shadow:0 0 0 1px var(--line),0 4px 14px -4px rgba(0,0,0,.25);will-change:transform}
.lab::before{content:"";position:absolute;right:100%;top:50%;width:16px;height:1.5px;background:var(--ink)}
.row.dock{align-items:stretch}
.row.dock .txt{display:flex;flex-direction:column;justify-content:space-between;gap:32px}
.slot{height:clamp(200px,20vw,300px);flex:none}
.shot{position:relative;overflow:hidden}
.shot img{width:100%}
form{display:flex;flex-direction:column;gap:22px}
fieldset{border:0;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
legend{font-size:14px;font-weight:600;padding:0;margin-bottom:10px}
.frow{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.frow.org{grid-template-columns:2fr 1fr}
.fld{display:flex;flex-direction:column;gap:8px}
.fld label{font-size:14px;font-weight:600}
.fld input,.fld textarea{width:100%;min-height:50px;padding:12px 14px;border:1px solid var(--field-line);border-radius:var(--r);background:var(--field);font:inherit;font-size:16px;color:var(--ink);transition:border-color .15s,box-shadow .15s}
.fld textarea{resize:vertical;min-height:110px}
.fld input:focus,.fld textarea:focus{outline:none;border-color:var(--ink);box-shadow:0 0 0 3px rgba(249,106,6,.4)}
.school{display:none}
.is-school .school{display:grid}
form .btn{align-self:flex-start}
.seg{display:inline-flex;padding:4px;background:var(--paper-2);gap:4px;align-self:flex-start;flex-wrap:wrap}
.seg button{min-height:44px;padding:0 18px;border:0;background:transparent;font-weight:600;font-size:15px;cursor:pointer;touch-action:manipulation;color:var(--body)}
.seg button[aria-pressed=true]{background:var(--paper);color:var(--ink);box-shadow:0 1px 2px rgba(0,0,0,.12),0 2px 8px -2px rgba(0,0,0,.1)}
@media (max-width:1080px){
  .links{display:none}
  .menu{display:block;position:relative}
  .menu summary{list-style:none;min-height:44px;display:flex;align-items:center;padding:0 6px;font-weight:600;font-size:15px;cursor:pointer}
  .menu summary::-webkit-details-marker{display:none}
  .menu ul{position:absolute;right:0;top:48px;background:var(--paper);padding:8px;min-width:200px;box-shadow:0 1px 2px rgba(0,0,0,.08),0 16px 40px -12px rgba(0,0,0,.3)}
  .menu li a{display:flex;min-height:44px;align-items:center;padding:0 12px}
}
@media (max-width:900px){
  .word{top:36%}
  .hero-copy .facts{display:none}
  .panel{top:auto;bottom:0;transform:none;width:100%;left:0;padding:24px var(--pad) 28px;background:var(--paper);gap:12px}
  .slot{height:220px}
  .features .rows>.row:first-child .shot{margin-top:180px}   /* room for the drone to hover before it drops the board in */
}
@media (max-width:560px){
  .nav .btn .long{display:none}
  .nav .btn .short{display:inline}
  .hero-copy .ctas .alt{display:none}
  .frow,.frow.org{grid-template-columns:1fr}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important}}
'''

def page(title, theme_key, theme_default, fonts_href, css, body, font_load, size_cap, hero_px, extra_js=''):
    boot = ("<script>\n(function(){var d=document.documentElement;d.classList.replace('no-js','js');\n"
            f"var t=null;try{{t=localStorage.getItem('{theme_key}')}}catch(e){{}}\n"
            + (f"if(!t)t='{theme_default}';\n" if theme_default else "if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';\n")
            + "d.dataset.theme=t;})();\n</script>")
    js = scripts
    for a, b in [("localStorage.setItem('kite-theme'", f"localStorage.setItem('{theme_key}'"),
                 ("document.fonts.load('900 125% 100px Archivo', 'KITE')", f"document.fonts.load({font_load!r}, 'KITE')"),
                 ("innerHeight * (mob ? .3 : .44)", size_cap),
                 ("const heroPx = mobile ? Math.min(W * .8, H * .4) : Math.min(W * .42, H * .56);", hero_px)]:
        assert js.count(a) == 1, a
        js = js.replace(a, b)
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="KITE is a 75 g STEM drone kit from AtumX. Assemble it, code the WINGZ flight controller with blocks or Python, practise in a simulator, then fly.">
<meta name="theme-color" content="#0a0b0c">
<meta name="color-scheme" content="light dark">
{boot}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts_href}" rel="stylesheet">
{head_common}<style>{css}{ENGINE_CSS}</style>
</head>
<body>
{body}
{js}{extra_js}</body>
</html>
'''

# ======================================================================
# 1. NIGHT SHIFT: cinematic, dark by default, industrial condensed type
# ======================================================================
NIGHT_CSS = r'''
/*
  KITE / Night Shift
  A dark hangar: the drone is the only lit object. Big Shoulders Display, a
  condensed industrial face like stencilled hangar signage, for the large words;
  Instrument Sans for reading. Orange is the drone's canopy colour and is used
  for the primary action, the price and the parts counts, never for small text.
*/
:root{
  --paper:#e8e9e6;--paper-2:#dcddd9;--ink:#0f1011;--body:#393b3e;--muted:#5c5f63;
  --line:rgba(15,16,17,.14);--orange:#f96a06;--r:2px;
  --field:#f5f5f3;--field-line:rgba(15,16,17,.3);--ink-hover:#000;
  --word:#d5d6d2;--pad:clamp(20px,4vw,64px);--max:1400px;--ease:cubic-bezier(.2,.7,.1,1);
  --display:'Big Shoulders Display',Impact,'Arial Narrow',sans-serif;
}
[data-theme=dark]{
  --paper:#0a0b0c;--paper-2:#131416;--ink:#f2f1ed;--body:#b3b4b1;--muted:#86888b;
  --line:rgba(242,241,237,.12);--field:#101113;--field-line:rgba(242,241,237,.24);--ink-hover:#fff;
  --word:#191a1d;color-scheme:dark;
}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.6 'Instrument Sans',system-ui,sans-serif;-webkit-font-smoothing:antialiased;transition:background-color .4s,color .4s}
.d{font-family:var(--display);font-weight:800;text-transform:uppercase;letter-spacing:.005em;line-height:.9}
.logo{font-family:var(--display);font-weight:900;font-size:26px;letter-spacing:.04em;line-height:1}
.logo b{color:var(--orange);font-weight:900}
.links{display:flex;gap:30px;font-size:15px;font-weight:500;color:var(--body)}
.links a{padding:10px 0}
@media (hover:hover){.links a:hover{color:var(--ink)}}
.links .free{color:var(--ink)}
.links .free span{margin-left:6px;font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--orange)}
.nav.solid{box-shadow:0 1px 0 var(--line)}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:50px;padding:0 24px;border-radius:var(--r);background:var(--orange);color:#0f1011;font-weight:600;font-size:16px;border:0;cursor:pointer;touch-action:manipulation;transition:background-color .2s,transform .2s var(--ease)}
.btn svg{width:16px;height:16px;transition:transform .25s var(--ease)}
.btn.alt{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line),inset 0 0 0 1.5px var(--muted)}
@media (hover:hover){.btn:hover{background:#ff7d1f}.btn:hover svg{transform:translateX(3px)}.btn.alt:hover{background:var(--ink);color:var(--paper)}}
.btn:active{transform:scale(.97)}
.nav .btn{min-height:42px;padding:0 18px;font-size:15px}

.count b{font-family:var(--display);font-weight:900;font-size:clamp(96px,18vw,300px);line-height:.8}

/* hero: a towering KITE behind the drone */
.word{font-family:var(--display);font-weight:900;font-size:min(30vw,60vh);letter-spacing:.01em;color:var(--word)}
.hero-copy .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) auto auto;align-items:end;gap:24px 56px}
.hero-copy .lead strong{display:block;font-family:var(--display);font-weight:800;text-transform:uppercase;font-size:clamp(40px,4.4vw,68px);line-height:.88;margin-bottom:14px}
.hero-copy .lead p{color:var(--body);font-size:16px;line-height:1.55;max-width:44ch}
.facts{display:grid;grid-template-columns:auto auto;gap:14px 36px}
.facts div{display:flex;flex-direction:column}
.facts dt{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);order:2}
.facts dd{font-family:var(--display);font-weight:800;font-size:34px;line-height:1;font-variant-numeric:tabular-nums}
.hero-copy .ctas{display:flex;flex-direction:column;gap:10px}

.panel h2{font-family:var(--display);font-weight:800;text-transform:uppercase;font-size:clamp(52px,6.4vw,104px);line-height:.86;text-wrap:balance}
.panel h2 .soft{color:var(--orange)}
.panel p{color:var(--body);font-size:18px;max-width:42ch;text-wrap:pretty}
.panel .parts{display:flex;flex-wrap:wrap;gap:6px}
.panel .parts li{font-size:14px;font-weight:500;padding:7px 12px;background:var(--paper-2);border-radius:var(--r)}
.lab{border-radius:var(--r)}

/* sections */
.sec{padding:clamp(96px,13vw,180px) 0}
.h2{font-family:var(--display);font-weight:800;text-transform:uppercase;font-size:clamp(56px,8.4vw,136px);line-height:.86;text-wrap:balance;max-width:12ch}
.features .rows{display:flex;flex-direction:column;gap:clamp(72px,10vw,140px);margin-top:clamp(56px,8vw,104px)}
.row{display:grid;grid-template-columns:5fr 7fr;gap:clamp(28px,5vw,88px);align-items:center}
.row.flip{grid-template-columns:7fr 5fr}
.row.flip .txt{order:2}
.row h3{font-family:var(--display);font-weight:800;text-transform:uppercase;font-size:clamp(36px,3.6vw,56px);line-height:.9;margin-bottom:18px;text-wrap:balance}
.row p{color:var(--body);max-width:42ch;text-wrap:pretty}
.shot{border-radius:var(--r);box-shadow:0 0 0 1px var(--line),0 30px 60px -30px rgba(0,0,0,.6)}

/* what's in the box: a parts manifest with big counts */
.specs{background:var(--paper-2)}
.specs .cols{display:grid;grid-template-columns:1fr 1fr;gap:clamp(40px,7vw,120px)}
.specs h2{font-family:var(--display);font-weight:800;text-transform:uppercase;font-size:clamp(40px,4.4vw,68px);line-height:.9;margin-bottom:32px}
.tbl div{display:flex;justify-content:space-between;align-items:baseline;gap:24px;padding:14px 0;border-top:1px solid var(--line);font-size:16px}
.tbl div:last-child{border-bottom:1px solid var(--line)}
.tbl dt{color:var(--body)}
.tbl dd{font-weight:600;text-align:right;font-variant-numeric:tabular-nums}
.tbl.box div{display:grid;grid-template-columns:4.6em 1fr;align-items:center;gap:20px;padding:10px 0}
.tbl.box dd{order:-1;text-align:left;white-space:nowrap;font-family:var(--display);font-weight:800;font-size:34px;line-height:1;color:var(--orange)}
.tbl.box dt{color:var(--ink);font-weight:500}

/* price: one huge number */
.price{background:var(--paper);text-align:center}
.price .h2{margin:0 auto;max-width:none}
.price .amt{font-family:var(--display);font-weight:900;font-size:clamp(140px,26vw,420px);line-height:.8;color:var(--orange);margin-top:clamp(20px,3vw,40px);font-variant-numeric:tabular-nums}
.price .gst{color:var(--muted);margin-top:clamp(40px,5vw,72px)}
.price h3{font-size:15px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:clamp(48px,6vw,80px)}
.price .incl{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 0;max-width:980px;margin:18px auto 40px}
.price .incl li{padding:0 18px;color:var(--body)}
.price .incl li+li{box-shadow:inset 1px 0 0 var(--line)}

.demo .grid{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(40px,7vw,120px)}
.demo .intro p{color:var(--body);max-width:42ch;margin-top:28px}
.demo .points{margin-top:40px;display:flex;flex-direction:column}
.demo .points li{display:grid;grid-template-columns:10em 1fr;gap:14px;padding:14px 0;border-top:1px solid var(--line)}
.demo .points b{font-weight:600}
.demo .points span{color:var(--body)}
form{background:var(--paper-2);padding:clamp(24px,3vw,40px);border-radius:var(--r)}
.seg button[aria-pressed=true]{background:var(--paper)}

footer .top{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px;padding-top:72px;padding-bottom:40px;border-top:1px solid var(--line)}
footer .brand p{color:var(--body);max-width:30ch;margin-top:16px}
footer h2{font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:600;color:var(--muted);margin-bottom:14px}
footer li a,footer li{display:inline-block;padding:4px 0}
@media (hover:hover){footer li a:hover{color:var(--orange)}}
footer .bottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-bottom:24px;font-size:14px;color:var(--muted)}
.wordmark{font-family:var(--display);font-weight:900;font-size:31vw;line-height:.74;text-align:center;color:var(--word);margin-top:12px;overflow:hidden;user-select:none}

@media (max-width:900px){
  .hero-copy .wrap{grid-template-columns:1fr;gap:18px}
  .hero-copy .ctas{flex-direction:row;flex-wrap:wrap}
  .panel h2{font-size:clamp(40px,11vw,56px)}
  .panel p{font-size:15px}
  .row,.row.flip,.specs .cols,.demo .grid{grid-template-columns:1fr}
  .row.flip .txt{order:0}
  .price .incl{flex-direction:column;align-items:center}
  .price .incl li+li{box-shadow:none}
  footer .top{grid-template-columns:1fr 1fr}
  footer .brand{grid-column:1/-1}
}
@media (max-width:560px){.demo .points li{grid-template-columns:1fr;gap:2px}}
'''
NIGHT_BODY = f'''{NAV}

{loader_block}<main>
{STORY}

<section class="sec features" id="features" aria-labelledby="fh"><div class="wrap">
  <h2 class="h2" id="fh">One kit. Three ways to learn.</h2>
  {ROWS}
</div></section>

<section class="sec specs" aria-label="What's in the box and specifications"><div class="wrap cols">
  <div>
    <h2>What’s in the box</h2>
    {BOX}
  </div>
  <div>
    <h2>Specifications</h2>
    {SPECS}
  </div>
</div></section>

<section class="sec price" id="price" aria-labelledby="prh"><div class="wrap">
  <h2 class="h2" id="prh">Pick your crew.</h2>
  <div class="amt">₹7,999</div>
  <p class="gst">KITE drone kit, complete. Inclusive of GST.</p>
  <h3>Everything to build and fly</h3>
  <ul class="incl">
      {INCL}
  </ul>
  <a class="btn" href="#enquiry">Buy KITE{ARROW}</a>
</div></section>

<section class="sec demo" id="enquiry" aria-labelledby="dh"><div class="wrap grid">
  <div class="intro">
    {DEMO_INTRO}
  </div>
  {FORM}
</div></section>
</main>

<footer><div class="wrap top">
  {FOOT_COLS}
</div><div class="wrap bottom"><span>© 2026 AtumX Inc. All rights reserved.</span><span>Designed and built in Chennai.</span></div>
<div class="wordmark" aria-hidden="true">KITE</div></footer>
'''
open(OUT + '/kite-night.html', 'w', encoding='utf-8').write(page(
    'KITE · Night Shift · AtumX', 'kite-theme-night', 'dark',
    'https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Instrument+Sans:wght@400;500;600;700&display=swap',
    NIGHT_CSS, NIGHT_BODY, "900 100px 'Big Shoulders Display'",
    "innerHeight * (mob ? .42 : .74)",
    "const heroPx = mobile ? Math.min(W * .8, H * .4) : Math.min(W * .4, H * .54);"))

# ======================================================================
# 2. SPEC SHEET: precise, light, editorial; sticky section headings
# ======================================================================
SPEC_CSS = r'''
/*
  KITE / Spec Sheet
  Laid out like a well-made product datasheet: one grotesque (Schibsted
  Grotesk) with tabular figures, a cool white page, hairline rules only where
  they separate data. Each section heading holds its place on the left while
  the content scrolls past on the right. The hero KITE is outlined so the
  drone reads in front of it.
*/
:root{
  --paper:#f5f6f8;--paper-2:#eaecef;--ink:#0d1117;--body:#394150;--muted:#5a6271;
  --line:rgba(13,17,23,.12);--orange:#f96a06;--r:8px;
  --field:#fff;--field-line:rgba(13,17,23,.22);--ink-hover:#000;
  --word:#b9bfc8;--pad:clamp(20px,4vw,56px);--max:1360px;--ease:cubic-bezier(.2,.7,.1,1);
}
[data-theme=dark]{
  --paper:#0c0f13;--paper-2:#151a20;--ink:#edf0f4;--body:#b2b9c4;--muted:#89929f;
  --line:rgba(237,240,244,.12);--field:#10141a;--field-line:rgba(237,240,244,.22);--ink-hover:#fff;
  --word:#2d343e;color-scheme:dark;
}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.6 'Schibsted Grotesk',system-ui,sans-serif;-webkit-font-smoothing:antialiased;transition:background-color .4s,color .4s}
.logo{font-weight:900;font-size:21px;letter-spacing:-.02em;line-height:1}
.logo b{color:var(--orange);font-weight:900}
.links{display:flex;gap:28px;font-size:15px;font-weight:500;color:var(--body)}
.links a{padding:10px 0}
@media (hover:hover){.links a:hover{color:var(--ink)}}
.links .free{color:var(--ink)}
.links .free span{margin-left:6px;font-size:12px;font-weight:600;color:var(--muted)}
.nav.solid{box-shadow:0 1px 0 var(--line)}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 22px;border-radius:999px;background:var(--ink);color:var(--paper);font-weight:600;font-size:16px;border:0;cursor:pointer;touch-action:manipulation;transition:background-color .2s,transform .2s var(--ease)}
.btn svg{width:16px;height:16px;transition:transform .25s var(--ease)}
.btn.alt{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--field-line)}
@media (hover:hover){.btn:hover{background:var(--ink-hover)}.btn:hover svg{transform:translateX(3px)}.btn.alt:hover{background:var(--paper-2)}}
.btn:active{transform:scale(.97)}
.btn.go{background:var(--orange);color:#0d1117}
@media (hover:hover){.btn.go:hover{background:#ff7d1f}}
.nav .btn{min-height:40px;padding:0 18px;font-size:15px}

.count b{font-weight:800;font-size:clamp(72px,12vw,190px);line-height:.85;letter-spacing:-.05em}

/* hero: outlined KITE, a ruled spec strip */
.word{font-weight:900;font-size:min(25vw,44vh);letter-spacing:-.04em;color:transparent;-webkit-text-stroke:max(1.5px,.009em) var(--word)}
.hero-copy .wrap{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;gap:22px 48px}
.hero-copy .lead strong{display:block;font-size:clamp(26px,2.4vw,34px);line-height:1.1;font-weight:800;letter-spacing:-.025em;margin-bottom:8px}
.hero-copy .lead p{color:var(--body);font-size:16px;line-height:1.5;max-width:52ch}
.hero-copy .ctas{display:flex;gap:10px;flex-wrap:wrap}
.facts{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line);order:3}
.facts div{display:flex;flex-direction:column-reverse;gap:2px;padding:14px 0 0 16px;box-shadow:inset 1px 0 0 var(--line)}
.facts div:first-child{padding-left:0;box-shadow:none}
.facts dt{font-size:13px;color:var(--muted)}
.facts dd{font-weight:700;font-size:24px;line-height:1.1;letter-spacing:-.02em}
.tbl dd,.count b{font-variant-numeric:tabular-nums}   /* only where numbers line up; in this face tnum also spaces out punctuation */

.panel h2{font-weight:800;font-size:clamp(38px,4.6vw,64px);line-height:1;letter-spacing:-.035em;text-wrap:balance}
.panel h2 .soft{color:var(--muted)}
.panel p{color:var(--body);text-wrap:pretty}
.panel .parts{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line)}
.panel .parts li{font-size:15px;padding:10px 0;border-bottom:1px solid var(--line)}
.panel .parts li:nth-child(odd){padding-right:12px}
.lab{border-radius:999px}

/* sections: heading holds on the left, content scrolls on the right */
.sec{padding:clamp(88px,11vw,150px) 0}
.split{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(32px,5vw,80px);align-items:start}
.side{position:sticky;top:104px}
.h2{font-weight:800;font-size:clamp(34px,3.6vw,52px);line-height:1.02;letter-spacing:-.035em;text-wrap:balance}
.features .rows{display:flex;flex-direction:column;gap:clamp(56px,7vw,96px)}
.row{display:grid;grid-template-columns:5fr 7fr;gap:clamp(24px,3vw,48px);align-items:center}
.row.flip{grid-template-columns:7fr 5fr}
.row.flip .txt{order:2}
.row h3{font-weight:700;font-size:clamp(22px,1.9vw,28px);line-height:1.15;letter-spacing:-.02em;margin-bottom:10px;text-wrap:balance}
.row p{color:var(--body);font-size:16px;text-wrap:pretty}
.shot{border-radius:12px;background:#fff;box-shadow:0 1px 2px rgba(13,17,23,.06),0 14px 34px -14px rgba(13,17,23,.22)}
.shot::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px oklch(0 0 0 / .1);pointer-events:none}

.specs .split+.split{margin-top:clamp(56px,7vw,96px)}
.tbl{border-top:1px solid var(--ink)}
.tbl div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:24px;padding:13px 0;border-bottom:1px solid var(--line);font-size:16px}
.tbl dt{color:var(--muted)}
.tbl dd{font-weight:500}
.tbl.box div{grid-template-columns:minmax(0,1fr) auto}
.tbl.box dt{color:var(--ink)}
.tbl.box dd{font-weight:700}

.price .buy{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,4vw,56px);padding:clamp(28px,3.5vw,48px);border-radius:16px;background:var(--paper-2)}
.price .amt{font-weight:800;font-size:clamp(64px,7.5vw,120px);line-height:.9;letter-spacing:-.05em}
.price .amt small{display:block;font-size:15px;font-weight:500;letter-spacing:0;color:var(--muted);margin-top:18px;max-width:22ch}
.price h3{font-size:16px;font-weight:700;margin-bottom:12px}
.checks{display:flex;flex-direction:column;gap:10px;margin-bottom:28px}
.checks li{display:grid;grid-template-columns:20px 1fr;gap:10px;color:var(--body);font-size:16px;line-height:1.45}
.checks li::before{content:"";width:16px;height:16px;margin-top:3px;background:var(--orange);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M3 8.5l3.2 3L13 4.5' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M3 8.5l3.2 3L13 4.5' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}

.demo .side p{color:var(--body);max-width:40ch;margin-top:20px}
.demo .points{margin-top:28px;border-top:1px solid var(--line)}
.demo .points li{display:grid;grid-template-columns:9em 1fr;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);font-size:16px}
.demo .points b{font-weight:600}
.demo .points span{color:var(--body)}
.seg{border-radius:999px}
.seg button{border-radius:999px}

/* floating buy bar */
.buybar{position:fixed;left:50%;bottom:18px;z-index:15;display:flex;align-items:center;gap:18px;padding:8px 8px 8px 22px;border-radius:999px;background:var(--ink);color:var(--paper);box-shadow:0 1px 2px rgba(0,0,0,.2),0 18px 40px -16px rgba(0,0,0,.45);transform:translate(-50%,calc(100% + 30px));transition:transform .45s var(--ease)}
.buybar.on{transform:translate(-50%,0)}
.buybar .nm{font-size:15px;font-weight:500;opacity:.75;white-space:nowrap}
.buybar .pr{font-weight:800;font-size:18px;letter-spacing:-.02em}
.buybar .btn{min-height:42px;white-space:nowrap}

footer .top{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:40px;padding-top:64px;padding-bottom:48px;border-top:1px solid var(--line)}
footer .brand p{color:var(--body);max-width:30ch;margin-top:16px}
footer h2{font-size:14px;font-weight:600;color:var(--muted);margin-bottom:14px}
footer li a,footer li{display:inline-block;padding:4px 0}
@media (hover:hover){footer li a:hover{text-decoration:underline;text-underline-offset:4px}}
footer .bottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-bottom:96px;font-size:14px;color:var(--muted)}

@media (max-width:900px){
  .hero-copy .wrap{grid-template-columns:1fr}
  .panel h2{font-size:clamp(30px,8vw,40px)}
  .panel p{font-size:15px}
  .split,.row,.row.flip,.price .buy{grid-template-columns:1fr}
  .side{position:static}
  .row.flip .txt{order:0}
  footer .top{grid-template-columns:1fr 1fr}
  footer .brand{grid-column:1/-1}
  .buybar .nm{display:none}
}
@media (max-width:560px){.demo .points li{grid-template-columns:1fr;gap:2px}}
'''
SPEC_BODY = f'''{NAV}

{loader_block}<main>
{STORY}

<section class="sec features" id="features" aria-labelledby="fh"><div class="wrap split">
  <div class="side"><h2 class="h2" id="fh">One kit. Three ways to learn.</h2></div>
  {ROWS}
</div></section>

<section class="sec specs" aria-label="What's in the box and specifications"><div class="wrap">
  <div class="split">
    <div class="side"><h2 class="h2">What’s in the box</h2></div>
    {BOX}
  </div>
  <div class="split">
    <div class="side"><h2 class="h2">Specifications</h2></div>
    {SPECS}
  </div>
</div></section>

<section class="sec price" id="price" aria-labelledby="prh"><div class="wrap split">
  <div class="side"><h2 class="h2" id="prh">Pick your crew.</h2></div>
  <div class="buy">
    <div class="amt">₹7,999<small>KITE drone kit, complete. Inclusive of GST.</small></div>
    <div>
      <h3>Everything to build and fly</h3>
      <ul class="checks">
      {INCL}
      </ul>
      <a class="btn go" href="#enquiry">Buy KITE{ARROW}</a>
    </div>
  </div>
</div></section>

<section class="sec demo" id="enquiry" aria-labelledby="dh"><div class="wrap split">
  <div class="side">
    {DEMO_INTRO}
  </div>
  {FORM}
</div></section>
</main>

<div class="buybar" id="buybar" aria-hidden="true"><span class="nm">KITE drone kit</span><span class="pr">₹7,999</span><a class="btn go" href="#price" tabindex="-1">Buy KITE</a></div>

<footer><div class="wrap top">
  {FOOT_COLS}
</div><div class="wrap bottom"><span>© 2026 AtumX Inc. All rights reserved.</span><span>Designed and built in Chennai.</span></div></footer>
'''
BUYBAR_JS = '''<script>
/* Floating buy bar: shows once the story is behind the reader, steps aside near the price, the form and the footer. */
(function () {
  const bar = document.getElementById('buybar'), story = document.getElementById('story'), link = bar.querySelector('a');
  const near = new Set();
  const io = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? near.add(e.target) : near.delete(e.target)); update(); }, { threshold: .1 });
  ['price', 'enquiry'].forEach(id => io.observe(document.getElementById(id))); io.observe(document.querySelector('footer'));
  function update() {
    const on = story.getBoundingClientRect().bottom < innerHeight * .5 && !near.size;
    bar.classList.toggle('on', on); bar.setAttribute('aria-hidden', String(!on)); link.tabIndex = on ? 0 : -1;
  }
  addEventListener('scroll', update, { passive: true }); update();
})();
</script>
'''
open(OUT + '/kite-spec.html', 'w', encoding='utf-8').write(page(
    'KITE · Spec Sheet · AtumX', 'kite-theme-spec', None,
    'https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800;900&display=swap',
    SPEC_CSS, SPEC_BODY, "900 100px 'Schibsted Grotesk'",
    "innerHeight * (mob ? .3 : .44)",
    "const heroPx = mobile ? Math.min(W * .74, H * .36) : Math.min(W * .38, H * .5);",
    BUYBAR_JS))
print('ok')
