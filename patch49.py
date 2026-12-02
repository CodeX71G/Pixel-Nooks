s=open('build_v4.py').read()
def rp(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rp("VER = '4.8.2'","VER = '4.9.0'")
# ---------- single post ----------
a=s.index("W('single.php', r\"\"\"<?php"); b=s.index("W('page.php', r\"\"\"")
NEW = r'''W('single.php', r"""<?php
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
'''
s=s[:a]+NEW+s[b:]
# ---------- author helpers + meta box ----------
rp("/** One line on what a team member looks after, from their role. */", r"""/** Who wrote a post: a team member picked in the editor, or the team. */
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
/** One line on what a team member looks after, from their role. */""")
# ---------- TOC active section JS ----------
rp("var ck = document.querySelectorAll('.clk');","""var tl = document.querySelectorAll('.tocs a');
if (tl.length && 'IntersectionObserver' in window) {
  var map = {}; tl.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
  var tio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { tl.forEach(function (a) { a.classList.remove('on'); }); var a = map[e.target.id]; if (a) a.classList.add('on'); } }); }, { rootMargin: '-20% 0px -70% 0px' });
  Object.keys(map).forEach(function (id) { var h = document.getElementById(id); if (h) tio.observe(h); });
}
var ck = document.querySelectorAll('.clk');""")
# ---------- quick cards: badge style markup ----------
rp('''QK = ("""<div class="qks stg">''','''QT = lambda t: '<span class="qkt">' + t + '</span>'
QK = ("""<div class="qks stg">''')
s=s.replace("""<a class="qk" href="<?php echo esc_url( $pn_latest ? get_permalink( $pn_latest ) : pn_url( 'blog' ) ); ?>">\"\"\" + QI(""","""<a class="qk qk1" href="<?php echo esc_url( $pn_latest ? get_permalink( $pn_latest ) : pn_url( 'blog' ) ); ?>"><span class="qkh">\"\"\" + QI(""",1)
s=s.replace("""+ \"\"\"<span class="qkl"><?php echo $pn_latest ? esc_html( 'New guide, ' . get_the_date( 'j F', $pn_latest ) ) : 'Guides'; ?></span><b>""","""+ \"\"\"<span class="qkl"><?php echo $pn_latest ? esc_html( 'New guide, ' . get_the_date( 'j F', $pn_latest ) ) : 'Guides'; ?></span>\"\"\" + QT('Blog') + \"\"\"</span><b>""",1)
s=s.replace("""<a class="qk" href="Contact.dc.html">\"\"\" + QI(""","""<a class="qk qk2" href="Contact.dc.html"><span class="qkh">\"\"\" + QI(""",1)
s=s.replace("""+ \"\"\"<span class="qkl">Free, no access needed</span><b>""","""+ \"\"\"<span class="qkl">No access needed</span>\"\"\" + QT('Free') + \"\"\"</span><b>""",1)
s=s.replace("""<a class="qk qke" href="Contact.dc.html">\"\"\" + QI(""","""<a class="qk qke" href="Contact.dc.html"><span class="qkh">\"\"\" + QI(""",1)
s=s.replace("""+ \"\"\"<span class="qkl">Emergency</span><b>""","""+ \"\"\"<span class="qkl">Emergency</span>\"\"\" + QT('Urgent') + \"\"\"</span><b>""",1)
assert s.count('class="qkh"')==3 and s.count("QT('")==3, (s.count('class="qkh"'), s.count("QT('"))
# ---------- CSS ----------
rp("/* staff badges */", r"""/* quick cards, badge style */
.qk{--ac:95,227,207;position:relative;overflow:hidden;padding:20px 22px 0!important;gap:12px!important;transform-origin:50% -24px}
.qk2{--ac:106,178,242}.qke{--ac:255,94,98}
.qk::before{content:'';position:absolute;left:0;right:0;top:0;height:3px;background:rgb(var(--ac));opacity:.9}
.qkh{display:flex;align-items:center;gap:10px}.qkh .qki{margin:0!important;flex:0 0 40px;background:rgba(var(--ac),.1)!important;color:rgb(var(--ac))!important}
.qkh .qkl{flex:1;min-width:0}
.qkt{padding:3px 9px;border-radius:999px;border:1px solid rgba(var(--ac),.4);color:rgb(var(--ac));font-size:12px;font-weight:500;white-space:nowrap}
.qk .qka{display:flex!important;justify-content:space-between;margin:auto -22px 0!important;padding:13px 22px!important;border-top:1px solid rgba(var(--ac),.18);background:rgba(var(--ac),.06);color:rgb(var(--ac))!important;transition:background .3s}
.qk .qka i{border-color:rgba(var(--ac),.5)!important}
.qk:hover{transform:none!important;animation:swing 1.1s ease;border-color:rgba(var(--ac),.5)!important}
.qk:hover .qka{background:rgba(var(--ac),.16)}.qk:hover .qka i{background:rgb(var(--ac))!important;color:#031015!important;transform:translateX(3px)}
.qke:hover .qka i{color:#fff!important}
html[data-theme=light] .qk1{--ac:11,143,138}html[data-theme=light] .qk2{--ac:30,110,190}html[data-theme=light] .qke{--ac:200,40,48}
@media (prefers-reduced-motion:reduce){.qk:hover{animation:none}}
/* post layout */
.pgrid{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;max-width:1120px;margin:0 auto;align-items:start}
.art2{min-width:0;max-width:740px}
.pmeta{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.pby{color:#8b9fa9}
.pstick{position:sticky;top:96px;display:flex;flex-direction:column;gap:14px}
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
/* staff badges */""")
open('build_v4.py','w').write(s); print('ok')
