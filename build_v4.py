import sys, re, os, shutil, io, contextlib
sys.path.insert(0, '/home/claude/gen')
with contextlib.redirect_stdout(io.StringIO()):
    import gen_home as G
from js_parts import GLOBE_JS, CONS_JS, BG_JS, PARTICLE_JS
VER = '4.9.3'
T = '/home/claude/v4/pixelnooks/'
shutil.rmtree(T, ignore_errors=True)
for d in ['assets/css', 'assets/js', 'assets/fonts', 'assets/img', 'templates', 'parts', 'inc']: os.makedirs(T + d)
FS = '/home/claude/render/node_modules/@fontsource/'
for pkg, ws in [('geist-sans', [400, 500, 600, 700]), ('geist-mono', [400, 500])]:
    for w in ws: shutil.copy(f'{FS}{pkg}/files/{pkg}-latin-{w}-normal.woff2', T + 'assets/fonts/')
shutil.copy('/home/claude/render/pn-mark.png', T + 'assets/img/pn-mark.png')
shutil.copy('/home/claude/v4/core.php', T + 'inc/core.php')
shutil.copy('/home/claude/v4/security.php', T + 'inc/security.php')
shutil.copy('/home/claude/v4/cron-fallback.php', T + 'inc/cron-fallback.php')
shutil.copy('/home/claude/v4/qrcodegen.js', T + 'assets/js/qrcodegen.js')
shutil.copy('/home/claude/v4/pn-2fa-qr.js', T + 'assets/js/pn-2fa-qr.js')
os.makedirs(T + 'js', exist_ok=True); shutil.copy('/home/claude/bk/th/themes/pixelnooks-updated_v3.5/js/admin.js', T + 'js/admin.js'); os.makedirs(T + 'assets', exist_ok=True); shutil.copy('/home/claude/bk/th/themes/pixelnooks-updated_v3.5/assets/nooks-logo.png', T + 'assets/nooks-logo.png')
def W(p, c): open(T + p, 'w').write(c.strip() + '\n')

E = lambda php: '<?php echo ' + php + '; ?>'
def L(s):
    s = s.replace('ref="{{ cvRef }}" ', '').replace('ref="{{ conRef }}" ', '').replace('ref="{{ bgRef }}" ', '').replace('ref="{{ ptRef }}" ', '')
    for a, k in [('Main.dc.html#services', 'services'), ('Main.dc.html#plans', 'pricing'), ('Main.dc.html#team', 'about'), ('Main.dc.html#guides', 'blog'),
                 ('"#plans"', None), ('"#guides"', None), ('Main.dc.html', 'home'), ('Contact.dc.html', 'contact')]:
        if k is None:
            kk = {'"#plans"': 'pricing', '"#guides"': 'blog'}[a]
            s = s.replace('href=' + a, 'href="' + E("esc_url( pn_url( '" + kk + "' ) )") + '"')
        else:
            s = s.replace('href="' + a + '"', 'href="' + E("esc_url( pn_url( '" + k + "' ) )") + '"')
    s = s.replace(G.LOGO, E("esc_url( pn_asset( 'img/pn-mark.png' ) )"))
    assert '{{' not in s and '.dc.html' not in s, re.findall(r'.{40}(?:\{\{|\.dc\.html).{20}', s)[:3]
    return s

# ---------------- CSS ----------------
ff = ''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url(../fonts/{pkg}-latin-{w}-normal.woff2) format('woff2')}}\n"
             for fam, pkg, ws in [('Geist', 'geist-sans', [400, 500, 600, 700]), ('Geist Mono', 'geist-mono', [400, 500])] for w in ws)
