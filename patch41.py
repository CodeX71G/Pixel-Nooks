s=open('build_v4.py').read()
def rp(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rp("VER = '4.0.0'","VER = '4.1.0'")
# ---------- CSS additions ----------
rp('@container (max-width:900px){.pgh{padding:48px 20px 0}',r'''/* scrollbar */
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
.js .rv.in .stamp{animation:stamp2 .55s cubic-bezier(.2,.9,.3,1.25) .7s both}
@keyframes stamp2{from{opacity:0;transform:scale(1.9) rotate(-14deg)}to{opacity:1;transform:scale(1) rotate(-10deg)}}
/* glowing border cards */
@property --ga{syntax:'<angle>';inherits:false;initial-value:0deg}
.glow{position:relative;isolation:isolate;transition:transform .35s cubic-bezier(.2,.7,.2,1),border-color .3s,background .3s}
.glow::before{content:'';position:absolute;inset:-1px;border-radius:inherit;padding:1px;background:conic-gradient(from var(--ga),transparent 0 62%,rgba(95,227,207,.15) 72%,#9ff5e8 86%,transparent 92%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);opacity:0;transition:opacity .35s;pointer-events:none}
.glow:hover{transform:translateY(-3px)}.glow:hover::before{opacity:1;animation:ga 2.6s linear infinite}@keyframes ga{to{--ga:360deg}}
.sico{display:inline-flex;width:46px;height:46px;align-items:center;justify-content:center;border-radius:12px;background:rgba(95,227,207,.07);border:1px solid rgba(95,227,207,.2);color:#5fe3cf}
.sico path,.sico circle,.sico rect,.sico ellipse,.sico polyline{stroke-dasharray:1;stroke-dashoffset:0}
.glow:hover .sico path,.glow:hover .sico circle,.glow:hover .sico rect,.glow:hover .sico ellipse,.glow:hover .sico polyline{animation:draw2 .9s cubic-bezier(.4,0,.2,1) both}@keyframes draw2{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
/* team cards */
.tgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.tcard{display:flex;flex-direction:column;gap:6px;padding:26px 22px;border-radius:16px;border:1px solid var(--line);background:#06131b}
.tav{position:relative;width:58px;height:58px;margin-bottom:12px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#0c2731;color:#9ff5e8;font:500 16px Geist,Inter,sans-serif}
.tav::after{content:'';position:absolute;inset:-4px;border-radius:50%;padding:1.5px;background:conic-gradient(#5fe3cf,rgba(95,227,207,.05) 60%,#5fe3cf);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.tcard .tr{color:#8b9fa9;font-size:14.5px;flex:1}.tcard .tc{font:500 12.5px 'Geist Mono',ui-monospace,monospace;color:#586d78}
/* blog cards */
.bgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.bcard{display:flex;flex-direction:column;gap:12px;padding:26px;border-radius:16px;border:1px solid var(--line);background:#06131b;color:#e8f1f4}
.bcard:hover{color:#e8f1f4;background:#071a23}
.bcard time{font:500 12.5px 'Geist Mono',ui-monospace,monospace;color:#586d78}
.bcard .bt{font:600 20px/1.3 Geist,Inter,sans-serif;letter-spacing:-.01em;color:#fff}
.bcard .be{color:#8b9fa9;font-size:15px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.bcard .bf{margin-top:auto;padding-top:14px;border-top:1px solid var(--line);display:flex;justify-content:space-between;font-size:13.5px;color:#8b9fa9}.bcard .bf span:last-child{color:#5fe3cf}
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
@container (max-width:900px){.tgrid{grid-template-columns:1fr 1fr}.bgrid{grid-template-columns:1fr}.bfeat{padding:26px}.bfeat .bt{font-size:24px}.fpanel{padding:22px}}
@container (max-width:900px){.pgh{padding:48px 20px 0}''')
# js class early
rp("""add_action( 'wp_head', function () {
	echo '<link rel="preload\"""","""add_action( 'wp_head', function () { echo "<script>document.documentElement.classList.add('js')</script>\\n"; }, 0 );
add_action( 'wp_head', function () {
	echo '<link rel="preload\"""")
# site.js: reveal observer
rp("""if (b && m) b.addEventListener('click', function () { var o = m.classList.toggle('open'); b.setAttribute('aria-expanded', o ? 'true' : 'false'); });
})();""","""if (b && m) b.addEventListener('click', function () { var o = m.classList.toggle('open'); b.setAttribute('aria-expanded', o ? 'true' : 'false'); });
var rv = document.querySelectorAll('.rv');
if (!('IntersectionObserver' in window)) { rv.forEach(function (e) { e.classList.add('in'); }); }
else { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.25 }); rv.forEach(function (e) { io.observe(e); }); }
})();""")
# helper: icons + reading time
rp("/** Team roles without \"Junior\". */","""/** Line icon for each service. */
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
	echo '<a class="bcard glow' . ( $feat ? ' bfeat' : '' ) . '" href="' . esc_url( get_permalink() ) . '"><time datetime="' . esc_attr( get_the_date( 'c' ) ) . '">' . esc_html( get_the_date( 'j M Y' ) ) . '</time><span><span class="bt">' . esc_html( get_the_title() ) . '</span></span><span class="be">' . esc_html( wp_trim_words( get_the_excerpt(), $feat ? 40 : 24 ) ) . '</span><span class="bf"><span>' . esc_html( pn_read_min() ) . ' min read</span><span>Read the guide</span></span></a>';
}
/** Team roles without "Junior". */""")
# services page cards with icons + glow
rp("""<?php foreach ( pn_services_ordered() as $pn_slug => $pn_s ) : ?><a class="svc" href="<?php echo esc_url( pn_url( 'service', $pn_slug ) ); ?>"><span class="st">""",
   """<?php foreach ( pn_services_ordered() as $pn_slug => $pn_s ) : ?><a class="svc glow" href="<?php echo esc_url( pn_url( 'service', $pn_slug ) ); ?>"><?php echo pn_icon( $pn_slug ); // phpcs:ignore ?><span><span class="st">""")
rp("""<span class="st"><?php echo esc_html( $pn_s['title'] ); ?></span><span class="sd">""","""<span class="st"><?php echo esc_html( $pn_s['title'] ); ?></span></span><span class="sd">""")
# access section gets .acc
rp("part('access', L(G.access))","part('access', L(G.access.replace('class=\"px sv\"', 'class=\"px sv acc\"', 1)))")
# team cards
a=s.index("team0 = re.search("); b=s.index("part('team', L(team_php))")
s=s[:a]+r'''team_php = """<section id="team" class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 140px 40px 0; box-sizing: border-box">
<div class="cols" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px; margin-bottom: 40px">
""" + G.h2("Who you're dealing with", 'max-width: 560px') + """
<div style="max-width: 440px"><p style="margin: 0 0 12px; color: #8b9fa9; font-size: 17px">Pixel Nooks is new, and we would rather say so than pretend otherwise. We take on a small number of clients so that each site gets real attention from a person, not just a script.</p><p style="margin: 0; color: #8b9fa9; font-size: 17px">If something we do causes a problem, fixing it is on us.</p></div>
</div>
<div class="tgrid"><?php foreach ( pixelnooks_get_team() as $pn_m ) : ?><div class="tcard glow"><span class="tav"><?php echo esc_html( $pn_m['initials'] ?? '' ); ?></span><div style="color: #fff; font-weight: 500; font-size: 17px"><span class="tn"><?php echo esc_html( $pn_m['name'] ?? '' ); ?></span></div><div class="tr"><?php echo esc_html( pn_role( $pn_m['role'] ?? '' ) ); ?></div><div class="tc"><?php echo esc_html( $pn_m['country'] ?? '' ); ?></div></div><?php endforeach; ?></div>
</section>"""
'''+s[b:]
# home blog cards
a=s.index("gd = G.guides"); b=s.index("part('blog', L(gd))")
s=s[:a]+r'''gd = """<section id="guides" class="px sv" style="max-width: 1240px; margin: 0 auto; padding: 140px 40px 0; box-sizing: border-box">
<div class="cols" style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px; margin-bottom: 40px">
<div>""" + G.h2('A new guide every Monday') + """<p style="margin: 16px 0 0; color: #8b9fa9; font-size: 17px"><?php echo esc_html( pn_year_count() ); ?> published this year, written for business owners rather than engineers.</p></div>
<a href="<?php echo esc_url( pn_url( 'blog' ) ); ?>" style="font-weight: 500; white-space: nowrap">Read the blog</a>
</div>
<div class="bgrid"><?php $pn_q = new WP_Query( array( 'posts_per_page' => 3, 'ignore_sticky_posts' => true, 'no_found_rows' => true ) ); while ( $pn_q->have_posts() ) : $pn_q->the_post(); pn_bcard(); endwhile; wp_reset_postdata(); ?></div>
</section>"""
'''+s[b:]
# blog page cards
rp("""<div class="plist">
<?php while ( $pn_q->have_posts() ) : $pn_q->the_post(); ?>
<a class="pitem" href="<?php the_permalink(); ?>"><time datetime="<?php echo esc_attr( get_the_date( 'c' ) ); ?>"><?php echo esc_html( get_the_date( 'j M Y' ) ); ?></time><span><h2><span><?php the_title(); ?></span></h2><p><?php echo esc_html( wp_trim_words( get_the_excerpt(), 26 ) ); ?></p></span></a>
<?php endwhile; wp_reset_postdata(); ?>
</div>""","""<div class="bgrid" style="margin-top: 48px">
<?php $pn_first = 1 === $pn_paged; while ( $pn_q->have_posts() ) : $pn_q->the_post(); pn_bcard( $pn_first ); $pn_first = false; endwhile; wp_reset_postdata(); ?>
</div>""")
open('build_v4.py','w').write(s); print('ok')
