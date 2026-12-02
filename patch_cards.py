s=open('build_v4.py').read()
def rp(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
CSS = r"""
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
.tav{width:62px;height:70px;margin-bottom:14px;padding:1.5px;box-sizing:border-box;border-radius:0;background:linear-gradient(160deg,#9ff5e8,#19aeb8 45%,rgba(25,174,184,.15));clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);box-shadow:none!important;transition:filter .4s}
.tav span{display:flex;width:100%;height:100%;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 30%,#0f3440,#07161d 70%);clip-path:inherit;color:#9ff5e8;font:600 17px 'Geist Mono',ui-monospace,monospace;letter-spacing:.04em}
.tcard:hover .tav{filter:drop-shadow(0 0 10px rgba(95,227,207,.55))}
.tcard::after{content:attr(data-ini);position:absolute;right:-6px;bottom:-22px;font:700 104px/1 'Geist Mono',ui-monospace,monospace;letter-spacing:-.04em;color:rgba(95,227,207,.05);pointer-events:none;transition:color .4s,transform .6s cubic-bezier(.2,.7,.2,1)}
.tcard:hover::after{color:rgba(95,227,207,.1);transform:translateY(-6px)}
.tcard .tc{display:inline-flex;align-items:center;gap:6px}
html[data-theme=light] .tav span{background:radial-gradient(circle at 50% 30%,#ffffff,#e4f4f3 75%);color:#0a7f7a}
html[data-theme=light] .tcard::after{color:rgba(11,143,138,.07)}
"""
rp("/* team cards */", CSS + "/* team cards */")
CHIP = '<span class="rd">%s<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></i></span>'
# blog card markup
rp("""echo '<a class="bcard glow' . ( $feat ? ' bfeat' : '' ) . '" href=""","""echo '<a class="bcard glow hud' . ( $feat ? ' bfeat' : '' ) . '" href=\"""")
rp("""<span>Read the guide</span></span></a>';""", "' . '" + (CHIP % 'Read').replace("'", "\\'") + "' . '</span></a>';")
# "Read the blog" links -> chip links
s=s.replace("""<a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="font-weight: 500; white-space: nowrap">Read the blog</a>""",
            """<a class="rd" href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="white-space: nowrap">Read the blog<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></i></a>""")
s=s.replace("""<a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="font-weight: 500">Read the blog</a>""",
            """<a class="rd" href="<?php echo esc_url( pn_url( 'blog' ) ); ?>">Read the blog<i><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></i></a>""")
# team markup
rp("""<div class="tcard glow"><span class="tav"><?php echo esc_html( $pn_m['initials'] ?? '' ); ?></span>""",
   """<div class="tcard glow hud" data-ini="<?php echo esc_attr( $pn_m['initials'] ?? '' ); ?>"><span class="tav"><span><?php echo esc_html( $pn_m['initials'] ?? '' ); ?></span></span>""")
rp("""<div class="tc"><?php echo esc_html( $pn_m['country'] ?? '' ); ?></div>""",
   """<div class="tc"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg><?php echo esc_html( $pn_m['country'] ?? '' ); ?></div>""")
# services cards get brackets too
rp('<a class="svc glow" href=','<a class="svc glow hud" href=')
# remove old ring rules
s=s.replace(".tav{box-shadow:0 0 0 1.5px rgba(95,227,207,.55),0 0 22px -6px rgba(95,227,207,.55);transition:box-shadow .4s}.tcard:hover .tav{box-shadow:0 0 0 1.5px #5fe3cf,0 0 26px -4px rgba(95,227,207,.75)}","")
s=s.replace("html[data-theme=light] .tav{background:#e4f4f3;color:#0a7f7a}","")
open('build_v4.py','w').write(s); print('ok', s.count('class="rd"'))