EXTRA = r"""
/* WordPress */
.admin-bar .hd{top:32px}@media (max-width:782px){.admin-bar .hd{top:46px}}
.screen-reader-text{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:absolute;left:-9999px;top:8px;z-index:100;padding:10px 16px;border-radius:8px;background:#19aeb8;color:#021015}.skip:focus{left:16px}
:focus-visible{outline:2px solid #5fe3cf;outline-offset:3px}
.hd nav ul{display:flex;gap:30px;margin:0;padding:0;list-style:none}
.hd nav .nl.now{color:#fff}
.mnav{display:none;border-top:1px solid var(--line);padding:12px 20px 20px}.mnav.open{display:block}
.mnav ul{margin:0;padding:0;list-style:none}.pn .mnav ul a{display:block;padding:12px 4px;color:#e8f1f4;font-size:17px;border-bottom:1px solid var(--line);background-image:none}
.mnav a.b{display:flex;margin-top:16px;width:100%;color:#021015}
@container (min-width:901px){.mnav{display:none!important}}
/* theme toggle */
.tgl{display:inline-flex;width:38px;height:38px;align-items:center;justify-content:center;border-radius:9px;border:1px solid rgba(140,200,220,.2);background:none;color:#c9d6dc;cursor:pointer;transition:border-color .2s,color .2s}
.tgl:hover{border-color:#5fe3cf;color:#fff}html[data-theme=light] .tgl{border-color:rgba(10,50,60,.2);color:#2c3f48}html[data-theme=light] .tgl:hover{color:#071319;border-color:#19aeb8}
.tgl .mo{display:none}html[data-theme=light] .tgl .mo{display:block}html[data-theme=light] .tgl .su{display:none}
.tgl svg{transition:transform .5s cubic-bezier(.2,.7,.2,1)}.tgl:hover svg{transform:rotate(25deg)}
/* announcement */
.ann{overflow:hidden;border-bottom:1px solid var(--line);background:#051319;font-size:13.5px;color:#c9d6dc}
.ann .in{max-width:1240px;margin:0 auto;padding:9px 40px;box-sizing:border-box;display:flex;justify-content:center;gap:14px;flex-wrap:wrap}
.ann.mq .in{display:flex;justify-content:flex-start;flex-wrap:nowrap;max-width:none;padding:9px 0;width:max-content;animation:mq 38s linear infinite}
.ann.mq .in span{padding:0 48px}@keyframes mq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.ann.mq .in{animation:none}}
/* sub pages */
.pgh{max-width:1240px;margin:0 auto;padding:80px 40px 0;box-sizing:border-box}
.pgh .crumb{font-size:14px;color:#586d78}.pgh .crumb a{color:#8b9fa9}
.pgh h1{margin:14px 0 0;max-width:900px;font:700 64px/1.02 Geist,Inter,sans-serif;letter-spacing:-.045em;color:#fff}
.pgh p.lead{margin:22px 0 0;max-width:640px;color:#8b9fa9;font-size:19px}
.svl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.svc{display:flex;flex-direction:column;gap:10px;padding:26px;border-radius:16px;border:1px solid var(--line);background:#06131b;color:#e8f1f4;transition:border-color .25s,background .25s}
.svc:hover{border-color:rgba(95,227,207,.4);background:#071a23;color:#e8f1f4}
.svc .st{font:600 19px Geist,Inter,sans-serif;color:#fff}.svc .sd{color:#8b9fa9;font-size:15px;flex:1}.svc .spr{font:500 13px 'Geist Mono',ui-monospace,monospace;color:#5fe3cf}
.svc .st{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .3s}.svc:hover .st{background-size:100% 1px}
.solo .pv{display:block}
.kl{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.kl li{display:flex;gap:12px;align-items:flex-start;padding:16px 18px;border-radius:12px;border:1px solid var(--line);background:#06131b;color:#c9d6dc}
.kl li i{flex:0 0 auto;margin-top:3px;color:#5fe3cf}
.steps3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;counter-reset:st}
.steps3 div{position:relative;padding:24px;border-radius:14px;border:1px solid var(--line);background:#06131b;color:#c9d6dc;counter-increment:st}
.steps3 div::before{content:counter(st);display:inline-flex;width:28px;height:28px;margin-bottom:14px;align-items:center;justify-content:center;border-radius:50%;border:1px solid rgba(95,227,207,.5);font:500 13px 'Geist Mono',ui-monospace,monospace;color:#9ff5e8}
.ps{border-top:1px solid var(--line)}.ps a{display:flex;justify-content:space-between;gap:20px;padding:18px 6px;border-bottom:1px solid var(--line);color:#e8f1f4}
.ps a span:last-child{font:500 14px 'Geist Mono',ui-monospace,monospace;color:#5fe3cf;white-space:nowrap}
.pc ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}.pc li{display:flex;gap:10px;align-items:flex-start;color:#e8f1f4;font-size:14.5px}.pc li i{color:#5fe3cf;margin-top:3px}
/* contact */
.inp{width:100%;box-sizing:border-box;margin-top:6px;padding:12px 14px;border-radius:10px;border:1px solid #1d3542;background:#030b10;color:#eef4ff;font:400 15px Geist,Inter,sans-serif;transition:border-color .2s}.inp:focus{outline:none;border-color:#5fe3cf;box-shadow:0 0 0 3px rgba(95,227,207,.15)}
.opt{display:flex;align-items:center;gap:10px;padding:12px 14px;border-radius:10px;border:1px solid #1d3542;cursor:pointer;font-size:15px;transition:border-color .2s,background .2s}.opt:has(input:checked){border-color:#19aeb8;background:#0a2a33}.opt input{accent-color:#19aeb8;margin:0}
.in1{animation:in .4s ease both}.in2{animation:in .4s ease .9s both}.in3{animation:in .4s ease 1.6s both}@keyframes in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.hp{position:absolute;left:-9999px}
.ferr{margin:0 0 16px;padding:12px 14px;border-radius:10px;background:rgba(255,94,98,.1);border:1px solid rgba(255,94,98,.35);color:#ffb3b5;font-size:14.5px}
.fok{margin:0 0 16px;padding:12px 14px;border-radius:10px;background:rgba(95,227,207,.08);border:1px solid rgba(95,227,207,.3);color:#9ff5e8;font-size:14.5px}
/* footer */
.fcols{display:grid;grid-template-columns:1.2fr 1fr 1fr 1.4fr;gap:40px}
.fcols h3{margin:0 0 14px;font:500 13px 'Geist Mono',ui-monospace,monospace;color:#586d78}
.fcols ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:9px}.fcols ul a{color:#8b9fa9;font-size:14.5px}.fcols ul a:hover{color:#fff}
.hd{background:#030b10;animation:none!important;box-shadow:0 10px 30px -20px rgba(0,0,0,.8)}
html[data-theme=light] .hd{box-shadow:0 10px 30px -24px rgba(10,40,50,.35)}
.sub{display:flex;gap:8px;margin-top:12px}.sub .inp{flex:1;min-width:0;margin:0;min-height:42px}.sub .b{flex:0 0 auto;min-height:42px}
/* posts */
.wrap{max-width:1240px;margin:0 auto;padding:72px 40px 120px;box-sizing:border-box}
.ptitle{margin:0;max-width:900px;font:700 56px/1.03 Geist,Inter,sans-serif;letter-spacing:-.045em;color:#fff}
.plist{margin-top:48px;border-top:1px solid var(--line)}
.pitem{display:flex;gap:28px;align-items:baseline;padding:26px 8px;border-bottom:1px solid var(--line);color:#e8f1f4}
.pitem time{flex:0 0 110px;font:500 13.5px 'Geist Mono',ui-monospace,monospace;color:#586d78}
.pitem h2{margin:0;font:500 21px/1.35 Geist,Inter,sans-serif;letter-spacing:-.01em}
.pitem h2 span{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .3s}.pitem:hover h2 span{background-size:100% 1px}
.pitem p{margin:8px 0 0;color:#8b9fa9;font-size:15.5px}
.pitem:hover{color:#9ff5e8}
.pager{display:flex;gap:10px;margin-top:40px}.pn .pager .page-numbers{display:inline-flex;min-width:40px;height:40px;padding:0 10px;box-sizing:border-box;align-items:center;justify-content:center;border-radius:8px;border:1px solid var(--line);color:#c9d6dc;background-image:none}.pager .current{border-color:#19aeb8;color:#9ff5e8}
.rprog{position:fixed;left:0;top:0;height:2px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,#19aeb8,#9ff5e8);z-index:60}
@supports (animation-timeline:scroll()){.rprog{animation:progx linear both;animation-timeline:scroll(root)}@keyframes progx{to{transform:scaleX(1)}}}
.art{max-width:760px;margin:0 auto}
.meta{margin:18px 0 0;font:500 13.5px 'Geist Mono',ui-monospace,monospace;color:#586d78}
.prose{margin-top:48px;color:#c9d6dc;font-size:18px;line-height:1.75}
.prose h2{margin:56px 0 16px;font:700 32px/1.15 Geist,Inter,sans-serif;letter-spacing:-.03em;color:#fff}
.prose h3{margin:40px 0 12px;font:600 23px/1.25 Geist,Inter,sans-serif;color:#fff}
.prose p,.prose ul,.prose ol{margin:0 0 22px}.prose li{margin:6px 0}
.pn .prose a{color:#5fe3cf;text-decoration:underline;text-underline-offset:3px;text-decoration-color:rgba(95,227,207,.4);background-image:none}
.prose img{max-width:100%;height:auto;border-radius:12px}
.prose blockquote{margin:28px 0;padding:4px 0 4px 22px;border-left:2px solid #19aeb8;color:#e8f1f4}
.prose code{font:500 .88em 'Geist Mono',ui-monospace,monospace;padding:2px 6px;border-radius:6px;background:#0a1c24;color:#9ff5e8}
.prose pre{overflow:auto;padding:18px 20px;border-radius:12px;background:#06141b;border:1px solid var(--line)}.prose pre code{padding:0;background:none}
.prose table{width:100%;border-collapse:collapse;font-size:16px}.prose th,.prose td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left}
.toc{margin:40px 0 0;padding:20px 22px;border-radius:14px;border:1px solid var(--line);background:#06131b}
.toc b{display:block;margin-bottom:10px;font:500 13px 'Geist Mono',ui-monospace,monospace;color:#586d78}
.toc ol{margin:0;padding-left:20px;color:#8b9fa9}.toc li{margin:6px 0}.toc a{color:#c9d6dc}
.endbox{margin-top:64px;padding:32px;border-radius:18px;border:1px solid var(--line);background:#051018;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.endbox b{display:block;font:600 21px Geist,Inter,sans-serif;color:#fff}.endbox span{color:#8b9fa9}
/* scrollbar */
html{scrollbar-color:#17414b #030b10;scrollbar-width:thin}
::-webkit-scrollbar{width:11px;height:11px}::-webkit-scrollbar-track{background:#030b10}
::-webkit-scrollbar-thumb{background:#153a44;border-radius:8px;border:3px solid #030b10}::-webkit-scrollbar-thumb:hover{background:#19aeb8}
/* underline: teal, slow, full width */
.pn a:not(.b):not(.qc):not(.row):not(.pitem):not(.lg):not(.tab):not(.svc):not(.bcard){background-image:linear-gradient(#5fe3cf,#5fe3cf);transition:background-size .6s cubic-bezier(.2,.7,.2,1),color .2s}
.tab .tt,.tn,.gt,.pitem h2 span,.svc .st,.bcard .bt,.acc .ico+div>div:first-child{background:linear-gradient(#5fe3cf,#5fe3cf) 0 100%/0 1px no-repeat;transition:background-size .6s cubic-bezier(.2,.7,.2,1),color .25s}
.tab:hover .tt,.row:hover .tn,.tcard:hover .tn,.row:hover .gt,.pitem:hover h2 span,.svc:hover .st,.bcard:hover .bt,.acc :hover>.ico+div>div:first-child{background-size:100% 1px}
/* report + stamp: show once when seen */
.js .rv{animation:none;opacity:0;transform:translateY(28px) scale(.98);transition:opacity .7s ease,transform .8s cubic-bezier(.2,.7,.2,1)}
.js .rv.in{opacity:1;transform:none}
.js .rv .stamp{animation:none;opacity:0}
.pn .stamp{position:relative;font-size:17px!important;padding:8px 18px!important;border-width:2.5px!important;letter-spacing:3px!important;border-radius:10px!important;text-shadow:0 0 12px rgba(95,227,207,.45)}
.pn .stamp::after{content:'';position:absolute;inset:-5px;border-radius:14px;border:1px solid rgba(95,227,207,.5);opacity:0}
.js .rv.in .stamp{animation:stamp4 5s cubic-bezier(.2,.8,.2,1) .5s infinite both}
.js .rv.in .stamp::after{animation:sring 5s ease-out .5s infinite both}
.js .rv.in{animation:thud 5s ease .5s infinite}
@keyframes stamp4{0%{opacity:0;transform:scale(2.6) rotate(-20deg);filter:blur(2px)}9%{opacity:1;transform:scale(.9) rotate(-9deg);filter:none}12%{transform:scale(1.06) rotate(-10deg)}15%,80%{opacity:1;transform:scale(1) rotate(-10deg)}92%,100%{opacity:0;transform:scale(1) rotate(-10deg)}}
@keyframes sring{0%,8%{opacity:0;transform:scale(1)}10%{opacity:.9;transform:scale(1)}26%,100%{opacity:0;transform:scale(1.45)}}
@keyframes thud{0%,8.6%,100%{transform:none}9.4%{transform:translateY(2px) scale(.996)}11%{transform:none}}
@media (prefers-reduced-motion:reduce){.js .rv.in,.js .rv.in .stamp,.js .rv.in .stamp::after{animation:none!important;opacity:1}}
html[data-theme=light] .pn .stamp{text-shadow:none}
@keyframes stamp3{0%{opacity:0;transform:scale(1.9) rotate(-14deg)}12%{opacity:1;transform:scale(.96) rotate(-10deg)}16%{transform:scale(1) rotate(-10deg)}78%{opacity:1;transform:scale(1) rotate(-10deg)}92%,100%{opacity:0;transform:scale(1) rotate(-10deg)}}
@media (prefers-reduced-motion:reduce){.js .rv.in .stamp{animation:none;opacity:1}}
.ptx{margin-top:14px!important}
/* staggered card reveal */
.js .stg>*{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .7s cubic-bezier(.2,.7,.2,1),border-color .3s,background .3s}
.js .stg.in>*{opacity:1;transform:none}
.js .stg.in>:nth-child(1){transition-delay:0ms}.js .stg.in>:nth-child(2){transition-delay:70ms}.js .stg.in>:nth-child(3){transition-delay:140ms}.js .stg.in>:nth-child(4){transition-delay:210ms}.js .stg.in>:nth-child(5){transition-delay:280ms}.js .stg.in>:nth-child(6){transition-delay:350ms}.js .stg.in>:nth-child(7){transition-delay:420ms}.js .stg.in>:nth-child(8){transition-delay:490ms}.js .stg.in>:nth-child(9){transition-delay:560ms}.js .stg.in>:nth-child(10){transition-delay:630ms}.js .stg.in>:nth-child(11){transition-delay:700ms}.js .stg.in>:nth-child(12){transition-delay:770ms}
.js .stg.in>.glow:hover{transform:translateY(-3px);transition-delay:0s}
@media (prefers-reduced-motion:reduce){.js .stg>*{opacity:1;transform:none;transition:none}}
/* glowing border cards */
@property --ga{syntax:'<angle>';inherits:false;initial-value:0deg}
.glow{position:relative;isolation:isolate;transition:transform .35s cubic-bezier(.2,.7,.2,1),border-color .3s,background .3s}
.glow::before{content:'';position:absolute;inset:-1px;border-radius:inherit;padding:1px;background:conic-gradient(from var(--ga),transparent 0 62%,rgba(95,227,207,.15) 72%,#9ff5e8 86%,transparent 92%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);opacity:0;transition:opacity .35s;pointer-events:none}
.glow:hover{transform:translateY(-3px)}.glow:hover::before{opacity:1;animation:ga 2.6s linear infinite}@keyframes ga{to{--ga:360deg}}
.sico{display:inline-flex;width:46px;height:46px;align-items:center;justify-content:center;border-radius:12px;background:rgba(95,227,207,.07);border:1px solid rgba(95,227,207,.2);color:#5fe3cf}
.sico path,.sico circle,.sico rect,.sico ellipse,.sico polyline{stroke-dasharray:1;stroke-dashoffset:0}
.glow:hover .sico path,.glow:hover .sico circle,.glow:hover .sico rect,.glow:hover .sico ellipse,.glow:hover .sico polyline{animation:draw2 .9s cubic-bezier(.4,0,.2,1) both}@keyframes draw2{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}

/* HUD corner brackets */
.hud{--hc:rgba(95,227,207,.55);--hs:14px;background-image:linear-gradient(var(--hc),var(--hc)),linear-gradient(var(--hc),var(--hc)),linear-gradient(var(--hc),var(--hc)),linear-gradient(var(--hc),var(--hc));background-size:var(--hs) 1.5px,1.5px var(--hs),var(--hs) 1.5px,1.5px var(--hs);background-position:0 0,0 0,100% 100%,100% 100%;background-repeat:no-repeat;transition:background-size .45s cubic-bezier(.2,.7,.2,1),transform .35s cubic-bezier(.2,.7,.2,1),border-color .3s}
.hud:hover{--hs:30px;--hc:#5fe3cf}
html[data-theme=light] .hud{--hc:rgba(11,143,138,.55)}html[data-theme=light] .hud:hover{--hc:#0b8f8a}
/* read chip */
.rd{display:inline-flex;align-items:center;gap:10px;font-weight:500;color:#5fe3cf}
.rd i{display:inline-flex;width:30px;height:30px;align-items:center;justify-content:center;border-radius:8px;border:1px solid rgba(95,227,207,.4);transition:background .3s,color .3s,border-color .3s}
.rd svg{transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.bcard:hover .rd i,a.rd:hover i{background:#5fe3cf;border-color:#5fe3cf;color:#031015}.bcard:hover .rd svg,a.rd:hover svg{transform:translateX(2px)}
.pn a.rd{background-image:none!important}
html[data-theme=light] .rd{color:#0b8f8a}html[data-theme=light] .rd i{border-color:rgba(11,143,138,.4)}html[data-theme=light] .bcard:hover .rd i,html[data-theme=light] a.rd:hover i{background:#0b8f8a;border-color:#0b8f8a;color:#fff}
.bcard .bf{align-items:center}
/* team: hexagon avatar + initials watermark */
.tcard{position:relative;overflow:hidden}
.tav{position:relative;width:56px;height:56px;margin-bottom:16px;border-radius:16px;display:flex;align-items:center;justify-content:center;background:linear-gradient(145deg,#13434f,#0a1f27);box-shadow:inset 0 0 0 1px rgba(95,227,207,.28),0 10px 24px -14px rgba(95,227,207,.6);color:#e9fffb;font:600 17px Geist,Inter,sans-serif;letter-spacing:.02em;transition:box-shadow .4s,transform .4s cubic-bezier(.2,.7,.2,1)}

.tcard:hover .tav{box-shadow:inset 0 0 0 1px #5fe3cf,0 14px 30px -12px rgba(95,227,207,.75);transform:translateY(-2px)}
.tcard .tc{display:inline-flex;align-items:center;gap:6px}
html[data-theme=light] .tav{background:linear-gradient(145deg,#dff4f2,#c9ebe8);color:#06625e;box-shadow:inset 0 0 0 1px rgba(11,143,138,.3)}
/* --- clean-up: fewer template tells --- */
.glow::before{display:none!important}
.glow{transition:transform .35s cubic-bezier(.2,.7,.2,1),border-color .3s,background .3s,box-shadow .35s}
.glow:hover{border-color:rgba(95,227,207,.45)!important;box-shadow:0 18px 40px -28px rgba(95,227,207,.45)}
html[data-theme=light] .glow:hover{border-color:rgba(11,143,138,.45)!important;box-shadow:0 18px 40px -28px rgba(10,60,70,.35)}
.hud{background-image:none!important}
.fcols h3,.toc b,.bcard time,.tcard .tc,.svc .spr,.ps a span:last-child{font-family:Geist,Inter,sans-serif!important;letter-spacing:0}
.fcols h3{font-weight:600;font-size:14px;color:#c9d6dc}
/* users panel */
.upanel{overflow:hidden;font-size:14.5px}
.uhd{display:flex;justify-content:space-between;align-items:center;padding:16px 22px;border-bottom:1px solid var(--line);color:#fff;font-weight:500}
.ulive{display:inline-flex;align-items:center;gap:8px;color:#8b9fa9;font-size:13px;font-weight:400}
.urow{display:flex;align-items:center;gap:14px;padding:14px 22px;border-bottom:1px solid var(--line)}
.uav{flex:0 0 36px;height:36px;border-radius:11px;display:flex;align-items:center;justify-content:center;background:#0f2a33;color:#c9d6dc;font-weight:600;font-size:13px}
.uav.us{background:linear-gradient(145deg,#19aeb8,#0f6f78);color:#fff}
.unm{flex:1;display:flex;flex-direction:column;min-width:0}.unm b{color:#e8f1f4;font-weight:500}.unm>span{color:#8b9fa9;font-size:13px}
.urole{color:#8b9fa9;font-size:13.5px}
.ubtn{padding:5px 11px;border-radius:7px;border:1px solid rgba(255,94,98,.45);color:#ff8a8d;font-size:12.5px}
.uus{position:relative;max-height:0;padding-top:0;padding-bottom:0;opacity:0;overflow:hidden;border-bottom-width:0;animation:uus 9s ease-in-out infinite}
@keyframes uus{0%,6%{max-height:0;opacity:0;padding-top:0;padding-bottom:0;background:transparent}14%{max-height:80px;opacity:1;padding-top:14px;padding-bottom:14px;background:rgba(95,227,207,.1)}30%,70%{max-height:80px;opacity:1;padding-top:14px;padding-bottom:14px;background:rgba(95,227,207,.03)}78%{max-height:80px;opacity:1;padding-top:14px;padding-bottom:14px;background:rgba(255,94,98,.07)}88%,100%{max-height:0;opacity:0;padding-top:0;padding-bottom:0}}
.ust{position:relative;display:block;height:18px}.ust span{position:absolute;left:0;top:0;white-space:nowrap}
.ust .s2{opacity:0;animation:s2 9s ease infinite}.ust .s1{animation:s1 9s ease infinite}
@keyframes s1{0%,66%{opacity:1}70%,100%{opacity:0}}@keyframes s2{0%,68%{opacity:0}72%,100%{opacity:1;color:#ff8a8d}}
.ubtn{animation:ubtn 9s ease infinite}@keyframes ubtn{0%,70%{transform:none;background:transparent}73%{transform:scale(.92);background:rgba(255,94,98,.2)}76%,100%{transform:none;background:transparent}}
.ufoot{display:flex;gap:10px;align-items:center;padding:14px 22px;color:#8b9fa9;font-size:13.5px}.ukey{color:#5fe3cf;display:inline-flex}
@media (prefers-reduced-motion:reduce){.uus{animation:none;max-height:none;opacity:1;padding:14px 22px}.ust .s1,.ust .s2,.ubtn{animation:none}.ust .s2{display:none}}
html[data-theme=light] .uav{background:#e7eff1;color:#2c3f48}html[data-theme=light] .uav.us{color:#fff}html[data-theme=light] .unm b,html[data-theme=light] .uhd{color:#071319}
html[data-theme=light] .unm>span,html[data-theme=light] .urole,html[data-theme=light] .ufoot,html[data-theme=light] .ulive{color:#51656f}html[data-theme=light] .ubtn{color:#b3262c}html[data-theme=light] .ukey{color:#0b8f8a}
/* resolved badge */
.rsv{display:inline-flex;align-items:center;gap:9px;padding:6px 12px 6px 8px;border-radius:999px;background:rgba(95,227,207,.08);border:1px solid rgba(95,227,207,.3);color:#9ff5e8;font-size:13.5px;font-weight:500}
.rsv .rg{stroke:#5fe3cf;stroke-width:2;stroke-dasharray:1;stroke-dashoffset:1}.rsv .rc{stroke:#5fe3cf;stroke-width:2.4;stroke-dasharray:1;stroke-dashoffset:1}
.rsv .rt{opacity:0}
.js .rv.in .rsv .rg{animation:rg 4.5s ease .4s infinite}.js .rv.in .rsv .rc{animation:rc 4.5s ease .4s infinite}.js .rv.in .rsv .rt{animation:rt 4.5s ease .4s infinite}
@keyframes rg{0%{stroke-dashoffset:1}22%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}
@keyframes rc{0%,20%{stroke-dashoffset:1}32%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}
@keyframes rt{0%,28%{opacity:0;transform:translateX(-6px)}38%,88%{opacity:1;transform:none}100%{opacity:0}}
html:not(.js) .rsv .rg,html:not(.js) .rsv .rc{stroke-dashoffset:0}html:not(.js) .rsv .rt{opacity:1}
@media (prefers-reduced-motion:reduce){.rsv .rg,.rsv .rc{animation:none!important;stroke-dashoffset:0}.rsv .rt{animation:none!important;opacity:1}}
html[data-theme=light] .rsv{background:rgba(11,143,138,.08);border-color:rgba(11,143,138,.35);color:#06625e}html[data-theme=light] .rsv .rg,html[data-theme=light] .rsv .rc{stroke:#0b8f8a}
/* about values */
.vgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.vcard{display:flex;flex-direction:column;gap:12px;padding:26px 24px;border-radius:16px;border:1px solid var(--line);background:#06131b}
.vcard b{color:#fff;font-weight:600;font-size:17px;line-height:1.35}.vcard p{margin:0;color:#8b9fa9;font-size:15px}
html[data-theme=light] .vcard{background:#fff;border-color:rgba(10,50,60,.12)}html[data-theme=light] .vcard b{color:#071319}html[data-theme=light] .vcard p{color:#51656f}
@container (max-width:900px){.vgrid{grid-template-columns:1fr}.urole{display:none}}
/* hero quick cards */
.qks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:56px}
.qk{display:flex;flex-direction:column;gap:8px;padding:22px 24px;border-radius:16px;border:1px solid var(--line);background:#061620;color:#e8f1f4;transition:border-color .3s,transform .35s cubic-bezier(.2,.7,.2,1),background .3s}
.qk:hover{border-color:rgba(95,227,207,.45);transform:translateY(-3px);color:#e8f1f4}
.qki{display:inline-flex;width:40px;height:40px;margin-bottom:6px;align-items:center;justify-content:center;border-radius:11px;background:rgba(95,227,207,.08);color:#5fe3cf}
.qkl{font-size:13px;color:#8b9fa9}.qk b{font-weight:600;font-size:16.5px;line-height:1.35;color:#fff;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.qka{display:inline-flex;align-items:center;gap:10px;margin-top:auto;padding-top:12px;font-weight:500;font-size:14.5px;color:#5fe3cf}
.qka i{display:inline-flex;width:30px;height:30px;align-items:center;justify-content:center;border-radius:50%;border:1px solid rgba(95,227,207,.45);transition:background .3s,color .3s,transform .35s}
.qk:hover .qka i{background:#5fe3cf;color:#031015;transform:translateX(3px)}
.qke{border-color:rgba(255,94,98,.28)}.qke:hover{border-color:rgba(255,94,98,.6)}.qke .qki{background:rgba(255,94,98,.1);color:#ff8a8d}.qke .qkl,.qke .qka{color:#ff8a8d}.qke .qka i{border-color:rgba(255,94,98,.5)}.qke:hover .qka i{background:#ff5e62;color:#fff}
html[data-theme=light] .qk{background:#fff;border-color:rgba(10,50,60,.12)}html[data-theme=light] .qk b{color:#071319}html[data-theme=light] .qkl{color:#51656f}html[data-theme=light] .qka,html[data-theme=light] .qki{color:#0b8f8a}html[data-theme=light] .qka i{border-color:rgba(11,143,138,.45)}html[data-theme=light] .qk:hover .qka i{background:#0b8f8a;color:#fff}
html[data-theme=light] .qke .qkl,html[data-theme=light] .qke .qka,html[data-theme=light] .qke .qki{color:#b3262c}
/* band */
.band{display:flex;justify-content:space-between;align-items:center;gap:28px;flex-wrap:wrap;padding:34px 38px;border-radius:20px;border:1px solid var(--line);background:linear-gradient(120deg,rgba(25,174,184,.12),rgba(6,19,27,.6) 55%)}
.band b{display:block;color:#fff;font:600 24px Geist,Inter,sans-serif;letter-spacing:-.02em}.band span{color:#8b9fa9}
html[data-theme=light] .band{background:linear-gradient(120deg,rgba(25,174,184,.14),#fff 60%);border-color:rgba(10,50,60,.12)}html[data-theme=light] .band b{color:#071319}html[data-theme=light] .band span{color:#51656f}
/* process */
.proc{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.proc::before{content:'';position:absolute;left:18px;right:18px;top:18px;height:1px;background:linear-gradient(90deg,#5fe3cf,rgba(95,227,207,.15));transform-origin:left;transform:scaleX(0);transition:transform 1.4s cubic-bezier(.2,.7,.2,1) .2s}
.proc.in::before,html:not(.js) .proc::before{transform:none}
.pstep{position:relative}.pstep span{position:relative;z-index:1;display:inline-flex;width:36px;height:36px;align-items:center;justify-content:center;border-radius:50%;background:#030b10;border:1px solid #5fe3cf;color:#9ff5e8;font-weight:600;margin-bottom:18px}
.pstep b{display:block;color:#fff;font-size:17px;font-weight:600;margin-bottom:6px}.pstep p{margin:0;color:#8b9fa9;font-size:15px}
html[data-theme=light] .pstep span{background:#f4f7f8;color:#0a7f7a;border-color:#0b8f8a}html[data-theme=light] .pstep b{color:#071319}html[data-theme=light] .pstep p{color:#51656f}
/* finder */
.fopts{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:18px}
.fopt{position:relative;padding:11px 16px;border-radius:999px;border:1px solid var(--line);background:#06131b;color:#c9d6dc;font-size:14.5px;cursor:pointer;transition:border-color .25s,background .25s,color .25s}
.fopt input{position:absolute;opacity:0;width:1px;height:1px}.fopt:hover{border-color:rgba(95,227,207,.4)}
.fopt:has(input:checked){border-color:#5fe3cf;background:rgba(95,227,207,.1);color:#fff}.fopt:has(input:focus-visible){outline:2px solid #5fe3cf;outline-offset:2px}
.fr{display:none;align-items:center;gap:18px;padding:24px;border-radius:16px;border:1px solid rgba(95,227,207,.3);background:#06131b;animation:in .45s ease both}
.fr b{display:block;color:#fff;font-size:20px;font-weight:600;margin:2px 0 4px}.fr p{margin:0;color:#8b9fa9;font-size:15px}
.finder:has(.fopt input[value='0']:checked) .fr0{display:flex}.finder:has(.fopt input[value='1']:checked) .fr1{display:flex}.finder:has(.fopt input[value='2']:checked) .fr2{display:flex}.finder:has(.fopt input[value='3']:checked) .fr3{display:flex}.finder:has(.fopt input[value='4']:checked) .fr4{display:flex}.finder:has(.fopt input[value='5']:checked) .fr5{display:flex}
html[data-theme=light] .fopt{background:#fff;color:#2c3f48;border-color:rgba(10,50,60,.15)}html[data-theme=light] .fopt:has(input:checked){background:#e9f7f6;color:#071319;border-color:#0b8f8a}
html[data-theme=light] .fr{background:#fff}html[data-theme=light] .fr b{color:#071319}html[data-theme=light] .fr p{color:#51656f}
/* clocks */
.clocks{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.clk{display:flex;flex-direction:column;gap:4px;padding:24px;border-radius:16px;border:1px solid var(--line);background:#06131b}
.ck-c{color:#8b9fa9;font-size:14px}.ck-t{color:#fff;font:600 40px/1.1 Geist,Inter,sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums}.ck-d{color:#586d78;font-size:13.5px}
html[data-theme=light] .clk{background:#fff}html[data-theme=light] .ck-t{color:#071319}html[data-theme=light] .ck-c{color:#51656f}
@container (max-width:900px){.qks,.proc,.clocks{grid-template-columns:1fr}.proc::before{display:none}.fr{flex-direction:column;align-items:flex-start}.band{padding:26px 22px}}
/* heading scale */
.pn h2.h2{font-size:44px!important;line-height:1.06!important}
@container (max-width:900px){.pn h2.h2{font-size:32px!important}}
/* report footer: stamp centred with equal space above and below */
article.panel.rv{padding-bottom:26px!important}
article.panel.rv>div:last-child{align-items:center!important;margin-top:22px!important;padding-top:26px!important}
/* one spacing rule for all sections */
.pn main section.px:not(.pgh):not(.hero):not(.wrap){padding-top:120px!important}
.pn main .story>.px{padding-top:120px!important}
@container (max-width:900px){
.pn main section.px:not(.pgh):not(.hero):not(.wrap){padding-top:64px!important}
.pn main .story>.px{padding-top:64px!important}
.pn main section.px:has(.cbox),.pn main section.px:has(.band){padding-bottom:72px!important}
.pn main section.hero{padding-bottom:16px!important}
.qks{margin-top:36px}}
/* blog cards, badge style (matches quick cards and team) */
.bcard{--ac:95,227,207;position:relative;overflow:hidden;padding:22px 24px 0!important;gap:12px!important;background:linear-gradient(180deg,#0a1e27,#06131b 70%)!important;transform-origin:50% -24px;transition:border-color .3s}
.bgrid>.bcard:nth-child(3n+2){--ac:106,178,242}.bgrid>.bcard:nth-child(3n+3){--ac:126,224,181}
.bcard::before{content:'';position:absolute;left:0;right:0;top:0;height:3px;background:rgb(var(--ac));opacity:.9}
.bch{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.bcard .pdate{background:rgba(var(--ac),.1)!important;border-color:rgba(var(--ac),.3)!important;color:rgb(var(--ac))!important}
.bmin{padding:3px 10px;border-radius:999px;border:1px solid rgba(var(--ac),.35);color:rgb(var(--ac));font-size:12.5px;font-weight:500;white-space:nowrap}
.bcard .bt{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;margin-top:4px}
.bcard .bca{display:flex;align-items:center;justify-content:space-between;margin:auto -24px 0;padding:14px 24px;border-top:1px solid rgba(var(--ac),.18);background:rgba(var(--ac),.06);color:rgb(var(--ac));font-weight:500;font-size:14.5px;transition:background .3s}
.bcard .be+.bca{margin-top:auto}.bcard .be{margin-bottom:10px}
.bca i{display:inline-flex;width:30px;height:30px;align-items:center;justify-content:center;border-radius:50%;border:1px solid rgba(var(--ac),.5);transition:background .3s,color .3s,transform .35s}
.bcard:hover{animation:swing 1.1s ease;border-color:rgba(var(--ac),.5)!important;box-shadow:none!important;transform:none}
.bcard:hover .bca{background:rgba(var(--ac),.16)}.bcard:hover .bca i{background:rgb(var(--ac));color:#031015;transform:translateX(3px)}
.bfeat{padding:34px 38px 0!important}.bfeat .bca{margin:auto -38px 0;padding:16px 38px}
html[data-theme=light] .pn .bcard{background:#fff!important;--ac:11,143,138}html[data-theme=light] .bgrid>.bcard:nth-child(3n+2){--ac:30,110,190}html[data-theme=light] .bgrid>.bcard:nth-child(3n+3){--ac:22,130,90}
html[data-theme=light] .bcard:hover .bca i{color:#fff}
@container (max-width:900px){.bcard{padding:20px 20px 0!important}.bcard .bca{margin:auto -20px 0;padding:13px 20px}.bfeat{padding:22px 20px 0!important}.bfeat .bca{margin:auto -20px 0;padding:13px 20px}.bcard .bt{font-size:18px}}
@media (prefers-reduced-motion:reduce){.bcard:hover{animation:none}}
/* page cards: badge style kit (services, pricing, about) */
.bx{--ac:95,227,207;position:relative;overflow:hidden;border:1px solid var(--line);border-radius:16px;background:linear-gradient(180deg,#0a1e27,#06131b 70%)!important;transform-origin:50% -24px;transition:border-color .3s}
.bx:nth-child(4n+2){--ac:106,178,242}.bx:nth-child(4n+3){--ac:126,224,181}.bx:nth-child(4n+4){--ac:56,208,224}
.bx::before{content:'';position:absolute;left:0;right:0;top:0;height:3px;background:rgb(var(--ac));opacity:.9;z-index:2}
.bx:hover{animation:swing 1.1s ease;border-color:rgba(var(--ac),.5)!important;box-shadow:none!important;transform:none}
.bx .sico{background:rgba(var(--ac),.1)!important;border-color:rgba(var(--ac),.3)!important;color:rgb(var(--ac))!important}
.bx:hover .sico path,.bx:hover .sico circle,.bx:hover .sico rect,.bx:hover .sico ellipse,.bx:hover .sico polyline{animation:draw2 .9s cubic-bezier(.4,0,.2,1) both}
.bxh{display:flex;align-items:center;justify-content:space-between;gap:10px}
.bpill{padding:3px 10px;border-radius:999px;border:1px solid rgba(var(--ac),.35);color:rgb(var(--ac));font-size:12.5px;font-weight:500;white-space:nowrap}
.bxa{display:flex;align-items:center;justify-content:space-between;margin:auto -24px 0;padding:14px 24px;border-top:1px solid rgba(var(--ac),.18);background:rgba(var(--ac),.06);color:rgb(var(--ac));font-weight:500;font-size:14.5px;transition:background .3s}
.bxa i{display:inline-flex;width:30px;height:30px;align-items:center;justify-content:center;border-radius:50%;border:1px solid rgba(var(--ac),.5);transition:background .3s,color .3s,transform .35s}
.bx:hover .bxa{background:rgba(var(--ac),.16)}.bx:hover .bxa i{background:rgb(var(--ac));color:#031015;transform:translateX(3px)}
.svc.bx{padding:24px 24px 0!important;gap:12px}.svc.bx .sd{margin-bottom:12px}.svc.bx:hover{background:linear-gradient(180deg,#0a1e27,#06131b 70%)!important}
.proc::before{display:none!important}.proc{gap:16px!important}
.pstep.bx{padding:24px 22px 24px}.pstep.bx span{background:rgba(var(--ac),.1)!important;border-color:rgba(var(--ac),.5)!important;color:rgb(var(--ac))!important}
.fr.bx{border-color:rgba(var(--ac),.3)!important}.fr.bx .sico{flex:0 0 46px}
.psg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.psc{display:flex;flex-direction:column;gap:12px;padding:22px 24px 0;color:#e8f1f4}.psc:hover{color:#e8f1f4}
.psc .st{font:600 17px/1.35 Geist,Inter,sans-serif;color:#fff;margin-bottom:10px}
.pn a.bx{background-image:linear-gradient(180deg,#0a1e27,#06131b 70%)!important}
html[data-theme=light] .pn .bx{background:#fff!important;--ac:11,143,138}html[data-theme=light] .bx:nth-child(4n+2){--ac:30,110,190}html[data-theme=light] .bx:nth-child(4n+3){--ac:22,130,90}html[data-theme=light] .bx:nth-child(4n+4){--ac:10,120,140}
html[data-theme=light] .pn a.bx{background-image:none!important}html[data-theme=light] .psc,html[data-theme=light] .psc .st{color:#071319}html[data-theme=light] .bx:hover .bxa i{color:#fff}
@container (max-width:900px){.psg{grid-template-columns:1fr}.svc.bx{padding:20px 20px 0!important}.psc{padding:20px 20px 0}.bxa{margin:auto -20px 0;padding:13px 20px}}
@media (prefers-reduced-motion:reduce){.bx:hover{animation:none}}
/* post layout */
.pgrid{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;max-width:1120px;margin:0 auto;align-items:start}
.art2{min-width:0;max-width:740px}
.pmeta{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.pby{color:#8b9fa9}
.pside{align-self:stretch}.pstick{position:sticky;top:96px;display:flex;flex-direction:column;gap:14px}
.admin-bar .pstick{top:128px}
.tocs{margin:0}.tocs ol{list-style:none;padding:0;margin:0;border-left:1px solid var(--line)}
.tocs li{margin:0}.tocs a{display:block;padding:7px 0 7px 14px;margin-left:-1px;border-left:2px solid transparent;color:#8b9fa9!important;font-size:14px;line-height:1.4;background-image:none!important;transition:color .2s,border-color .2s}
.tocs a:hover{color:#e8f1f4!important}.tocs a.on{color:#9ff5e8!important;border-left-color:#5fe3cf}
.scard{padding:20px;border-radius:16px;border:1px solid var(--line);background:#06131b}
.sfree b{display:block;color:#fff;font-size:16px;font-weight:600}.sfree p{margin:6px 0 14px;color:#8b9fa9;font-size:14px}.sfree .b{width:100%}
.acard{--ac:95,227,207;display:flex;gap:14px;align-items:flex-start}
.acard.ac1{--ac:106,178,242}.acard.ac2{--ac:126,224,181}.acard.ac3{--ac:56,208,224}
.aav{flex:0 0 46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(var(--ac),.35),#0b2129 70%);box-shadow:0 0 0 2px rgba(var(--ac),.5);color:#fff;font-weight:600;font-size:15px}
.atx{display:flex;flex-direction:column;min-width:0}.awb{font-size:12.5px;color:#71848d}.atx b{color:#fff;font-size:16px;font-weight:600;margin-top:1px}.arl{color:rgb(var(--ac));font-size:13.5px}.alk{color:#8b9fa9;font-size:13.5px;margin-top:6px;line-height:1.5}
.abox{margin-top:56px;padding:26px 28px;border-radius:18px;border:1px solid var(--line);background:linear-gradient(180deg,#0a1e27,#06131b 70%);position:relative;overflow:hidden}
.abox::before{content:'';position:absolute;left:0;right:0;top:0;height:3px;background:#5fe3cf;opacity:.85}
.abig .aav{flex-basis:64px;height:64px;font-size:20px}.abig .atx b{font-size:20px}.abig .alk{font-size:15px}.aab{margin-top:12px;font-weight:500;align-self:flex-start}
.endbox.mob{display:none}
html[data-theme=light] .scard,html[data-theme=light] .abox{background:#fff;border-color:rgba(10,50,60,.12)}html[data-theme=light] .sfree b,html[data-theme=light] .atx b{color:#071319}
html[data-theme=light] .sfree p,html[data-theme=light] .alk,html[data-theme=light] .pby,html[data-theme=light] .tocs a{color:#51656f!important}html[data-theme=light] .tocs a.on{color:#06625e!important;border-left-color:#0b8f8a}
html[data-theme=light] .aav{background:radial-gradient(circle at 35% 30%,rgba(var(--ac),.25),#eef7f7 70%);color:#071319}html[data-theme=light] .arl{filter:brightness(.6)}
.tocm{display:none}
@container (max-width:1000px){.pgrid{grid-template-columns:1fr;gap:0}.pside{display:none}.tocm{display:block}.endbox.mob{display:flex}.art2{max-width:none}}
@container (max-width:900px){.abox{padding:20px}.abig .aav{flex-basis:52px;height:52px;font-size:17px}.abig .atx b{font-size:18px}}
/* story: chat and report the same size */
@container (min-width:901px){
.story .cols:last-of-type{align-items:stretch!important}
.story .cols:last-of-type>div:nth-child(2),.story .cols:last-of-type>div:nth-child(3){flex:1 1 0!important;display:flex;flex-direction:column}
.story .cols:last-of-type .chat,.story .cols:last-of-type article.panel{flex:1;box-sizing:border-box}
.story .cols:last-of-type .chat{display:flex;flex-direction:column}
.story .cols:last-of-type article.panel{display:flex;flex-direction:column}
.story .cols:last-of-type article.panel>div:last-child{margin-top:auto!important}}
/* compact report: labels above text, full width */
.story article.panel{padding:24px 26px 20px!important}
.story .rgrid{grid-template-columns:1fr!important;gap:4px!important;margin-top:20px!important}
.story .rgrid>span:nth-child(odd){padding-top:0!important;font-size:12px!important}
.story .rgrid>span:nth-child(odd):not(:first-child){margin-top:18px}
.story .rgrid>span:nth-child(even){font-size:15px;line-height:1.65}
/* staff badges */
.bdg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.bd2{--ac:95,227,207;position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:24px 18px 0;border-radius:16px;background:linear-gradient(180deg,#0a1e27,#06131b 70%);border:1px solid var(--line);overflow:hidden;transform-origin:50% -20px;transition:border-color .3s}
.bdg>.bd2:nth-child(4n+2){--ac:106,178,242}.bdg>.bd2:nth-child(4n+3){--ac:126,224,181}.bdg>.bd2:nth-child(4n+4){--ac:56,208,224}
.bd2::before{content:'';position:absolute;left:0;right:0;top:0;height:3px;background:rgb(var(--ac));opacity:.85}
.bd2:hover{border-color:rgba(var(--ac),.5);animation:swing 1.1s ease}
@keyframes swing{0%{transform:rotate(0)}20%{transform:rotate(2.2deg)}45%{transform:rotate(-1.6deg)}70%{transform:rotate(.8deg)}100%{transform:rotate(0)}}
.bslot{position:absolute;top:11px;left:50%;width:38px;height:6px;margin-left:-19px;border-radius:4px;background:#030b10;box-shadow:inset 0 1px 2px rgba(0,0,0,.7)}
.btop{display:flex;align-items:center;gap:6px;width:100%;margin:6px 0 14px;font-size:11.5px;color:#71848d}.btop .bteam{margin-left:auto}
.bav{width:56px;height:56px;margin-bottom:12px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(var(--ac),.35),#0b2129 70%);box-shadow:0 0 0 2px rgba(var(--ac),.55),0 12px 30px -14px rgba(var(--ac),.7);color:#fff;font:600 18px Geist,Inter,sans-serif;letter-spacing:.02em}
.bd2 b{color:#fff;font-size:16.5px;font-weight:600}.brl{color:rgb(var(--ac));font-size:13.5px;margin-top:2px}
.blk{margin:10px 0 16px;color:#8b9fa9;font-size:13.5px;line-height:1.5;min-height:40px}
.bft{display:flex;justify-content:center;align-items:center;gap:6px;width:calc(100% + 36px);margin-top:auto;padding:10px 18px;border-top:1px solid var(--line);background:rgba(var(--ac),.05);font-size:13px;color:#8b9fa9}
html[data-theme=light] .bd2{background:#fff;border-color:rgba(10,50,60,.12)}html[data-theme=light] .bd2 b{color:#071319}html[data-theme=light] .blk,html[data-theme=light] .bft,html[data-theme=light] .btop{color:#51656f}
html[data-theme=light] .bslot{background:#f4f7f8;box-shadow:inset 0 1px 2px rgba(10,40,50,.25)}html[data-theme=light] .bav{background:radial-gradient(circle at 35% 30%,rgba(var(--ac),.25),#eef7f7 70%);color:#071319}
html[data-theme=light] .brl{filter:brightness(.6)}
@media (prefers-reduced-motion:reduce){.bd2:hover{animation:none}}
@container (max-width:900px){
.bdg{display:flex;flex-direction:column;gap:0;border-top:1px solid var(--line)}
.bd2{display:grid;grid-template-columns:44px 1fr auto;grid-template-areas:"av nm ct" "av rl ct" "av lk lk";column-gap:14px;align-items:center;text-align:left;padding:14px 2px;border:0;border-bottom:1px solid var(--line)!important;border-radius:0;background:none!important;overflow:visible}
.bd2::before,.bslot,.btop{display:none}.bd2:hover{animation:none}
.bav{grid-area:av;align-self:start;width:42px;height:42px;margin:2px 0 0;font-size:14px}
.bd2 b{grid-area:nm;font-size:16px}.brl{grid-area:rl;margin:0}
.blk{grid-area:lk;margin:4px 0 0;min-height:0;font-size:13px}
.bft{grid-area:ct;align-self:start;width:auto;margin:2px 0 0;padding:0;border:0;background:none;font-size:12.5px}}
.bswipe{display:none!important}
/* team cards */
.tgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.tcard{display:flex;flex-direction:column;gap:6px;padding:26px 22px;border-radius:16px;border:1px solid var(--line);background:#06131b}

.tcard .tr{color:#8b9fa9;font-size:14.5px;flex:1}.tcard .tc{font:500 12.5px 'Geist Mono',ui-monospace,monospace;color:#586d78}
/* blog cards */
.bgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.bcard{display:flex;flex-direction:column;gap:12px;padding:26px;border-radius:16px;border:1px solid var(--line);background:#06131b;color:#e8f1f4}
.bcard:hover{color:#e8f1f4;background:#071a23}
.pdate{display:inline-flex;align-self:flex-start;align-items:center;gap:7px;padding:5px 10px;border-radius:8px;background:rgba(95,227,207,.09);border:1px solid rgba(95,227,207,.22);color:#9ff5e8!important;font:500 13px Geist,Inter,sans-serif!important}
html[data-theme=light] .pdate{background:rgba(11,143,138,.08);border-color:rgba(11,143,138,.25);color:#06625e!important}
.bcard .bt{font:600 20px/1.3 Geist,Inter,sans-serif;letter-spacing:-.01em;color:#fff}
.bcard .be{color:#8b9fa9;font-size:15px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.bcard .bf{margin-top:auto;padding-top:14px;border-top:1px solid var(--line);display:flex;justify-content:space-between;font-size:13.5px;color:#8b9fa9}.bcard .bf span:last-child{color:#5fe3cf;font-weight:500}
.bfeat{grid-column:1/-1;padding:38px}.bfeat .bt{font-size:34px;letter-spacing:-.03em}.bfeat .be{font-size:17px;-webkit-line-clamp:2;max-width:760px}
/* contact */
.mcard{display:flex;gap:14px;align-items:flex-start;padding:16px 18px;border-radius:14px;border:1px solid var(--line);background:#06131b}
.mcard b{display:block;color:#fff;font-weight:500}.mcard div{color:#8b9fa9;font-size:14.5px}
.fpanel{padding:34px;border-radius:20px;border:1px solid rgba(140,200,220,.16);background:linear-gradient(180deg,#071822,#05121a);box-shadow:0 40px 90px -30px rgba(0,0,0,.8)}
.ocard{position:relative;display:flex;flex-direction:column;gap:4px;padding:14px 16px;border-radius:12px;border:1px solid #1d3542;cursor:pointer;transition:border-color .2s,background .2s}
.ocard input{position:absolute;opacity:0;width:1px;height:1px}
.ocard b{display:flex;align-items:center;gap:8px;color:#e8f1f4;font-weight:500;font-size:15px}.ocard span{color:#8b9fa9;font-size:13px}
.ocard:has(input:checked){border-color:#19aeb8;background:#0a2a33;box-shadow:inset 0 0 0 1px rgba(95,227,207,.25)}
.ocard:has(input:focus-visible){outline:2px solid #5fe3cf;outline-offset:2px}
.flab{display:block;color:#c9d6dc;font-size:14px}
.okck path{stroke-dasharray:1;stroke-dashoffset:1;animation:draw2r .7s cubic-bezier(.4,0,.2,1) .2s forwards}.okck circle{stroke-dasharray:1;stroke-dashoffset:1;animation:draw2r .6s ease forwards}@keyframes draw2r{to{stroke-dashoffset:0}}
@container (max-width:900px){.sub{flex-direction:column}.fcols>div:last-child{grid-column:1/-1}.ogrid,.ogrid2{grid-template-columns:1fr!important}.tgrid{grid-template-columns:1fr 1fr}.bgrid{grid-template-columns:1fr}.bfeat{padding:26px}.bfeat .bt{font-size:24px}.fpanel{padding:22px}}
@container (max-width:900px){.pgh{padding:48px 20px 0}.pgh h1{font-size:40px}.svl,.kl,.steps3{grid-template-columns:1fr}.fcols{grid-template-columns:1fr 1fr;gap:28px}.wrap{padding:48px 20px 88px}.ptitle{font-size:38px}.pitem{flex-direction:column;gap:6px}.pitem time{flex:none}.prose{font-size:17px}.ann .in{padding:9px 20px}}
"""
LT = 'html[data-theme=light]'
ISL = ':is(.chat,.glass,.cbox,.con .panel,.solo .panel)'
INL = [('color', '#8b9fa9', '#51656f'), ('color', '#586d78', '#71848d'), ('color', '#e8f1f4', '#0d1b21'), ('color', '#fff', '#071319'), ('color', '#5fe3cf', '#0b8f8a'),
       ('color', '#c9d6dc', '#2c3f48'), ('color', '#9ff5e8', '#0a7f7a'), ('color', '#ffb3b5', '#b3262c'), ('color', '#f4b24a', '#9a6100'), ('color', '#ff8a8d', '#b3262c'),
       ('border-bottom', '1px solid rgba(140,200,220,.07)', '1px solid rgba(10,50,60,.1)'), ('border', '1px solid rgba(140,200,220,.08)', '1px solid rgba(10,50,60,.1)'),
       ('border', '1px solid rgba(140,200,220,.09)', '1px solid rgba(10,50,60,.1)'), ('border', '1px solid rgba(140,200,220,.2)', '1px solid rgba(10,50,60,.18)'),
       ('background', 'rgba(255,255,255,.02)', 'rgba(10,50,60,.03)'), ('background', '#06131b', '#ffffff'), ('background', '#071b24', '#f0faf9'), ('background', '#051018', '#ffffff'),
       ('background', '#0c2731', '#e4f4f3'), ('background', '#0b2a33', '#e4f4f3'), ('background', '#061620', '#ffffff')]
