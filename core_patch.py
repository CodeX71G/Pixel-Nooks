# Turns the old theme's functions.php into inc/core.php for the new theme.
import re
OLD='/home/claude/bk/th/themes/pixelnooks-updated_v3.5/functions.php'
s=open(OLD).read()
def rp(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
s=s[len("<?php\n"):] if s.startswith("<?php\n") else s
rp("function pixelnooks_setup() {","<?php\n/**\n * Back end carried over from Pixel Nooks 3.5: Dashboard pages (services, pricing, team,\n * reviews, messages, subscribers, SEO, maintenance, social), routes and form handlers.\n * Front-end parts were replaced by the new design.\n */\nif ( ! defined( 'ABSPATH' ) ) { exit; }\nfunction pixelnooks_setup() {")
rp("add_action('wp_enqueue_scripts', 'pixelnooks_scripts');","// old front-end assets are not loaded any more (new design in inc/front.php)")
rp("add_action('send_headers', 'pixelnooks_no_cache_headers');","// no-cache headers removed: pages can be cached by the browser again")
rp("add_filter('wp_resource_hints', 'pixelnooks_resource_hints', 10, 2);","// fonts are self-hosted now, no Google Fonts preconnect")
rp("""    add_rewrite_rule('^pricing/?$', 'index.php?pixelnooks_page=pricing', 'top');""","""    add_rewrite_rule('^pricing/?$', 'index.php?pixelnooks_page=pricing', 'top');
    add_rewrite_rule('^services/?$', 'index.php?pixelnooks_page=services', 'top');
    add_rewrite_rule('^blog/page/([0-9]+)/?$', 'index.php?pixelnooks_page=blog&paged=$matches[1]', 'top');""")
rp("$version = '3.5.0-pricing-page';","$version = '4.0.0-new-design';")
a=s.index("function pixelnooks_template_router($template) {"); b=s.index("add_filter('template_include', 'pixelnooks_template_router');")
s=s[:a]+"""function pixelnooks_template_router($template) {
    $page = get_query_var('pixelnooks_page');
    $map = array('about' => 'about', 'contact' => 'contact', 'blog' => 'blog', 'service' => 'service', 'pricing' => 'pricing', 'services' => 'services');
    if ($page && isset($map[$page])) {
        if ($page === 'service') {
            $all = pixelnooks_services();
            if (!isset($all[get_query_var('pixelnooks_service')])) {
                global $wp_query; $wp_query->set_404(); status_header(404);
                return get_404_template();
            }
        }
        status_header(200);
        return get_template_directory() . '/templates/' . $map[$page] . '.php';
    }
    return $template;
}
"""+s[b:]
# announcement bar: new markup in inc/front.php
rp("add_action('pixelnooks_before_site_shell', 'pixelnooks_render_announcement_bar');","// announcement bar is rendered by pn_announcement() in inc/front.php")
# contact form: website field, optional details
rp("""    $message = sanitize_textarea_field(wp_unslash($_POST['contact_message'] ?? ''));""","""    $message = sanitize_textarea_field(wp_unslash($_POST['contact_message'] ?? ''));
    $website = sanitize_text_field(wp_unslash($_POST['contact_website'] ?? ''));
    if (!empty($_POST['contact_hp'])) { $respond(true, 'Thank you.'); } // bot trap
    if ($website !== '') { $message = 'Website: ' . $website . ($message !== '' ? "\\n\\n" . $message : ''); }
    if ($message === '') { $message = '(no details given)'; }""")
open('/home/claude/v4/core.php','w').write(s)
print('core ok', len(s))
