import re
s=open('build_v4.py').read()
def rp(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:80]); s=s.replace(a,b)
rp("VER = '4.4.0'","VER = '4.5.0'")
# ---- stamp back, bigger animation ----
rp("part('story', L(G.story.replace(_st, RSV)))","part('story', L(G.story))")
rp(".js .rv.in .stamp{animation:stamp3 3.4s ease .6s infinite both}",
   r""".pn .stamp{position:relative;font-size:17px!important;padding:8px 18px!important;border-width:2.5px!important;letter-spacing:3px!important;border-radius:10px!important;text-shadow:0 0 12px rgba(95,227,207,.45)}
.pn .stamp::after{content:'';position:absolute;inset:-5px;border-radius:14px;border:1px solid rgba(95,227,207,.5);opacity:0}
.js .rv.in .stamp{animation:stamp4 5s cubic-bezier(.2,.8,.2,1) .5s infinite both}
.js .rv.in .stamp::after{animation:sring 5s ease-out .5s infinite both}
.js .rv.in{animation:thud 5s ease .5s infinite}
@keyframes stamp4{0%{opacity:0;transform:scale(2.6) rotate(-20deg);filter:blur(2px)}9%{opacity:1;transform:scale(.9) rotate(-9deg);filter:none}12%{transform:scale(1.06) rotate(-10deg)}15%,80%{opacity:1;transform:scale(1) rotate(-10deg)}92%,100%{opacity:0;transform:scale(1) rotate(-10deg)}}
@keyframes sring{0%,8%{opacity:0;transform:scale(1)}10%{opacity:.9;transform:scale(1)}26%,100%{opacity:0;transform:scale(1.45)}}
@keyframes thud{0%,8.6%,100%{transform:none}9.4%{transform:translateY(2px) scale(.996)}11%{transform:none}}
@media (prefers-reduced-motion:reduce){.js .rv.in,.js .rv.in .stamp,.js .rv.in .stamp::after{animation:none!important;opacity:1}}
html[data-theme=light] .pn .stamp{text-shadow:none}""")
# ---- hero quick cards with clear action ----
rp("part('hero', \"<?php $pn_latest_q", r'''_qi = hero.index('<div class="cols" style="display: flex; gap: 16px; margin-top: 56px">'); _qj = hero.index('</div>\n</section>', _qi)
QI = lambda d: '<span class="qki" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg></span>'
QA = lambda t: '<span class="qka">' + t + '<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></span>'
QK = ("""<div class="qks stg">
<a class="qk" href="<?php echo esc_url( $pn_latest ? get_permalink( $pn_latest ) : pn_url( 'blog' ) ); ?>">""" + QI('<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h6M8 11h6"/>') + """<span class="qkl"><?php echo $pn_latest ? esc_html( 'New guide, ' . get_the_date( 'j F', $pn_latest ) ) : 'Guides'; ?></span><b><?php echo $pn_latest ? esc_html( get_the_title( $pn_latest ) ) : 'Read our latest guide'; ?></b>""" + QA('Read the guide') + """</a>
<a class="qk" href="Contact.dc.html">""" + QI('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>') + """<span class="qkl">Free, no access needed</span><b>Get a first check of your website</b>""" + QA('Start the free check') + """</a>
<a class="qk qke" href="Contact.dc.html">""" + QI('<path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17h.01"/>') + """<span class="qkl">Emergency</span><b>Hacked or down? We reply to these first</b>""" + QA('Get help now') + """</a>
</div>""")
hero = hero[:_qi] + QK + hero[_qj + 6:]
part('hero', "<?php $pn_latest_q''')
# ---- unique sub-page parts ----
rp("# ---------------- templates ----------------", r'''BAND = """<section class="px" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 140px; box-sizing: border-box"><div class="band"><div><b><?php echo esc_html( $pn_band_t ?? 'Not sure where to start?' ); ?></b><span><?php echo esc_html( $pn_band_s ?? 'Ask for a free first check. We look from the outside and tell you the three things to fix first.' ); ?></span></div><div style="display: flex; gap: 10px; flex-wrap: wrap"><a class="b b1" href="<?php echo esc_url( pn_url( 'contact' ) ); ?>">Get a free first check</a><a class="b b2" href="<?php echo esc_url( pn_url( 'pricing' ) ); ?>">See pricing</a></div></div></section>"""
part('band', BAND)
# ---------------- templates ----------------''')
# services page: cards + process + finder + band
rp("""<?php foreach ( array( 'services', 'access', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();""",
"""<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box">
<h2 class="h2" style="margin: 0 0 12px; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">How working with us goes</h2>
<p style="margin: 0 0 40px; max-width: 560px; color: #8b9fa9; font-size: 17px">The same four steps for every service, whether it is a one-off fix or a monthly plan.</p>
<div class="proc stg"><div class="pstep"><span>1</span><b>Free first check</b><p>We look at your site from the outside and send you the three things we would fix first.</p></div><div class="pstep"><span>2</span><b>Access on your terms</b><p>You create a separate account for us. Your own password never leaves you.</p></div><div class="pstep"><span>3</span><b>We fix and watch</b><p>A backup first, then the work. Monitoring starts the same day on monthly plans.</p></div><div class="pstep"><span>4</span><b>A plain report</b><p>What we found, what we did, and what to watch, in words you don't need to look up.</p></div></div>
</section>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 64px; align-items: flex-start">
<div style="flex: 0 1 420px; min-width: 0"><h2 class="h2" style="margin: 0; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Not sure which one you need?</h2><p style="margin: 18px 0 0; color: #8b9fa9; font-size: 17px">Pick what sounds like your site. We'll point you to the right service.</p></div>
<div class="finder" style="flex: 1 1 560px; min-width: 0">
<?php $pn_fx = array( array( 'My site was hacked or shows a warning', 'malware-ddos-protection' ), array( 'My site is slow', 'server-optimization' ), array( 'Email, DNS or SSL is not working', 'hosting-support' ), array( 'I want problems caught before they start', 'security-monitoring' ), array( 'I am afraid of losing everything', 'backup-recovery' ), array( 'My server needs someone to look after it', 'server-management' ) ); $pn_all = pn_services_ordered(); ?>
<div class="fopts"><?php foreach ( $pn_fx as $pn_k => $pn_f ) : ?><label class="fopt"><input type="radio" name="pn_find" value="<?php echo (int) $pn_k; ?>"<?php echo 0 === $pn_k ? ' checked' : ''; ?>><?php echo esc_html( $pn_f[0] ); ?></label><?php endforeach; ?></div>
<div class="fres"><?php foreach ( $pn_fx as $pn_k => $pn_f ) : $pn_s = $pn_all[ $pn_f[1] ]; ?><div class="fr fr<?php echo (int) $pn_k; ?>"><?php echo pn_icon( $pn_f[1] ); // phpcs:ignore ?><div style="flex: 1; min-width: 0"><span style="color: #8b9fa9; font-size: 13.5px">We suggest</span><b><?php echo esc_html( $pn_s['title'] ); ?></b><p><?php echo esc_html( $pn_s['summary'] ); ?></p></div><a class="b b1" href="<?php echo esc_url( pn_url( 'service', $pn_f[1] ) ); ?>">See this service</a></div><?php endforeach; ?></div>
</div></div></section>
<?php get_template_part( 'parts/band' ); get_footer();""")
# pricing page: own FAQ + band
rp("""<?php endif; foreach ( array( 'faq', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();""",
"""<?php endif; ?>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box"><div class="cols" style="display: flex; gap: 80px">
<div style="flex: 0 1 460px; min-width: 0"><h2 class="h2" style="margin: 0; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Questions about paying</h2></div>
<div style="flex: 1 1 560px; min-width: 0; border-top: 1px solid var(--line)">
<?php foreach ( array( array( 'Can I cancel any time?', 'Yes. Plans run month to month with no contract. Cancel before your next billing date and you will not be charged again.' ), array( 'Can I change plans later?', 'Yes. You can move up or down at the start of any month.' ), array( 'What counts as a one-off fix?', 'A single problem with a clear end, like removing malware or fixing an SSL error. We quote a fixed price before we start, and if we cannot fix it, you do not pay.' ), array( 'Is the first check really free?', 'Yes. We look at your site from the outside and send you what we find. There is no obligation.' ), array( 'How do I pay?', '[Your payment methods]. You get an invoice for every payment.' ) ) as $pn_q ) : ?><details style="border-bottom: 1px solid var(--line)"><summary style="display: flex; justify-content: space-between; gap: 16px; padding: 22px 4px; font: 500 18px Geist, Inter, sans-serif; color: #fff"><?php echo esc_html( $pn_q[0] ); ?><span class="pl" aria-hidden="true" style="color: #5fe3cf; font-size: 22px; line-height: 1">+</span></summary><p style="margin: 0; padding: 0 4px 22px; color: #8b9fa9"><?php echo esc_html( $pn_q[1] ); ?></p></details><?php endforeach; ?>
</div></div></section>
<?php $pn_band_t = 'Still deciding?'; $pn_band_s = 'Start with the free first check. You will know what your site needs before you pay anything.'; include locate_template( 'parts/band.php' ); get_footer();""")
# about: team + where we work + band
rp("""<?php foreach ( array( 'team', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();""",
"""<?php get_template_part( 'parts/team' ); ?>
<section class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 120px 40px 0; box-sizing: border-box">
<h2 class="h2" style="margin: 0 0 12px; font: 700 44px/1.06 Geist, Inter, sans-serif; letter-spacing: -0.045em; color: #fff">Where we work</h2>
<p style="margin: 0 0 36px; max-width: 560px; color: #8b9fa9; font-size: 17px">Our team works from four countries. This is the time where each of us is right now.</p>
<div class="clocks stg"><?php foreach ( array( array( 'Bangladesh', 'Asia/Dhaka' ), array( 'Pakistan', 'Asia/Karachi' ), array( 'Nepal', 'Asia/Kathmandu' ), array( 'India', 'Asia/Kolkata' ) ) as $pn_c ) : ?><div class="clk" data-tz="<?php echo esc_attr( $pn_c[1] ); ?>"><span class="ck-c"><?php echo esc_html( $pn_c[0] ); ?></span><b class="ck-t">--:--</b><span class="ck-d"></span></div><?php endforeach; ?></div>
</section>
<?php $pn_band_t = 'Want to talk to us?'; $pn_band_s = 'Tell us about your site. A real person from the team will reply.'; include locate_template( 'parts/band.php' ); get_footer();""")
# single service: no access/cta copies
rp("""<?php foreach ( array( 'access', 'cta' ) as $pn_p ) { get_template_part( 'parts/' . $pn_p ); } get_footer();""",
   """<?php $pn_band_t = 'Want this for your site?'; $pn_band_s = 'Start with a free first check. We will tell you what your site needs first.'; include locate_template( 'parts/band.php' ); get_footer();""")