light = [f"{LT} .pn{{background:#f4f7f8!important;color:#0d1b21!important;--line:rgba(10,50,60,.12)}}"]
for p, d, l in INL:
    light.append(f'{LT} .pn [style*="{p}: {d}"]:not({ISL} *):not({ISL}){{{p}:{l}!important}}')
light.append(LT + r""" {color-scheme:light;scrollbar-color:#c3d4d9 #f4f7f8}
html[data-theme=light] ::-webkit-scrollbar-track{background:#f4f7f8}html[data-theme=light] ::-webkit-scrollbar-thumb{background:#c3d4d9;border-color:#f4f7f8}
html[data-theme=light] body{background:#f4f7f8}
html[data-theme=light] .pn a{color:#0b8f8a}html[data-theme=light] .pn a:hover{color:#06625e}
html[data-theme=light] .pn a:not(.b):not(.qc):not(.row):not(.pitem):not(.lg):not(.tab):not(.svc):not(.bcard),html[data-theme=light] :is(.tab .tt,.tn,.gt,.svc .st,.bcard .bt,.acc .ico+div>div:first-child){background-image:linear-gradient(#0b8f8a,#0b8f8a)}
html[data-theme=light] .hd{background:#f4f7f8}
html[data-theme=light] .pn .nl{color:#51656f}html[data-theme=light] .pn .nl:hover,html[data-theme=light] .pn .nl.now{color:#071319}
html[data-theme=light] .pn .lg{color:#071319!important}
html[data-theme=light] .b2{border-color:rgba(10,50,60,.2);color:#0d1b21!important;background:#fff}html[data-theme=light] .b2:hover{border-color:#19aeb8}
html[data-theme=light] .pn .b1{color:#021015!important}
html[data-theme=light] .panel:not(.con .panel):not(.solo .panel){background:#fff;border-color:rgba(10,50,60,.12);box-shadow:0 24px 60px -36px rgba(10,40,50,.35)}
html[data-theme=light] .pn .qc{background:#fff;color:#0d1b21}
html[data-theme=light] .tab:hover{background:rgba(10,50,60,.04)}html[data-theme=light] .tab .tt,html[data-theme=light] .tab .td{color:#51656f}
html[data-theme=light] .con label.tab{border-color:transparent}
""" + ''.join(f"html[data-theme=light] .con:has(#s{i}:checked) label[for=s{i}]{{background:#fff;border-color:rgba(11,143,138,.35)}}html[data-theme=light] .con:has(#s{i}:checked) label[for=s{i}] .tt{{color:#071319}}" for i in range(1, 7)) + r"""
html[data-theme=light] .con:not(:has(.sr:checked)) label[for=s1]{background:#fff;border-color:rgba(11,143,138,.35)}html[data-theme=light] .con:not(:has(.sr:checked)) label[for=s1] .tt{color:#071319}
html[data-theme=light] .row:hover{background:rgba(10,50,60,.03)}
html[data-theme=light] .pn :is(.svc,.bcard,.tcard,.mcard,.kl li,.steps3 div){background:#fff;border-color:rgba(10,50,60,.12);color:#2c3f48}
html[data-theme=light] .pn .bcard:hover{background:#fff}
html[data-theme=light] .pn :is(.svc .st,.bcard .bt,.mcard b,.tstep .tn2,.pgh h1,.ptitle,.endbox b,.prose h2,.prose h3){color:#071319}
html[data-theme=light] .pn :is(.svc .sd,.bcard .be,.tcard .tr,.mcard div,.pgh p.lead,.crumb,.crumb a,.tstep .tx,.endbox span,.fcols ul a){color:#51656f}
html[data-theme=light] .pn :is(.bcard time,.tcard .tc,.fcols h3,.meta,.toc b){color:#71848d}
html[data-theme=light] .pn :is(.svc .spr,.tstep .tm,.steps3 div::before,.bcard .bf span:last-child){color:#0b8f8a}

html[data-theme=light] .sico{background:rgba(11,143,138,.08);border-color:rgba(11,143,138,.25);color:#0b8f8a}
html[data-theme=light] .ico{background:rgba(11,143,138,.08);border-color:rgba(11,143,138,.25);color:#0b8f8a}
html[data-theme=light] .tstep::before{background:#f4f7f8;border-color:#0b8f8a}
html[data-theme=light] .fpanel{background:#fff;border-color:rgba(10,50,60,.14);box-shadow:0 30px 70px -40px rgba(10,40,50,.4)}
html[data-theme=light] .ocard{border-color:#cfdde2}html[data-theme=light] .ocard b{color:#0d1b21}html[data-theme=light] .ocard span{color:#51656f}html[data-theme=light] .ocard:has(input:checked){background:#e9f7f6;border-color:#19aeb8}
html[data-theme=light] .flab{color:#2c3f48}
html[data-theme=light] :is(.chat,.glass,.cbox,.con .panel,.solo .panel){color:#e8f1f4}
html[data-theme=light] .pc li{color:#2c3f48}html[data-theme=light] .pc li.off{color:#9aabb3}
html[data-theme=light] .cbox{box-shadow:0 30px 70px -40px rgba(10,40,50,.5)}
html[data-theme=light] .inp{background:#f7fafb;border-color:#cfdde2;color:#0d1b21}
html[data-theme=light] .ann{background:#e6f1f2;color:#2c3f48}
html[data-theme=light] .prose{color:#2c3f48}html[data-theme=light] .pn .prose a{color:#0b8f8a}html[data-theme=light] .prose code{background:#e6f1f2;color:#06625e}html[data-theme=light] .prose pre{background:#fff}html[data-theme=light] .prose blockquote{color:#0d1b21}
html[data-theme=light] .toc,html[data-theme=light] .endbox{background:#fff}html[data-theme=light] .toc a{color:#2c3f48}
html[data-theme=light] .pager .page-numbers{color:#2c3f48}
html[data-theme=light] .fok{color:#06625e}html[data-theme=light] .ferr{color:#b3262c}
html[data-theme=light] .mnav ul a{color:#0d1b21}
html[data-theme=light] .ptx{color:#51656f}
html[data-theme=light] .bd{background:rgba(10,50,60,.03)}
html.tt-run *,html.tt-run *::before{transition:background-color .35s ease,color .35s ease,border-color .35s ease!important}
""")
W('assets/css/main.css', ff + G.CSS + EXTRA + '\n/* light mode */\n' + '\n'.join(light))
W('style.css', f"""/*
Theme Name: Pixel Nooks
Theme URI: https://pixelnooks.com/
Author: Pixel Nooks
Description: Pixel Nooks 4: new dark security design with live globe, service console and blog, on top of the 3.5 back end (Dashboard pages for services, pricing, team, messages, subscribers, SEO and maintenance; same URLs).
Version: {VER}
Requires at least: 6.0
Requires PHP: 7.4
Text Domain: pixelnooks
*/""")

