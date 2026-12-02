import re
s=open('build_v4.py').read()
def rp(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:80]); s=s.replace(a,b)
rp("VER = '4.3.0'","VER = '4.4.0'")
# ---------- 1) users panel: on-brand, animated access cycle ----------
rp("part('access', L(G.access.replace('class=\"px sv\"', 'class=\"px sv acc\"', 1)))", r'''ACC = G.access.replace('class="px sv"', 'class="px sv acc"', 1)
_i = ACC.index('<div class="panel rv"'); _j = ACC.index('</div>\n</div>\n<div style="flex: 1 1 460px', _i) + 6
USERS = """<div class="panel rv upanel" role="img" aria-label="Example: you add a separate support account for us, and remove it when the job is done">
<div class="uhd"><span>Who can log in to your site</span><span class="ulive"><span class="dot"></span>Live</span></div>
<div class="urow"><span class="uav">Y</span><span class="unm"><b>You</b><span>Owner</span></span><span class="urole">Administrator</span></div>
<div class="urow"><span class="uav">E</span><span class="unm"><b>Your editor</b><span>Writes the blog</span></span><span class="urole">Editor</span></div>
<div class="urow uus"><span class="uav us">PN</span><span class="unm"><b>Pixel Nooks support</b><span class="ust"><span class="s1">Added by you for this job</span><span class="s2">Job done, removing access</span></span></span><span class="urole">Administrator</span><span class="ubtn">Remove</span></div>
<div class="ufoot"><span class="ukey"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/></svg></span>Your password never leaves you. Our account is removed when the job ends.</div>
</div>"""
ACC = ACC[:_i] + USERS + ACC[_j:]
part('access', L(ACC))''')
# ---------- 2) resolved badge instead of rubber stamp ----------
rp("part('story', L(G.story))", r'''_st = re.search(r'<span class="stamp".*?</span>', G.story, re.S).group(0)
RSV = '<span class="rsv"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle class="rg" cx="12" cy="12" r="10" pathLength="1"/><path class="rc" d="M7.5 12.5l3 3 6-6.5" pathLength="1"/></svg><span class="rt">Resolved in 9 minutes</span></span>'
part('story', L(G.story.replace(_st, RSV)))''')
# ---------- 3) about page: company, not the story ----------
rp("""<?php foreach ( array( 'story', 'team', 'access', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();""",
"""<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 96px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 72px">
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
<?php foreach ( array( 'team', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();""")
rp("We look after servers and WordPress sites for businesses. We watch them, fix what breaks, and tell you plainly what we did.</p></section>\n<section class=\"px sv\"",
   "A small team that looks after business websites as if they were our own.</p></section>\n<section class=\"px sv\"")
# ---------- 4) AI-tell cleanup + new component CSS ----------
rp("/* team cards */", r"""/* --- clean-up: fewer template tells --- */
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
/* team cards */""")
s=s.replace('<a class="svc glow hud" href=','<a class="svc glow" href=').replace('class="bcard glow hud','class="bcard glow')
s=s.replace("""<div style="margin-bottom: 18px; font: 500 13px 'Geist Mono', ui-monospace, monospace; color: #586d78">What happens next</div>""","""<div style="margin-bottom: 18px; font-weight: 600; font-size: 15px; color: #c9d6dc">What happens next</div>""")
open('build_v4.py','w').write(s); print('ok')