# clocks JS
rp("var rv = document.querySelectorAll('.rv, .stg');","""var ck = document.querySelectorAll('.clk');
function tick() { ck.forEach(function (c) { try { var d = new Date(), tz = c.getAttribute('data-tz');
  c.querySelector('.ck-t').textContent = d.toLocaleTimeString('en-GB', { timeZone: tz, hour: '2-digit', minute: '2-digit' });
  c.querySelector('.ck-d').textContent = d.toLocaleDateString('en-GB', { timeZone: tz, weekday: 'long' }); } catch (x) {} }); }
if (ck.length) { tick(); setInterval(tick, 20000); }
var rv = document.querySelectorAll('.rv, .stg');""")
# CSS for new parts
rp("/* team cards */", r"""/* hero quick cards */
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
""" + ''.join(f".finder:has(.fopt input[value='{k}']:checked) .fr{k}{{display:flex}}" for k in range(6)) + r"""
html[data-theme=light] .fopt{background:#fff;color:#2c3f48;border-color:rgba(10,50,60,.15)}html[data-theme=light] .fopt:has(input:checked){background:#e9f7f6;color:#071319;border-color:#0b8f8a}
html[data-theme=light] .fr{background:#fff}html[data-theme=light] .fr b{color:#071319}html[data-theme=light] .fr p{color:#51656f}
/* clocks */
.clocks{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.clk{display:flex;flex-direction:column;gap:4px;padding:24px;border-radius:16px;border:1px solid var(--line);background:#06131b}
.ck-c{color:#8b9fa9;font-size:14px}.ck-t{color:#fff;font:600 40px/1.1 Geist,Inter,sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums}.ck-d{color:#586d78;font-size:13.5px}
html[data-theme=light] .clk{background:#fff}html[data-theme=light] .ck-t{color:#071319}html[data-theme=light] .ck-c{color:#51656f}
@container (max-width:900px){.qks,.proc,.clocks{grid-template-columns:1fr}.proc::before{display:none}.fr{flex-direction:column;align-items:flex-start}.band{padding:26px 22px}}
/* team cards */""")
open('build_v4.py','w').write(s); print('ok')