# ---------------- header / footer ----------------
hd = G.header()
hd = re.sub(r'<nav class="desk"[^>]*>.*?</nav>', '<nav class="desk" aria-label="Primary"><?php pn_menu(); ?></nav>', hd, flags=re.S)
hd = hd.replace('<a class="nl desk" href="Contact.dc.html">Contact</a>', '<a class="nl desk" href="Contact.dc.html">Contact</a><button class="tgl theme-toggle" type="button" aria-label="Switch light or dark mode"><svg class="su" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="mo" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/></svg></button>')
hd = hd.replace('<button class="mob" type="button" aria-label="Open menu"', '<button class="mob pn-mt" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="pn-mnav"')
hd = hd.replace('</div></header>', '</div>\n<div class="mnav" id="pn-mnav"><?php pn_menu(); ?><ul><li><a href="Contact.dc.html">Contact</a></li></ul><a class="b b1" href="Contact.dc.html">Free check</a></div></header>')
W('header.php', """<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="skip" href="#main">Skip to content</a>
<div class="pn" style="width: 100%; background: #030b10; color: #e8f1f4; font: 400 16px/1.65 Geist, Inter, sans-serif; overflow-x: clip">
<div class="bgw" aria-hidden="true"><canvas id="pn-bg"></canvas></div>
<div class="ct">
<?php pn_announcement(); ?>
""" + L(hd) + '\n<main id="main">')
FOOT = """</main>
<footer style="border-top: 1px solid var(--line)"><div class="px" style="max-width: 1240px; margin: 0 auto; padding: 56px 40px 40px; box-sizing: border-box">
<div class="fcols">
<div><a class="lg" href="<?php echo esc_url( pn_url( 'home' ) ); ?>" style="display: inline-flex; align-items: center; gap: 10px; color: #fff; font: 600 17px Geist, Inter, sans-serif"><img src="<?php echo esc_url( pn_asset( 'img/pn-mark.png' ) ); ?>" alt="" width="24" height="24">Pixel Nooks</a>
<p style="margin: 14px 0 0; max-width: 260px; color: #8b9fa9; font-size: 14.5px">Servers and WordPress sites looked after, fixed and explained in plain words.</p>
<?php $pn_soc = function_exists( 'pixelnooks_get_social_links' ) ? pixelnooks_get_social_links() : array(); if ( $pn_soc ) : ?><p style="margin: 16px 0 0; display: flex; gap: 16px; flex-wrap: wrap; font-size: 14px"><?php foreach ( $pn_soc as $k => $u ) : ?><a href="<?php echo esc_url( $u ); ?>" rel="noopener" target="_blank" style="color: #8b9fa9"><?php echo esc_html( ucfirst( $k ) ); ?></a><?php endforeach; ?></p><?php endif; ?></div>
<div><h3>Services</h3><ul><?php foreach ( pn_services_ordered() as $pn_slug => $pn_s ) : ?><li><a href="<?php echo esc_url( pn_url( 'service', $pn_slug ) ); ?>"><?php echo esc_html( $pn_s['title'] ); ?></a></li><?php endforeach; ?></ul></div>
<div><h3>Company</h3><ul><li><a href="<?php echo esc_url( pn_url( 'about' ) ); ?>">About</a></li><li><a href="<?php echo esc_url( pn_url( 'pricing' ) ); ?>">Pricing</a></li><li><a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>">Blog</a></li><li><a href="<?php echo esc_url( pn_url( 'contact' ) ); ?>">Contact</a></li><li><a href="<?php echo esc_url( get_privacy_policy_url() ? get_privacy_policy_url() : home_url( '/privacy-policy/' ) ); ?>">Privacy</a></li></ul></div>
<div><h3>The Monday guide</h3><p style="margin: 0; color: #8b9fa9; font-size: 14.5px">One short security guide a week, by email. No spam.</p>
<?php if ( isset( $_GET['subscribed'] ) ) : // phpcs:ignore ?><p class="<?php echo 'success' === $_GET['subscribed'] ? 'fok' : 'ferr'; // phpcs:ignore ?>" style="margin: 12px 0 0" role="status"><?php echo 'success' === $_GET['subscribed'] ? 'You are subscribed. See you on Monday.' : 'That email did not work. Please check it and try again.'; // phpcs:ignore ?></p><?php endif; ?>
<form class="sub" method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>"><input type="hidden" name="action" value="pixelnooks_subscribe_post"><input type="hidden" name="pixelnooks_nonce" value="<?php echo esc_attr( wp_create_nonce( 'pixelnooks_subscribe_form' ) ); ?>"><label class="screen-reader-text" for="pn-sub">Email</label><input class="inp" id="pn-sub" type="email" name="email" required placeholder="you@business.com" autocomplete="email"><button class="b b2" type="submit">Subscribe</button></form></div>
</div>
<div style="display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-top: 48px; padding-top: 24px; border-top: 1px solid var(--line); font-size: 13.5px; color: #586d78"><span>&copy; <?php echo esc_html( gmdate( 'Y' ) ); ?> Pixel Nooks</span><a href="mailto:support@pixelnooks.com" style="color: #8b9fa9">support@pixelnooks.com</a></div>
</div></footer>
</div>
</div>
<?php wp_footer(); ?>
</body>
</html>"""
W('footer.php', FOOT)

# ---------------- parts ----------------
def part(name, html): W('parts/' + name + '.php', html)
hero = G.hero.replace('FEEDSLOT', G.feed_static())
hero = hero.replace('<section class="px" style="position: relative; max-width: 1240px; margin: 0 auto; padding: 56px 40px 72px; box-sizing: border-box">', '<section class="px hero" style="position: relative; max-width: 1240px; margin: 0 auto; padding: 24px 40px 64px; box-sizing: border-box">', 1)
hero = hero.replace('class="globe" style="flex: 0 0 600px; position: relative; width: 600px; max-width: 100%; margin-right: -60px"', 'class="globe" style="flex: 0 0 560px; position: relative; width: 560px; max-width: 100%; margin: -36px -50px -36px 0"', 1)
assert 'padding: 24px 40px 64px' in hero and 'margin: -36px -50px -36px 0' in hero
qc = re.search(r'<a class="qc" href="#guides".*?</a>', hero, re.S).group(0)
qc2 = qc.replace('href="#guides"', 'href="<?php echo esc_url( $pn_latest ? get_permalink( $pn_latest ) : pn_url( \'blog\' ) ); ?>"')
qc2 = qc2.replace('New guide, 30 November', "<?php echo $pn_latest ? esc_html( 'New guide, ' . get_the_date( 'j F', $pn_latest ) ) : 'Guides'; ?>")
qc2 = re.sub(r'(font-weight: 500">)How to secure your WordPress login page(<svg)', r"\1<?php echo $pn_latest ? esc_html( wp_trim_words( get_the_title( $pn_latest ), 8, '' ) ) : 'Read the blog'; ?>\2", qc2)
assert qc2 != qc and 'How to secure' not in qc2
hero = hero.replace(qc, qc2)
_qi = hero.index('<div class="cols" style="display: flex; gap: 16px; margin-top: 56px">'); _qj = hero.index('</div>\n</section>', _qi)
QI = lambda d: '<span class="qki" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg></span>'
QA = lambda t: '<span class="qka">' + t + '<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></span>'
QK = ("""<div class="qks stg">
<a class="qk" href="<?php echo esc_url( $pn_latest ? get_permalink( $pn_latest ) : pn_url( 'blog' ) ); ?>">""" + QI('<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h6M8 11h6"/>') + """<span class="qkl"><?php echo $pn_latest ? esc_html( 'New guide, ' . get_the_date( 'j F', $pn_latest ) ) : 'Guides'; ?></span><b><?php echo $pn_latest ? esc_html( get_the_title( $pn_latest ) ) : 'Read our latest guide'; ?></b>""" + QA('Read post') + """</a>
<a class="qk" href="Contact.dc.html">""" + QI('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>') + """<span class="qkl">Free, no access needed</span><b>Get a first check of your website</b>""" + QA('Start the free check') + """</a>
<a class="qk qke" href="Contact.dc.html">""" + QI('<path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17h.01"/>') + """<span class="qkl">Emergency</span><b>Hacked or down? We reply to these first</b>""" + QA('Get help now') + """</a>
</div>""")
hero = hero[:_qi] + QK + hero[_qj + 6:]
part('hero', "<?php $pn_latest_q = get_posts( array( 'numberposts' => 1 ) ); $pn_latest = $pn_latest_q ? $pn_latest_q[0] : null; ?>\n" + L(hero))
_st = re.search(r'<span class="stamp".*?</span>', G.story, re.S).group(0)
RSV = '<span class="rsv"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle class="rg" cx="12" cy="12" r="10" pathLength="1"/><path class="rc" d="M7.5 12.5l3 3 6-6.5" pathLength="1"/></svg><span class="rt">Resolved in 9 minutes</span></span>'
part('story', L(G.story))
# services console, data driven labels
lab0 = re.search(r'<label class="tab" for="s1">.*?</label>', G.labels, re.S).group(0)
lab_php = """<?php $pn_i = 0; foreach ( pn_services_ordered() as $pn_slug => $pn_s ) : $pn_i++; ?><label class="tab" for="s<?php echo (int) $pn_i; ?>"><div style="display: flex; justify-content: space-between; gap: 12px; align-items: baseline"><span class="tt"><?php echo esc_html( $pn_s['title'] ); ?></span><?php if ( pn_price( $pn_s ) ) : ?><span class="tp2" style="font-family: 'Geist Mono', ui-monospace, monospace; font-size: 12.5px; color: #586d78; white-space: nowrap">from <?php echo esc_html( pn_price( $pn_s ) ); ?>/mo</span><?php endif; ?></div><div class="td"><?php echo esc_html( $pn_s['summary'] ); ?> <a href="<?php echo esc_url( pn_url( 'service', $pn_slug ) ); ?>" style="white-space: nowrap">Details</a></div><span class="prog"><i></i></span></label><?php endforeach; ?>"""
assert G.services.count(G.labels) == 1
svc_sec = G.services.replace(G.labels, lab_php)
part('services', L(svc_sec))
ACC = G.access.replace('class="px sv"', 'class="px sv acc"', 1)
_i = ACC.index('<div class="panel rv"'); _j = ACC.index('</div>\n</div>\n<div style="flex: 1 1 460px', _i) + 6
USERS = """<div class="panel rv upanel" role="img" aria-label="Example: you add a separate support account for us, and remove it when the job is done">
<div class="uhd"><span>Who can log in to your site</span><span class="ulive"><span class="dot"></span>Live</span></div>
<div class="urow"><span class="uav">Y</span><span class="unm"><b>You</b><span>Owner</span></span><span class="urole">Administrator</span></div>
<div class="urow"><span class="uav">E</span><span class="unm"><b>Your editor</b><span>Writes the blog</span></span><span class="urole">Editor</span></div>
<div class="urow uus"><span class="uav us">PN</span><span class="unm"><b>Pixel Nooks support</b><span class="ust"><span class="s1">Added by you for this job</span><span class="s2">Job done, removing access</span></span></span><span class="urole">Administrator</span><span class="ubtn">Remove</span></div>
<div class="ufoot"><span class="ukey"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/></svg></span>Your password never leaves you. Our account is removed when the job ends.</div>
</div>"""
ACC = ACC[:_i] + USERS + ACC[_j:]
part('access', L(ACC))
# plans, data driven
plans_php = """<section id="plans" class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 140px 40px 0; box-sizing: border-box">
<?php $pn_pr = pn_pricing(); $pn_max = 1; foreach ( $pn_pr['tiers'] as $pn_t ) { $pn_max = max( $pn_max, count( $pn_t['features'] ) ); } ?>
<div style="margin-bottom: 44px">
<?php if ( ! empty( $pn_plans_h1 ) ) : ?><h1 class="h2" style="margin: 0; font: 700 64px/1.02 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Pricing</h1><?php else : ?>""" + G.h2('Pricing') + """<?php endif; ?>
<p style="margin: 14px 0 0; color: #8b9fa9; font-size: 17px"><?php echo esc_html( $pn_pr['page_subtitle'] ); ?></p>
</div>
<div class="cols" style="display: flex; gap: 18px; align-items: stretch">
<?php foreach ( $pn_pr['tiers'] as $pn_k => $pn_t ) : $pn_hi = ! empty( $pn_t['highlight'] ); $pn_n = count( $pn_t['features'] ); ?>
<div class="pc" style="flex: 1 1 0; min-width: 0<?php echo $pn_hi ? '; background: linear-gradient(180deg, #5fe3cf, rgba(25,174,184,.25))' : ''; ?>">
<div style="height: 100%; box-sizing: border-box; padding: 30px; border-radius: 13px; background: <?php echo $pn_hi ? '#071b24' : '#06131b'; ?>; display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; justify-content: space-between; align-items: center"><span style="font: 600 18px Geist, Inter, sans-serif; color: #fff"><?php echo esc_html( $pn_t['name'] ); ?></span><?php if ( $pn_hi ) : ?><span style="font-size: 12.5px; padding: 3px 10px; border-radius: 999px; background: rgba(95,227,207,.12); color: #9ff5e8">Recommended</span><?php endif; ?></div>
<div><div style="display: flex; align-items: baseline; gap: 6px"><span style="font: 600 52px/1 Geist, Inter, sans-serif; letter-spacing: -0.04em; color: #fff"><?php echo esc_html( pn_money( $pn_t['price'] ) ); ?></span><span style="color: #8b9fa9"><?php echo esc_html( str_replace( '/mo', '/month', $pn_t['period'] ) ); ?></span></div><div style="margin-top: 8px; color: #8b9fa9; font-size: 14.5px"><?php echo esc_html( $pn_t['tagline'] ); ?></div></div>
<div><div style="display: flex; justify-content: space-between; margin-bottom: 8px; font-size: 13px; color: #8b9fa9"><span>What's included</span><span style="color: #e8f1f4"><?php echo (int) $pn_n; ?> items</span></div><div style="display: flex; gap: 4px"><?php for ( $pn_j = 0; $pn_j < $pn_max; $pn_j++ ) : ?><span class="<?php echo $pn_j < $pn_n ? 'seg' : ''; ?>" style="flex: 1; height: 4px; border-radius: 2px; background: <?php echo $pn_j < $pn_n ? '#5fe3cf; box-shadow: 0 0 8px rgba(95,227,207,.5)' : 'rgba(140,200,220,.1)'; ?>"></span><?php endfor; ?></div></div>
<ul><?php foreach ( $pn_t['features'] as $pn_f ) : ?><li><i>""" + G.check + """</i><span><?php echo esc_html( $pn_f ); ?></span></li><?php endforeach; ?></ul>
<a class="b <?php echo $pn_hi ? 'b1' : 'b2'; ?>" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>" style="margin-top: auto"><?php echo esc_html( $pn_t['cta_text'] ); ?></a>
</div></div>
<?php endforeach; ?>
</div>
<div class="panel cols" style="display: flex; align-items: center; gap: 24px; margin-top: 18px; padding: 24px 28px">
<div style="flex: 1 1 auto"><div style="color: #fff; font-weight: 500; font-size: 17px">Need a one-off fix instead?</div><div style="color: #8b9fa9; margin-top: 4px">We quote a fixed price first. If we can't fix the problem, you don't pay.</div></div>
<a class="b b2" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>" style="flex: 0 0 auto">Describe the problem</a>
</div>
</section>"""
part('plans', plans_php)
team_php = """<section id="team" class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box">
<div class="cols" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px; margin-bottom: 44px">
<h2 class="h2" style="margin: 0; max-width: 560px; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Who you're dealing with</h2>
<div style="max-width: 440px"><p style="margin: 0 0 12px; color: #8b9fa9; font-size: 17px">Pixel Nooks is new, and we would rather say so than pretend otherwise. We take on a small number of clients so that each site gets real attention from a person, not just a script.</p><p style="margin: 0; color: #8b9fa9; font-size: 17px">If something we do causes a problem, fixing it is on us.</p></div>
</div>
<div class="bdg stg"><?php foreach ( pixelnooks_get_team() as $pn_m ) : ?><div class="bd2"><span class="bslot" aria-hidden="true"></span>
<div class="btop"><img src="<?php echo esc_url( pn_asset( 'img/pn-mark.png' ) ); ?>" alt="" width="14" height="14"><span>Pixel Nooks</span><span class="bteam">Support team</span></div>
<span class="bav"><?php echo esc_html( $pn_m['initials'] ?? '' ); ?></span>
<b><?php echo esc_html( $pn_m['name'] ?? '' ); ?></b><span class="brl"><?php echo esc_html( pn_role( $pn_m['role'] ?? '' ) ); ?></span>
<span class="blk"><?php echo esc_html( pn_looks_after( $pn_m['role'] ?? '' ) ); ?></span>
<div class="bft"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg><?php echo esc_html( $pn_m['country'] ?? '' ); ?></div>
</div><?php endforeach; ?></div>
<?php if ( count( pixelnooks_get_team() ) > 1 ) : ?><p class="bswipe">Swipe to see the whole team</p><?php endif; ?>
</section>"""
part('team', L(team_php))
gd = """<section id="guides" class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 140px 40px 0; box-sizing: border-box">
<div class="cols" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px; margin-bottom: 40px">
<div>""" + G.h2('A new guide every Monday') + """<p style="margin: 16px 0 0; color: #8b9fa9; font-size: 17px"><?php echo esc_html( pn_year_count() ); ?> published this year, written for business owners rather than engineers.</p></div>
<a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="font-weight: 500; white-space: nowrap">Read the blog</a>
</div>
<div class="bgrid stg"><?php $pn_q = new WP_Query( array( 'posts_per_page' => 3, 'ignore_sticky_posts' => true, 'no_found_rows' => true ) ); while ( $pn_q->have_posts() ) : $pn_q->the_post(); pn_bcard(); endwhile; wp_reset_postdata(); ?></div>
</section>"""
part('blog', L(gd))
part('faq', L(G.faq))
part('cta', L(G.cta))

BAND = """<section class="px" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 140px; box-sizing: border-box"><div class="band"><div><b><?php echo esc_html( $pn_band_t ?? 'Not sure where to start?' ); ?></b><span><?php echo esc_html( $pn_band_s ?? 'Ask for a free first check. We look from the outside and tell you the three things to fix first.' ); ?></span></div><div style="display: flex; gap: 10px; flex-wrap: wrap"><a class="b b1" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>">Get a free first check</a><a class="b b2" href="<?php echo esc_url( pn_url( 'pricing' ) ); ?>">See pricing</a></div></div></section>"""
part('band', BAND)
# ---------------- templates ----------------
W('front-page.php', "<?php get_header(); foreach ( array( 'hero', 'story', 'services', 'access', 'blog', 'faq', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();")
W('templates/services.php', """<?php get_header(); ?>
<section class="pgh"><div class="crumb"><a href="<?php echo esc_url( pn_url( 'home' ) ); ?>">Home</a> / Services</div><h1>Services</h1><p class="lead">Six things we look after for servers and WordPress sites. Take one on its own or put them together in a monthly plan.</p></section>
<section class="px" style="max-width: 1240px; margin: 0 auto; padding: 56px 40px 0; box-sizing: border-box"><div class="svl stg">
<?php foreach ( pn_services_ordered() as $pn_slug => $pn_s ) : ?><a class="svc bx" href="<?php echo esc_url( pn_url( 'service', $pn_slug ) ); ?>"><span class="bxh"><?php echo pn_icon( $pn_slug ); // phpcs:ignore ?><?php if ( pn_price( $pn_s ) ) : ?><span class="bpill">from <?php echo esc_html( pn_price( $pn_s ) ); ?>/mo</span><?php endif; ?></span><span><span class="st"><?php echo esc_html( $pn_s['title'] ); ?></span></span><span class="sd"><?php echo esc_html( $pn_s['summary'] ); ?></span><span class="bxa">View service<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></span></a><?php endforeach; ?>
</div></section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box">
<h2 class="h2" style="margin: 0 0 12px; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">How working with us goes</h2>
<p style="margin: 0 0 40px; max-width: 560px; color: #8b9fa9; font-size: 17px">The same four steps for every service, whether it is a one-off fix or a monthly plan.</p>
<div class="proc stg"><div class="pstep bx"><span>1</span><b>Free first check</b><p>We look at your site from the outside and send you the three things we would fix first.</p></div><div class="pstep bx"><span>2</span><b>Access on your terms</b><p>You create a separate account for us. Your own password never leaves you.</p></div><div class="pstep bx"><span>3</span><b>We fix and watch</b><p>A backup first, then the work. Monitoring starts the same day on monthly plans.</p></div><div class="pstep bx"><span>4</span><b>A plain report</b><p>What we found, what we did, and what to watch, in words you don't need to look up.</p></div></div>
</section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 64px; align-items: flex-start">
<div style="flex: 0 1 420px; min-width: 0"><h2 class="h2" style="margin: 0; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Not sure which one you need?</h2><p style="margin: 18px 0 0; color: #8b9fa9; font-size: 17px">Pick what sounds like your site. We'll point you to the right service.</p></div>
<div class="finder" style="flex: 1 1 560px; min-width: 0">
<?php $pn_fx = array( array( 'My site was hacked or shows a warning', 'malware-ddos-protection' ), array( 'My site is slow', 'server-optimization' ), array( 'Email, DNS or SSL is not working', 'hosting-support' ), array( 'I want problems caught before they start', 'security-monitoring' ), array( 'I am afraid of losing everything', 'backup-recovery' ), array( 'My server needs someone to look after it', 'server-management' ) ); $pn_all = pn_services_ordered(); ?>
<div class="fopts"><?php foreach ( $pn_fx as $pn_k => $pn_f ) : ?><label class="fopt"><input type="radio" name="pn_find" value="<?php echo (int) $pn_k; ?>"<?php echo 0 === $pn_k ? ' checked' : ''; ?>><?php echo esc_html( $pn_f[0] ); ?></label><?php endforeach; ?></div>
<div class="fres"><?php foreach ( $pn_fx as $pn_k => $pn_f ) : $pn_s = $pn_all[ $pn_f[1] ]; ?><div class="fr bx fr<?php echo (int) $pn_k; ?>"><?php echo pn_icon( $pn_f[1] ); // phpcs:ignore ?><div style="flex: 1; min-width: 0"><span style="color: #8b9fa9; font-size: 13.5px">We suggest</span><b><?php echo esc_html( $pn_s['title'] ); ?></b><p><?php echo esc_html( $pn_s['summary'] ); ?></p></div><a class="b b1" href="<?php echo esc_url( pn_url( 'service', $pn_f[1] ) ); ?>">See this service</a></div><?php endforeach; ?></div>
</div></div></section>
<?php get_template_part( 'parts/band' ); get_footer();""")
W('templates/pricing.php', """<?php get_header(); $pn_plans_h1 = true; set_query_var( 'pn_plans_h1', true ); ?>
<?php include locate_template( 'parts/plans.php' ); $pn_pr = pn_pricing(); if ( ! empty( $pn_pr['show_per_service'] ) ) : ?>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 80px">
<div style="flex: 0 1 460px; min-width: 0"><h2 class="h2" style="margin: 0; font: 700 48px/1.04 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff"><?php echo esc_html( $pn_pr['per_service_title'] ); ?></h2><p style="margin: 20px 0 0; color: #8b9fa9; font-size: 17px"><?php echo esc_html( $pn_pr['per_service_subtitle'] ); ?></p></div>
<div class="psg stg" style="flex: 1 1 560px; min-width: 0"><?php foreach ( pn_services_ordered() as $pn_slug => $pn_s ) : ?><a class="psc bx" href="<?php echo esc_url( pn_url( 'service', $pn_slug ) ); ?>"><span class="bxh"><?php echo pn_icon( $pn_slug ); // phpcs:ignore ?><span class="bpill"><?php echo pn_price( $pn_s ) ? esc_html( 'from ' . pn_price( $pn_s ) . '/mo' ) : 'Ask for a quote'; ?></span></span><span class="st"><?php echo esc_html( $pn_s['title'] ); ?></span><span class="bxa">View service<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></span></a><?php endforeach; ?></div>
</div></section>
<?php endif; ?>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 80px">
<div style="flex: 0 1 460px; min-width: 0"><h2 class="h2" style="margin: 0; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Questions about paying</h2></div>
<div style="flex: 1 1 560px; min-width: 0; border-top: 1px solid var(--line)">
<?php foreach ( array( array( 'Can I cancel any time?', 'Yes. Plans run month to month with no contract. Cancel before your next billing date and you will not be charged again.' ), array( 'Can I change plans later?', 'Yes. You can move up or down at the start of any month.' ), array( 'What counts as a one-off fix?', 'A single problem with a clear end, like removing malware or fixing an SSL error. We quote a fixed price before we start, and if we cannot fix it, you do not pay.' ), array( 'Is the first check really free?', 'Yes. We look at your site from the outside and send you what we find. There is no obligation.' ), array( 'How do I pay?', '[Your payment methods]. You get an invoice for every payment.' ) ) as $pn_q ) : ?><details style="border-bottom: 1px solid var(--line)"><summary style="display: flex; justify-content: space-between; gap: 16px; padding: 22px 4px; font: 500 18px Geist, Inter, sans-serif; color: #fff"><?php echo esc_html( $pn_q[0] ); ?><span class="pl" aria-hidden="true" style="color: #5fe3cf; font-size: 22px; line-height: 1">+</span></summary><p style="margin: 0; padding: 0 4px 22px; color: #8b9fa9"><?php echo esc_html( $pn_q[1] ); ?></p></details><?php endforeach; ?>
</div></div></section>
<?php $pn_band_t = 'Still deciding?'; $pn_band_s = 'Start with the free first check. You will know what your site needs before you pay anything.'; include locate_template( 'parts/band.php' ); get_footer();""")
W('templates/about.php', """<?php get_header(); ?>
<section class="pgh"><div class="crumb"><a href="<?php echo esc_url( pn_url( 'home' ) ); ?>">Home</a> / About</div><h1>About Pixel Nooks</h1><p class="lead">A small team that looks after business websites as if they were our own.</p></section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 96px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 72px">
<div style="flex: 0 1 460px; min-width: 0"><h2 class="h2" style="margin: 0; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Why Pixel Nooks exists</h2></div>
<div style="flex: 1 1 560px; min-width: 0; color: #8b9fa9; font-size: 18px"><p style="margin: 0 0 18px">Most small businesses run on a website that nobody is really watching. A plugin goes out of date, a login page gets hammered at night, a backup quietly stops working, and nobody notices until the site is down.</p><p style="margin: 0">We started Pixel Nooks to be the people who notice first. We look after servers and WordPress sites, fix what breaks, and explain what we did in plain words, so you can get on with running your business.</p></div>
</div></section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box">
<h2 class="h2" style="margin: 0 0 32px; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">How we look after you</h2>
<div class="vgrid stg">
<div class="vcard"><?php echo pn_icon( 'security-monitoring' ); // phpcs:ignore ?><b>We watch, so you don't have to</b><p>Alerts reach us first, day or night. You hear from us when something matters, not every time a bot knocks.</p></div>
<div class="vcard"><?php echo pn_icon( 'hosting-support' ); // phpcs:ignore ?><b>Plain words, every time</b><p>Every fix comes with a short note: what happened, what we did, and what to watch. No jargon you have to look up.</p></div>
<div class="vcard"><?php echo pn_icon( 'backup-recovery' ); // phpcs:ignore ?><b>A backup before every change</b><p>If anything we touch goes wrong, we can put your site back the way it was. Fixing what we caused is on us.</p></div>
<div class="vcard"><?php echo pn_icon( 'malware-ddos-protection' ); // phpcs:ignore ?><b>Your keys stay yours</b><p>We never ask for your password. You create a separate account for us and remove it whenever you like.</p></div>
</div></section>
<?php get_template_part( 'parts/team' ); ?>
<?php $pn_band_t = 'Want to talk to us?'; $pn_band_s = 'Tell us about your site. A real person from the team will reply.'; include locate_template( 'parts/band.php' ); get_footer();""")
# single service
panels = {'security-monitoring': G.p1, 'malware-ddos-protection': G.p2, 'backup-recovery': G.p3, 'server-management': G.p4, 'hosting-support': G.p5, 'server-optimization': G.p6}
pan_php = '<?php switch ( $pn_slug ) : ' + ' '.join(f"case '{k}' : ?>{v}<?php break; " for k, v in panels.items()) + 'endswitch; ?>'
W('templates/service.php', """<?php
$pn_slug = get_query_var( 'pixelnooks_service' ); $pn_all = pixelnooks_services(); $pn_s = $pn_all[ $pn_slug ];
get_header(); ?>
<section class="pgh"><div class="cols" style="display: flex; gap: 56px; align-items: center">
<div style="flex: 1 1 480px; min-width: 0"><div class="crumb"><a href="<?php echo esc_url( pn_url( 'services' ) ); ?>">Services</a> / <?php echo esc_html( $pn_s['title'] ); ?></div>
<div style="margin-top: 22px"><?php echo pn_icon( $pn_slug ); // phpcs:ignore ?></div><h1><?php echo esc_html( $pn_s['title'] ); ?></h1><p class="lead"><?php echo esc_html( $pn_s['summary'] ); ?></p>
<?php if ( pn_price( $pn_s ) ) : ?><p style="margin: 22px 0 0; color: #c9d6dc">From <span style="font: 600 30px Geist, Inter, sans-serif; color: #fff"><?php echo esc_html( pn_price( $pn_s ) ); ?></span> a month. No contract.</p><?php endif; ?>
<div style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 30px"><a class="b b1" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>">Get a free first check</a><a class="b b2" href="<?php echo esc_url( pn_url( 'pricing' ) ); ?>">Compare plans</a></div></div>
<div class="solo" style="flex: 1 1 520px; min-width: 0"><div class="panel" style="padding: 26px 28px; box-sizing: border-box">
<div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 22px; padding-bottom: 16px; border-bottom: 1px solid var(--line); font-family: 'Geist Mono', ui-monospace, monospace; font-size: 12.5px; color: #586d78"><span>pixelnooks / your-site</span><span style="display: inline-flex; align-items: center; gap: 8px; color: #5fe3cf"><span class="dot"></span>running</span></div>
""" + pan_php + """</div><p style="margin: 12px 0 0; text-align: center; color: #586d78; font-size: 13px">An example of this service at work.</p></div>
</div></section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 64px">
<div style="flex: 1 1 0; min-width: 0"><h2 class="h2" style="margin: 0 0 24px; font: 700 36px/1.1 Geist, Inter, sans-serif; letter-spacing: -0.04em; color: #fff">What we do</h2><ul class="kl stg" style="grid-template-columns: 1fr"><?php foreach ( $pn_s['details'] as $pn_d ) : ?><li><i>""" + G.check + """</i><span><?php echo esc_html( $pn_d ); ?></span></li><?php endforeach; ?></ul></div>
<div style="flex: 1 1 0; min-width: 0"><h2 class="h2" style="margin: 0 0 24px; font: 700 36px/1.1 Geist, Inter, sans-serif; letter-spacing: -0.04em; color: #fff">What you get</h2><ul class="kl stg" style="grid-template-columns: 1fr"><?php foreach ( $pn_s['outcomes'] as $pn_d ) : ?><li><i>""" + G.check + """</i><span><?php echo esc_html( $pn_d ); ?></span></li><?php endforeach; ?></ul></div>
</div></section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><h2 class="h2" style="margin: 0 0 28px; font: 700 36px/1.1 Geist, Inter, sans-serif; letter-spacing: -0.04em; color: #fff">How it works</h2>
<div class="steps3 stg"><?php foreach ( $pn_s['process'] as $pn_d ) : ?><div><?php echo esc_html( $pn_d ); ?></div><?php endforeach; ?></div></section>
<?php $pn_band_t = 'Want this for your site?'; $pn_band_s = 'Start with a free first check. We will tell you what your site needs first.'; include locate_template( 'parts/band.php' ); get_footer();""")
# contact (new design, posts to the 3.5 handler so messages land in Pixel Nooks > Contact Messages)
ico = lambda d: '<span class="sico" aria-hidden="true" style="width: 40px; height: 40px; flex: 0 0 40px"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg></span>'
contact_php = """<?php $pn_ok = isset( $_GET['contact'] ) && 'success' === $_GET['contact']; $pn_err = isset( $_GET['contact'] ) && 'error' === $_GET['contact']; // phpcs:ignore
get_header(); ?>
<section class="pgh" style="padding-bottom: 120px"><div class="cols" style="display: flex; gap: 64px; align-items: flex-start">
<div style="flex: 1 1 440px; min-width: 0">
<div class="crumb"><a href="<?php echo esc_url( pn_url( 'home' ) ); ?>">Home</a> / Contact</div>
<h1>Tell us what's wrong</h1>
<p class="lead">Or ask for a free first check. We look at your site from the outside, with no access needed, and reply with the three things we would fix first.</p>
<div style="display: flex; flex-direction: column; gap: 10px; margin-top: 34px">
<div class="mcard">""" + ico('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>') + """<span><b>Email</b><div><a href="mailto:support@pixelnooks.com">support@pixelnooks.com</a></div></span></div>
<div class="mcard">""" + ico('<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/>') + """<span><b>Telegram or WhatsApp</b><div>[Your Telegram / WhatsApp]</div></span></div>
<div class="mcard">""" + ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>') + """<span><b>When we reply</b><div>Clients on a plan: within 4 to 48 hours, depending on the plan. Free checks: [your reply time].</div></span></div>
</div>
<div style="margin-top: 40px"><div style="margin-bottom: 18px; font-weight: 600; font-size: 15px; color: #c9d6dc">What happens next</div>
<div class="tline"><span class="trail" aria-hidden="true"><i></i></span>
<div class="tstep"><div class="tm">1</div><div class="tn2">We look from the outside</div><div class="tx">No access needed. We check security, speed and setup.</div></div>
<div class="tstep"><div class="tm">2</div><div class="tn2">You get three fixes by email</div><div class="tx">In plain words, with a price for each.</div></div>
<div class="tstep"><div class="tm">3</div><div class="tn2">We start only if you agree</div><div class="tx">Through a separate account you create for us, never your password.</div></div>
</div></div>
</div>
<div style="flex: 1 1 520px; min-width: 0">
<div class="fpanel">
<?php if ( $pn_ok ) : ?>
<div role="status" style="text-align: center; padding: 28px 8px">
<svg class="okck" width="84" height="84" viewBox="0 0 84 84" fill="none" stroke="#5fe3cf" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="42" cy="42" r="38" pathLength="1" stroke-opacity=".5"/><path d="M27 43l10 10 21-22" pathLength="1"/></svg>
<h2 style="margin: 18px 0 8px; font: 600 28px Geist, Inter, sans-serif; letter-spacing: -0.02em; color: #fff">Message received</h2>
<p style="margin: 0 auto; max-width: 380px; color: #8b9fa9">Thanks. One of us will look at your site and reply by email. You will find the steps on the left.</p>
<a class="b b2" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>" style="margin-top: 26px">Send another message</a>
</div>
<?php else : ?>
<?php if ( $pn_err ) : ?><p class="ferr" role="alert">Please add your name and a valid email, then send again.</p><?php endif; ?>
<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" style="display: flex; flex-direction: column; gap: 18px">
<input type="hidden" name="action" value="pixelnooks_contact_form"><input type="hidden" name="pixelnooks_contact_nonce" value="<?php echo esc_attr( wp_create_nonce( 'pixelnooks_contact_form' ) ); ?>"><label class="hp" aria-hidden="true">Leave empty<input type="text" name="contact_hp" tabindex="-1" autocomplete="off"></label>
<fieldset style="margin: 0; padding: 0; border: 0"><legend class="flab" style="margin-bottom: 10px">What do you need?</legend>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px" class="ogrid">
<label class="ocard"><input type="radio" name="contact_subject" value="A free first check" checked><b>Free first check</b><span>We look from the outside</span></label>
<label class="ocard"><input type="radio" name="contact_subject" value="Something is broken now"><b><span style="width: 7px; height: 7px; border-radius: 50%; background: #ff5e62"></span>Broken now</b><span>We answer these first</span></label>
<label class="ocard"><input type="radio" name="contact_subject" value="A monthly plan"><b>Monthly plan</b><span>Monitoring and care</span></label>
</div></fieldset>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 14px" class="ogrid2"><label class="flab">Your name<input class="inp" type="text" name="contact_name" autocomplete="name" required></label><label class="flab">Email<input class="inp" type="email" name="contact_email" autocomplete="email" required></label></div>
<label class="flab">Website<input class="inp" type="text" name="contact_website" inputmode="url" placeholder="yourbusiness.com"></label>
<label class="flab">What is happening? <span style="color: #586d78">(optional)</span><textarea class="inp" name="contact_message" rows="5" style="resize: vertical" placeholder="For example: the site shows a warning in Chrome since yesterday"></textarea></label>
<div style="display: flex; align-items: center; gap: 16px; flex-wrap: wrap"><button class="b b1" type="submit">Send message</button><span style="color: #586d78; font-size: 13.5px">We only use your details to reply to you.</span></div>
</form>
<?php endif; ?>
</div>
<div class="panel" style="margin-top: 14px; padding: 20px 22px; font-size: 14.5px; color: #8b9fa9"><b style="display: block; margin-bottom: 4px; color: #fff; font-weight: 500">Two promises</b>We never ask for your password, only a separate account you can delete. And for one-off fixes, if we can't fix the problem, you don't pay.</div>
</div>
</div></section>
<?php get_footer();"""
W('templates/contact.php', contact_php)
# blog list
W('templates/blog.php', r"""<?php
$pn_paged = max( 1, (int) get_query_var( 'paged' ) );
$pn_q = new WP_Query( array( 'post_type' => 'post', 'post_status' => 'publish', 'paged' => $pn_paged, 'posts_per_page' => 10 ) );
get_header(); ?>
<div class="wrap">
<h1 class="ptitle">Blog</h1>
<p style="margin: 20px 0 0; max-width: 620px; color: #8b9fa9; font-size: 18px">Plain-language guides on keeping a business website safe, fast and online. A new one every Monday.</p>
<div class="bgrid stg" style="margin-top: 48px">
<?php $pn_first = 1 === $pn_paged; while ( $pn_q->have_posts() ) : $pn_q->the_post(); pn_bcard( $pn_first ); $pn_first = false; endwhile; wp_reset_postdata(); ?>
</div>
<div class="pager"><?php echo paginate_links( array( 'base' => trailingslashit( pn_url( 'blog' ) ) . 'page/%#%/', 'format' => '', 'current' => $pn_paged, 'total' => $pn_q->max_num_pages, 'prev_text' => 'Newer', 'next_text' => 'Older' ) ); // phpcs:ignore ?></div>
</div>
<?php get_footer();""")
W('index.php', r"""<?php
get_header();
if ( is_search() ) { $pn_h = 'Search: ' . get_search_query(); $pn_s = ''; }
elseif ( is_home() ) { $pn_h = 'Blog'; $pn_s = ''; }
else { $pn_h = wp_strip_all_tags( get_the_archive_title() ); $pn_s = wp_strip_all_tags( get_the_archive_description() ); }
?>
<div class="wrap">
<h1 class="ptitle"><?php echo esc_html( $pn_h ); ?></h1>
<?php if ( $pn_s ) : ?><p style="margin: 20px 0 0; max-width: 620px; color: #8b9fa9; font-size: 18px"><?php echo esc_html( $pn_s ); ?></p><?php endif; ?>
<div class="plist">
<?php if ( have_posts() ) : while ( have_posts() ) : the_post(); ?>
<a class="pitem" href="<?php the_permalink(); ?>"><time datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>"><?php echo esc_html( get_the_date( 'j M Y' ) ); ?></time><span><h2><span><?php the_title(); ?></span></h2><p><?php echo esc_html( wp_trim_words( get_the_excerpt(), 26 ) ); ?></p></span></a>
<?php endwhile; else : ?><p style="padding: 26px 8px; color: #8b9fa9">Nothing here yet.</p><?php endif; ?>
</div>
<div class="pager"><?php echo paginate_links( array( 'prev_text' => 'Newer', 'next_text' => 'Older' ) ); // phpcs:ignore ?></div>
</div>
<?php get_footer();""")
W('single.php', r"""<?php
get_header();
while ( have_posts() ) : the_post();
$pn_body = apply_filters( 'the_content', get_the_content() );
$pn_toc = array();
$pn_body = preg_replace_callback( '/<h2([^>]*)>(.*?)<\/h2>/is', function ( $m ) use ( &$pn_toc ) {
	$t = wp_strip_all_tags( $m[2] ); $id = sanitize_title( $t ) . '-' . ( count( $pn_toc ) + 1 );
	if ( preg_match( '/\sid=/', $m[1] ) ) { return $m[0]; }
	$pn_toc[] = array( $id, $t ); return '<h2 id="' . esc_attr( $id ) . '"' . $m[1] . '>' . $m[2] . '</h2>';
}, $pn_body );
$pn_min = max( 1, (int) round( str_word_count( wp_strip_all_tags( $pn_body ) ) / 220 ) );
$pn_au = pn_post_author( get_the_ID() );
$pn_tochtml = '';
if ( count( $pn_toc ) >= 3 ) {
	$pn_tochtml = '<b>In this guide</b><ol>';
	foreach ( $pn_toc as $pn_t ) { $pn_tochtml .= '<li><a href="#' . esc_attr( $pn_t[0] ) . '">' . esc_html( $pn_t[1] ) . '</a></li>'; }
	$pn_tochtml .= '</ol>';
}
?>
<div class="rprog" aria-hidden="true"></div>
<div class="wrap"><div class="pgrid">
<article class="art2">
<a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="font-size: 14.5px">Blog</a>
<h1 class="ptitle" style="margin-top: 20px; font-size: 48px"><?php the_title(); ?></h1>
<div class="meta pmeta"><time class="pdate" datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><?php echo esc_html( get_the_date( 'j F Y' ) ); ?></time><span><?php echo esc_html( $pn_min ); ?> min read</span><span class="pby">by <?php echo esc_html( $pn_au['name'] ); ?></span></div>
<?php if ( has_post_thumbnail() ) : ?><div style="margin-top: 40px"><?php the_post_thumbnail( 'large', array( 'style' => 'width: 100%; height: auto; border-radius: 16px' ) ); ?></div><?php endif; ?>
<?php if ( $pn_tochtml ) : ?><nav class="toc tocm" aria-label="In this guide"><?php echo $pn_tochtml; // phpcs:ignore ?></nav><?php endif; ?>
<div class="prose"><?php echo $pn_body; // phpcs:ignore ?></div>
<div class="abox"><?php pn_author_card( $pn_au, true ); ?></div>
<div class="endbox mob"><div><b>Worried about your own site?</b><span>We check it from the outside for free and tell you what to fix first.</span></div><a class="b b1" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>">Get a free first check</a></div>
</article>
<aside class="pside" aria-label="About this post"><div class="pstick">
<?php if ( $pn_tochtml ) : ?><nav class="toc tocs" aria-label="In this guide"><?php echo $pn_tochtml; // phpcs:ignore ?></nav><?php endif; ?>
<div class="scard"><?php pn_author_card( $pn_au, false ); ?></div>
<div class="scard sfree"><b>Worried about your own site?</b><p>We check it from the outside for free and tell you the three things to fix first.</p><a class="b b1" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>">Get a free first check</a></div>
</div></aside>
</div></div>
<?php $pn_rel = new WP_Query( array( 'posts_per_page' => 3, 'post__not_in' => array( get_the_ID() ), 'ignore_sticky_posts' => true, 'no_found_rows' => true ) ); if ( $pn_rel->have_posts() ) : ?>
<section class="px" style="max-width: 1240px; margin: 0 auto; padding: 0 40px 120px; box-sizing: border-box"><div style="display: flex; justify-content: space-between; align-items: baseline; gap: 20px; margin-bottom: 28px"><h2 style="margin: 0; font: 700 34px/1.1 Geist, Inter, sans-serif; letter-spacing: -0.04em; color: #fff">More guides</h2><a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="font-weight: 500">Read the blog</a></div>
<div class="bgrid stg"><?php while ( $pn_rel->have_posts() ) : $pn_rel->the_post(); pn_bcard(); endwhile; wp_reset_postdata(); ?></div></section>
<?php endif; endwhile; get_footer();""")
W('page.php', r"""<?php get_header(); while ( have_posts() ) : the_post(); ?>
<article class="wrap"><div class="art"><h1 class="ptitle" style="font-size: 48px"><?php the_title(); ?></h1><div class="prose"><?php the_content(); ?></div></div></article>
<?php endwhile; get_footer();""")
W('404.php', r"""<?php get_header(); ?>
<div class="wrap" style="min-height: 52vh"><p class="meta" style="margin: 0 0 16px">404</p><h1 class="ptitle">This page is not here</h1>
<p style="margin: 20px 0 32px; max-width: 520px; color: #8b9fa9; font-size: 18px">It may have moved, or the link has a typo. The blog and the homepage are still where they should be.</p>
<div style="display: flex; gap: 12px; flex-wrap: wrap"><a class="b b1" href="<?php echo esc_url( pn_url( 'home' ) ); ?>">Go to the homepage</a><a class="b b2" href="<?php echo esc_url( pn_url( 'blog' ) ); ?>">Read the blog</a></div></div>
<?php get_footer();""")

# ---------------- JS ----------------
BGL = re.sub(r"'rgba\(95,227,207,([0-9.]+)\)'", lambda m: "'rgba(' + TC + ',' + (" + m.group(1) + " * AK).toFixed(3) + ')'", BG_JS)
BGL = re.sub(r"'rgba\(255,94,98,([0-9.]+)\)'", lambda m: "'rgba(' + RC + ',' + (" + m.group(1) + " * AK).toFixed(3) + ')'", BGL)
assert BGL.count('  last = now;') == 1
BGL = BGL.replace("c = red ? '255,94,98' : '95,227,207'", "c = red ? RC : TC").replace("col: '95,227,207'", "col: TC")
BGL = BGL.replace('  last = now;', "  last = now;\n  var LM = document.documentElement.getAttribute('data-theme') === 'light', TC = LM ? '6,122,128' : '95,227,207', RC = LM ? '200,40,48' : '255,94,98', AK = LM ? 2.3 : 1;")

POOL = G.POOL_JS
W('assets/js/bg.js', "(function () {\nfunction startBg(cv) {" + BGL + "}\nvar c = document.getElementById('pn-bg'); if (c) startBg(c);\n})();")
W('assets/js/home.js', "(function () {\nfunction startGlobe(cv, onHit) {" + GLOBE_JS + "}\nfunction startConsole(root) {" + CONS_JS + "}\nfunction startParticles(cv) {" + PARTICLE_JS + "}\n" +
  "var POOL = " + POOL + ", pi = 4, lf = 0;\n" +
  r"""function pushFeed(kind) { var now = Date.now(); if (now - lf < 650) return; lf = now; for (var q = 1; q <= POOL.length; q++) { var c = (pi + q) % POOL.length; if (!kind || POOL[c].k === kind) { pi = c; break; } }
  var box = document.getElementById('pn-feed'); if (!box || !box.firstElementChild) return; var first = box.firstElementChild, n = first.cloneNode(true), r = POOL[pi];
  n.children[0].textContent = r.ip; n.children[1].textContent = r.what; n.children[2].textContent = r.st; n.children[2].style.color = r.st === 'blocked' ? '#ffb3b5' : '#f4b24a'; n.children[2].style.background = r.st === 'blocked' ? 'rgba(255,94,98,.12)' : 'rgba(244,178,74,.12)';
  n.className = 'frow fa'; box.insertBefore(n, first); while (box.children.length > 5) box.removeChild(box.lastElementChild); }
function go() { var g = document.getElementById('pn-globe'), c = document.getElementById('pn-console'), p = document.getElementById('pn-pt'); if (g) startGlobe(g, pushFeed); if (c) startConsole(c); if (p) startParticles(p); }
if (document.fonts && document.fonts.ready) document.fonts.ready.then(go); else go();
})();""")
W('assets/js/site.js', r"""(function () {
var b = document.querySelector('.pn-mt'), m = document.getElementById('pn-mnav');
if (b && m) b.addEventListener('click', function () { var o = m.classList.toggle('open'); b.setAttribute('aria-expanded', o ? 'true' : 'false'); });
document.addEventListener('click', function (e) {
  var t = e.target.closest && e.target.closest('.theme-toggle'); if (!t) return;
  var h = document.documentElement, n = h.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
  h.classList.add('tt-run'); h.setAttribute('data-theme', n); try { localStorage.setItem('pixelnooks-theme', n); } catch (x) {}
  setTimeout(function () { h.classList.remove('tt-run'); }, 450);
});
var tl = document.querySelectorAll('.tocs a');
if (tl.length && 'IntersectionObserver' in window) {
  var map = {}; tl.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
  var tio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { tl.forEach(function (a) { a.classList.remove('on'); }); var a = map[e.target.id]; if (a) a.classList.add('on'); } }); }, { rootMargin: '-20% 0px -70% 0px' });
  Object.keys(map).forEach(function (id) { var h = document.getElementById(id); if (h) tio.observe(h); });
}
var ck = document.querySelectorAll('.clk');
function tick() { ck.forEach(function (c) { try { var d = new Date(), tz = c.getAttribute('data-tz');
  c.querySelector('.ck-t').textContent = d.toLocaleTimeString('en-GB', { timeZone: tz, hour: '2-digit', minute: '2-digit' });
  c.querySelector('.ck-d').textContent = d.toLocaleDateString('en-GB', { timeZone: tz, weekday: 'long' }); } catch (x) {} }); }
if (ck.length) { tick(); setInterval(tick, 20000); }
var rv = document.querySelectorAll('.rv, .stg');
if (!('IntersectionObserver' in window)) { rv.forEach(function (e) { e.classList.add('in'); }); }
else { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.25 }); rv.forEach(function (e) { io.observe(e); }); }
})();""")
# ---------------- inc/front.php + functions.php ----------------
W('inc/front.php', r"""<?php
/** Front end of the new design. */
if ( ! defined( 'ABSPATH' ) ) { exit; }
define( 'PN_VER', '""" + VER + r"""' );

function pn_asset( $p ) { return get_template_directory_uri() . '/assets/' . $p; }

/** Site URLs. Same addresses as Pixel Nooks 3.5, so links and search rankings stay. */
function pn_url( $k, $slug = '' ) {
	if ( ! get_option( 'permalink_structure' ) ) {
		$q = array( 'services' => 'services', 'pricing' => 'pricing', 'about' => 'about', 'blog' => 'blog', 'contact' => 'contact' );
		if ( 'service' === $k ) { return add_query_arg( array( 'pixelnooks_page' => 'service', 'pixelnooks_service' => $slug ), home_url( '/' ) ); }
		return isset( $q[ $k ] ) ? add_query_arg( 'pixelnooks_page', $q[ $k ], home_url( '/' ) ) : home_url( '/' );
	}
	switch ( $k ) {
		case 'services': return home_url( '/services/' );
		case 'service':  return home_url( '/services/' . $slug . '/' );
		case 'pricing':  return home_url( '/pricing/' );
		case 'about':    return home_url( '/about-us/' );
		case 'blog':     return home_url( '/blog/' );
		case 'contact':  return home_url( '/contact-us/' );
	}
	return home_url( '/' );
}

/** Services in the order the design shows them; data comes from Pixel Nooks > Services. */
function pn_services_ordered() {
	$all = function_exists( 'pixelnooks_services' ) ? pixelnooks_services() : array();
	$out = array();
	foreach ( array( 'security-monitoring', 'malware-ddos-protection', 'backup-recovery', 'server-management', 'hosting-support', 'server-optimization' ) as $k ) {
		if ( isset( $all[ $k ] ) ) { $out[ $k ] = $all[ $k ]; }
	}
	return $out + $all;
}
function pn_price( $s ) { return ( ! empty( $s['price'] ) && empty( $s['price_hidden'] ) ) ? $s['price'] : ''; }
function pn_money( $v ) { $sym = get_option( 'pixelnooks_currency_symbol', '$' ); return ( is_numeric( $v ) ? $sym : '' ) . $v; }
function pn_pricing() { return function_exists( 'pixelnooks_get_pricing' ) ? pixelnooks_get_pricing() : array( 'tiers' => array(), 'page_subtitle' => '' ); }
/** Line icon for each service. */
function pn_icon( $slug ) {
	$p = array(
		'security-monitoring'     => '<path d="M2 12h4l3-7 4 14 3-7h6" pathLength="1"/>',
		'malware-ddos-protection' => '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z" pathLength="1"/><path d="M9 12l2 2 4-4" pathLength="1"/>',
		'backup-recovery'         => '<ellipse cx="12" cy="5" rx="8" ry="3" pathLength="1"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5" pathLength="1"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6" pathLength="1"/>',
		'server-management'       => '<rect x="3" y="4" width="18" height="7" rx="2" pathLength="1"/><rect x="3" y="13" width="18" height="7" rx="2" pathLength="1"/><path d="M7 7.5h.01M7 16.5h.01" pathLength="1"/>',
		'hosting-support'         => '<circle cx="12" cy="12" r="9" pathLength="1"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18" pathLength="1"/>',
		'server-optimization'     => '<path d="M4 18a8 8 0 1 1 16 0" pathLength="1"/><path d="M12 18l4-6" pathLength="1"/>',
	);
	$in = isset( $p[ $slug ] ) ? $p[ $slug ] : '<circle cx="12" cy="12" r="8" pathLength="1"/>';
	return '<span class="sico" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' . $in . '</svg></span>';
}
function pn_read_min( $post = null ) { return max( 1, (int) round( str_word_count( wp_strip_all_tags( get_post_field( 'post_content', $post ) ) ) / 220 ) ); }
/** One blog card. */
function pn_bcard( $feat = false ) {
	echo '<a class="bcard' . ( $feat ? ' bfeat' : '' ) . '" href="' . esc_url( get_permalink() ) . '"><span class="bch"><time class="pdate" datetime="' . esc_attr( get_the_date( 'c' ) ) . '"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>' . esc_html( get_the_date( 'j F Y' ) ) . '</time><span class="bmin">' . esc_html( pn_read_min() ) . ' min read</span></span><span class="bt">' . esc_html( get_the_title() ) . '</span><span class="be">' . esc_html( wp_trim_words( get_the_excerpt(), $feat ? 40 : 24 ) ) . '</span><span class="bca">Read post<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></span></a>';
}

/** Who wrote a post: a team member picked in the editor, or the team. */
function pn_post_author( $post_id ) {
	$name = (string) get_post_meta( $post_id, '_pn_author', true );
	if ( $name && function_exists( 'pixelnooks_get_team' ) ) {
		foreach ( pixelnooks_get_team() as $i => $m ) {
			if ( isset( $m['name'] ) && $m['name'] === $name ) {
				return array( 'team' => false, 'i' => $i, 'name' => $m['name'], 'initials' => $m['initials'] ?? '', 'role' => pn_role( $m['role'] ?? '' ), 'looks' => pn_looks_after( $m['role'] ?? '' ), 'country' => $m['country'] ?? '' );
			}
		}
	}
	return array( 'team' => true, 'i' => 0, 'name' => 'Pixel Nooks team', 'initials' => '', 'role' => 'Security and support', 'looks' => 'Written and checked by the people who look after client sites every day', 'country' => '' );
}
function pn_author_card( $a, $big ) {
	$cls = 'acard' . ( $big ? ' abig' : '' ) . ' ac' . ( (int) $a['i'] % 4 );
	echo '<div class="' . esc_attr( $cls ) . '"><span class="aav">';
	if ( $a['team'] ) { echo '<img src="' . esc_url( pn_asset( 'img/pn-mark.png' ) ) . '" alt="" width="24" height="24">'; } else { echo esc_html( $a['initials'] ); }
	echo '</span><span class="atx"><span class="awb">Written by</span><b>' . esc_html( $a['name'] ) . '</b><span class="arl">' . esc_html( $a['role'] ) . '</span><span class="alk">' . esc_html( $a['looks'] ) . '</span>';
	if ( $big ) { echo '<a class="aab" href="' . esc_url( pn_url( 'about' ) ) . '">Meet the team</a>'; }
	echo '</span></div>';
}
add_action( 'add_meta_boxes', function () {
	add_meta_box( 'pn_author', 'Written by', function ( $post ) {
		$cur = (string) get_post_meta( $post->ID, '_pn_author', true );
		wp_nonce_field( 'pn_author', 'pn_author_nonce' );
		echo '<select name="pn_author" style="width:100%"><option value="">Pixel Nooks team</option>';
		foreach ( ( function_exists( 'pixelnooks_get_team' ) ? pixelnooks_get_team() : array() ) as $m ) {
			$n = $m['name'] ?? ''; if ( '' === $n ) { continue; }
			echo '<option value="' . esc_attr( $n ) . '"' . selected( $cur, $n, false ) . '>' . esc_html( $n ) . '</option>';
		}
		echo '</select><p class="description">Shown on the post. Team members come from Pixel Nooks &gt; Team Members.</p>';
	}, 'post', 'side' );
} );
add_action( 'save_post_post', function ( $id ) {
	if ( ! isset( $_POST['pn_author_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['pn_author_nonce'] ) ), 'pn_author' ) ) { return; }
	if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) { return; }
	if ( ! current_user_can( 'edit_post', $id ) ) { return; }
	$v = isset( $_POST['pn_author'] ) ? sanitize_text_field( wp_unslash( $_POST['pn_author'] ) ) : '';
	if ( '' === $v ) { delete_post_meta( $id, '_pn_author' ); } else { update_post_meta( $id, '_pn_author', $v ); }
} );
/** One line on what a team member looks after, from their role. */
function pn_looks_after( $role ) {
	$r = strtolower( (string) $role );
	if ( false !== strpos( $r, 'hosting' ) ) { return 'Looks after hosting, DNS, SSL and email'; }
	if ( false !== strpos( $r, 'web security' ) ) { return 'Looks after website security and malware cleanup'; }
	if ( false !== strpos( $r, 'system security' ) ) { return 'Looks after server and system security'; }
	if ( false !== strpos( $r, 'support' ) ) { return 'Looks after your questions and support requests'; }
	return 'Looks after client sites day to day';
}
/** Team roles without "Junior". */
function pn_role( $r ) { return trim( preg_replace( '/\bjunior\s+/i', '', (string) $r ) ); }
function pn_year_count() {
	$q = new WP_Query( array( 'year' => (int) gmdate( 'Y' ), 'posts_per_page' => 1, 'fields' => 'ids', 'post_status' => 'publish' ) );
	return (int) $q->found_posts;
}

/** Main menu: the menu set in Appearance > Menus, or the default links. */
function pn_menu() {
	if ( has_nav_menu( 'primary' ) ) {
		wp_nav_menu( array( 'theme_location' => 'primary', 'container' => false, 'depth' => 1 ) );
		return;
	}
	$page = get_query_var( 'pixelnooks_page' );
	$items = array(
		array( 'Home', pn_url( 'home' ), is_front_page() && ! $page ),
		array( 'Services', pn_url( 'services' ), in_array( $page, array( 'services', 'service' ), true ) ),
		array( 'Pricing', pn_url( 'pricing' ), 'pricing' === $page ),
		array( 'About', pn_url( 'about' ), 'about' === $page ),
		array( 'Blog', pn_url( 'blog' ), 'blog' === $page || is_singular( 'post' ) ),
	);
	echo '<ul>';
	foreach ( $items as $i ) {
		echo '<li><a class="nl' . ( $i[2] ? ' now' : '' ) . '" href="' . esc_url( $i[1] ) . '"' . ( $i[2] ? ' aria-current="page"' : '' ) . '>' . esc_html( $i[0] ) . '</a></li>';
	}
	echo '</ul>';
}
add_filter( 'nav_menu_link_attributes', function ( $a, $item, $args ) {
	if ( isset( $args->theme_location ) && 'primary' === $args->theme_location ) { $a['class'] = 'nl'; }
	return $a;
}, 10, 3 );

/** Announcement bar from Pixel Nooks > Social & Announcement (only when switched on). */
function pn_announcement() {
	if ( (int) get_option( 'pixelnooks_announcement_enabled', 0 ) !== 1 ) { return; }
	$text = trim( (string) get_option( 'pixelnooks_announcement_text', '' ) );
	if ( '' === $text ) { return; }
	$link = get_option( 'pixelnooks_announcement_link', '' ); $lt = get_option( 'pixelnooks_announcement_link_text', '' );
	$btn = '';
	if ( $link && $lt ) { $href = ( strpos( $link, 'http' ) !== 0 ) ? home_url( '/' . ltrim( $link, '/' ) ) : $link; $btn = ' <a href="' . esc_url( $href ) . '">' . esc_html( $lt ) . '</a>'; }
	$mq = 'marquee' === get_option( 'pixelnooks_announcement_fixed', 'scroll' );
	$item = '<span>' . esc_html( $text ) . $btn . '</span>';
	echo '<div class="ann' . ( $mq ? ' mq' : '' ) . '"><div class="in">' . ( $mq ? str_repeat( $item, 6 ) : $item ) . '</div></div>'; // phpcs:ignore
}

add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style( 'pn-main', pn_asset( 'css/main.css' ), array(), PN_VER );
	wp_enqueue_script( 'pn-site', pn_asset( 'js/site.js' ), array(), PN_VER, true );
	wp_enqueue_script( 'pn-bg', pn_asset( 'js/bg.js' ), array(), PN_VER, true );
	$p = get_query_var( 'pixelnooks_page' );
	if ( is_front_page() || in_array( $p, array( 'services', 'service', 'pricing', 'about' ), true ) ) {
		wp_enqueue_script( 'pn-home', pn_asset( 'js/home.js' ), array(), PN_VER, true );
	}
} );
add_filter( 'script_loader_tag', function ( $tag, $h ) { return in_array( $h, array( 'pn-site', 'pn-bg', 'pn-home' ), true ) ? str_replace( ' src', ' defer src', $tag ) : $tag; }, 10, 2 );
add_action( 'wp_head', function () { echo "<script>(function(d){d.classList.add('js');var t='dark';try{t=localStorage.getItem('pixelnooks-theme')||'dark'}catch(e){}d.setAttribute('data-theme',t)})(document.documentElement)</script>\n"; }, 0 );
add_action( 'wp_head', function () {
	echo '<link rel="preload" href="' . esc_url( pn_asset( 'fonts/geist-sans-latin-700-normal.woff2' ) ) . '" as="font" type="font/woff2" crossorigin>' . "\n";
	if ( ! has_site_icon() ) { echo '<link rel="icon" href="' . esc_url( pn_asset( 'img/pn-mark.png' ) ) . '">' . "\n"; }
}, 2 );
/** Titles for the routed pages. */
add_filter( 'document_title_parts', function ( $t ) {
	$p = get_query_var( 'pixelnooks_page' );
	$names = array( 'services' => 'Services', 'pricing' => 'Pricing', 'about' => 'About', 'blog' => 'Blog', 'contact' => 'Contact' );
	if ( 'service' === $p && function_exists( 'pixelnooks_services' ) ) { $all = pixelnooks_services(); $s = get_query_var( 'pixelnooks_service' ); if ( isset( $all[ $s ] ) ) { $t['title'] = $all[ $s ]['title']; } }
	elseif ( isset( $names[ $p ] ) ) { $t['title'] = $names[ $p ]; }
	if ( $p ) { $t['site'] = get_bloginfo( 'name' ); unset( $t['tagline'] ); }
	return $t;
} );
""")
W('functions.php', "<?php\n/** Pixel Nooks theme. */\nrequire_once get_template_directory() . '/inc/core.php';\nrequire_once get_template_directory() . '/inc/front.php';\nrequire_once get_template_directory() . '/inc/security.php';\nrequire_once get_template_directory() . '/inc/cron-fallback.php';")
print('built')
