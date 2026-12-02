<?php
/**
 * Back end carried over from Pixel Nooks 3.5: Dashboard pages (services, pricing, team,
 * reviews, messages, subscribers, SEO, maintenance, social), routes and form handlers.
 * Front-end parts were replaced by the new design.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
function pixelnooks_setup() {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('html5', array('search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script'));
    add_theme_support('site-icon');
    register_nav_menus(array('primary' => __('Primary Menu', 'pixelnooks')));

    // Custom logo support — change from Appearance > Customize > Site Identity
    add_theme_support('custom-logo', array(
        'height'      => 80,
        'width'       => 320,
        'flex-height' => true,
        'flex-width'  => true,
        'header-text' => array('site-title', 'site-description'),
    ));
}
add_action('after_setup_theme', 'pixelnooks_setup');

function pixelnooks_scripts() {
    $style_version = file_exists(get_stylesheet_directory() . '/style.css') ? (string) filemtime(get_stylesheet_directory() . '/style.css') : (string) time();
    $script_version = file_exists(get_template_directory() . '/js/main.js') ? (string) filemtime(get_template_directory() . '/js/main.js') : (string) time();
    wp_enqueue_style('pixelnooks-style', get_stylesheet_uri(), array(), $style_version);
    wp_enqueue_script('pixelnooks-script', get_template_directory_uri() . '/js/main.js', array(), $script_version, true);
    wp_localize_script('pixelnooks-script', 'pixelnooksAjax', array(
        'ajaxUrl' => admin_url('admin-ajax.php'),
        'nonce' => wp_create_nonce('pixelnooks_subscribe'),
    ));
}
// old front-end assets are not loaded any more (new design in inc/front.php)

// Prevent browsers/proxies/CDNs from caching stale HTML on key pages while the
// theme is actively being updated. This forces a fresh page (and fresh asset
// version query strings) on every load instead of serving an old cached copy.
function pixelnooks_no_cache_headers() {
    if (is_admin()) return;
    if (!headers_sent()) {
        header('Cache-Control: no-cache, no-store, must-revalidate, max-age=0');
        header('Pragma: no-cache');
        header('Expires: 0');
    }
}
// no-cache headers removed: pages can be cached by the browser again

// Load the main script with defer so it never blocks first paint.
function pixelnooks_defer_script_tag($tag, $handle) {
    if ($handle === 'pixelnooks-script') {
        return str_replace(' src', ' defer src', $tag);
    }
    return $tag;
}
add_filter('script_loader_tag', 'pixelnooks_defer_script_tag', 10, 2);

// Performance: remove default WordPress bloat most sites don't need.
function pixelnooks_performance_cleanup() {
    remove_action('wp_head', 'wp_generator');             // hides WP version (security + minor speed)
    remove_action('wp_head', 'wlwmanifest_link');          // unused Windows Live Writer link
    remove_action('wp_head', 'rsd_link');                  // unused remote publishing link
    remove_action('wp_head', 'print_emoji_detection_script', 7); // emoji JS most sites don't need
    remove_action('wp_print_styles', 'print_emoji_styles');
    remove_action('admin_print_scripts', 'print_emoji_detection_script');
    remove_action('admin_print_styles', 'print_emoji_styles');
}
add_action('init', 'pixelnooks_performance_cleanup');

// Preconnect to Google Fonts (if used) and the site's own origin for faster first load.
function pixelnooks_resource_hints($hints, $relation_type) {
    if ($relation_type === 'preconnect') {
        $hints[] = array('href' => 'https://fonts.gstatic.com', 'crossorigin' => true);
    }
    return $hints;
}
// fonts are self-hosted now, no Google Fonts preconnect

function pixelnooks_subscribers_table() {
    global $wpdb;
    return $wpdb->prefix . 'pixelnooks_subscribers';
}

// Contact form submissions table — populated from the Contact Us page form.
function pixelnooks_messages_table() {
    global $wpdb;
    return $wpdb->prefix . 'pixelnooks_messages';
}

function pixelnooks_create_messages_table() {
    global $wpdb;
    $table = pixelnooks_messages_table();
    $charset_collate = $wpdb->get_charset_collate();
    require_once ABSPATH . 'wp-admin/includes/upgrade.php';
    dbDelta("CREATE TABLE $table (
        id mediumint(9) NOT NULL AUTO_INCREMENT,
        name varchar(190) NOT NULL DEFAULT '',
        email varchar(190) NOT NULL DEFAULT '',
        subject varchar(190) NOT NULL DEFAULT '',
        message longtext NOT NULL,
        submitted_at datetime DEFAULT CURRENT_TIMESTAMP NOT NULL,
        is_read tinyint(1) NOT NULL DEFAULT 0,
        PRIMARY KEY  (id),
        KEY is_read (is_read)
    ) $charset_collate;");
}

function pixelnooks_create_subscribers_table() {
    global $wpdb;
    $table = pixelnooks_subscribers_table();
    $charset_collate = $wpdb->get_charset_collate();
    require_once ABSPATH . 'wp-admin/includes/upgrade.php';
    dbDelta("CREATE TABLE $table (
        id mediumint(9) NOT NULL AUTO_INCREMENT,
        email varchar(190) NOT NULL,
        subscribed_at datetime DEFAULT CURRENT_TIMESTAMP NOT NULL,
        PRIMARY KEY  (id),
        UNIQUE KEY email (email)
    ) $charset_collate;");
}

function pixelnooks_default_services() {
    return array(
        'server-management' => array(
            'title' => 'Server Management',
            'summary' => 'Linux, cloud, and VPS management for stable, secure infrastructure.',
            'price' => '',
            'details' => array('System updates and patching', 'Service monitoring and troubleshooting', 'Access control and SSH hardening', 'Resource usage review and cleanup'),
            'outcomes' => array('Fewer surprise outages', 'Cleaner access and permissions', 'Clearer maintenance routine'),
            'process' => array('Review current server state', 'Harden access and critical services', 'Monitor resources and service health'),
        ),
        'hosting-support' => array(
            'title' => 'Hosting Support',
            'summary' => 'Technical support for hosting clients, website owners, and growing online businesses.',
            'price' => '',
            'details' => array('DNS, SSL, email, and migration support', 'WordPress hosting troubleshooting', 'Control panel and server issue review', 'Clear support for non-technical teams'),
            'outcomes' => array('Faster issue resolution', 'Cleaner hosting handoffs', 'Less confusion for website owners'),
            'process' => array('Identify hosting issue source', 'Fix DNS, SSL, email, or site errors', 'Document the next safe steps'),
        ),
        'security-monitoring' => array(
            'title' => 'Security Monitoring',
            'summary' => '24/7 monitoring, suspicious activity review, and threat detection.',
            'price' => '',
            'details' => array('Uptime and threat alerts', 'Access and file-change review', 'Incident response guidance', 'Security reports and prevention planning'),
            'outcomes' => array('Earlier threat detection', 'Better attack visibility', 'Stronger prevention plan'),
            'process' => array('Watch uptime and security signals', 'Review suspicious changes', 'Escalate risks before downtime'),
        ),
        'backup-recovery' => array(
            'title' => 'Backup & Recovery',
            'summary' => 'Restore-ready backup planning for websites, databases, and business systems.',
            'price' => '',
            'details' => array('Backup schedule planning', 'Restore testing', 'Off-site backup guidance', 'Recovery support after outages or attacks'),
            'outcomes' => array('Restore-ready backups', 'Lower recovery panic', 'Clear retention and recovery path'),
            'process' => array('Map files, database, and retention needs', 'Set backup and off-site strategy', 'Test restores before emergencies'),
        ),
        'malware-ddos-protection' => array(
            'title' => 'Malware & DDoS Protection',
            'summary' => 'Malware cleanup, hardening, firewall guidance, and layered protection for websites under pressure.',
            'price' => '',
            'details' => array('Malware cleanup and forensic review', 'Firewall and hardening recommendations', 'DDoS mitigation planning', 'Recovery guidance after attack traffic or compromise'),
            'outcomes' => array('Cleaner compromised sites', 'Layered attack protection', 'Reduced repeat incidents'),
            'process' => array('Contain suspicious activity', 'Clean malware and review access', 'Harden rules and recovery plan'),
        ),
        'server-optimization' => array(
            'title' => 'Server Optimization',
            'summary' => 'Performance tuning for web servers, databases, PHP workers, and resource-heavy hosting stacks.',
            'price' => '',
            'details' => array('Web server and PHP tuning', 'Database and cache performance review', 'Resource bottleneck analysis', 'Optimization planning for traffic spikes'),
            'outcomes' => array('Faster server response', 'Cleaner resource usage', 'Better readiness for traffic spikes'),
            'process' => array('Measure real bottlenecks', 'Tune cache, PHP, and database settings', 'Review results and next improvements'),
        ),
    );
}

/**
 * Return the merged service list: defaults combined with any Dashboard
 * overrides (title / summary / price) saved by the admin. Keys that exist
 * only as saved overrides are ignored so the catalogue never breaks.
 */
function pixelnooks_services() {
    $defaults = pixelnooks_default_services();
    $overrides = get_option('pixelnooks_services_overrides', array());
    if (!is_array($overrides)) return $defaults;
    foreach ($defaults as $slug => $data) {
        if (!isset($overrides[$slug]) || !is_array($overrides[$slug])) continue;
        if (!empty($overrides[$slug]['title']))   $defaults[$slug]['title']   = $overrides[$slug]['title'];
        if (!empty($overrides[$slug]['summary'])) $defaults[$slug]['summary'] = $overrides[$slug]['summary'];
        // price may legitimately be empty string; render with currency symbol.
        if (isset($overrides[$slug]['price']) && $overrides[$slug]['price'] !== '') {
            $symbol = get_option('pixelnooks_currency_symbol', '$');
            $defaults[$slug]['price'] = $symbol . $overrides[$slug]['price'];
        }
        if (!empty($overrides[$slug]['price_hidden'])) {
            $defaults[$slug]['price_hidden'] = 1;
        }
    }
    return $defaults;
}

// Returns a readable currency label for the admin UI (e.g. "USD ($)").
function pixelnooks_currency_label() {
    $code = get_option('pixelnooks_currency_code', 'USD');
    $symbol = get_option('pixelnooks_currency_symbol', '$');
    return $code . ' (' . $symbol . ')';
}

function pixelnooks_register_routes() {
    add_rewrite_tag('%pixelnooks_page%', '([^&]+)');
    add_rewrite_tag('%pixelnooks_service%', '([^&]+)');
    add_rewrite_rule('^about-us/?$', 'index.php?pixelnooks_page=about', 'top');
    add_rewrite_rule('^contact-us/?$', 'index.php?pixelnooks_page=contact', 'top');
    add_rewrite_rule('^blog/?$', 'index.php?pixelnooks_page=blog', 'top');
    add_rewrite_rule('^services/([^/]+)/?$', 'index.php?pixelnooks_page=service&pixelnooks_service=$matches[1]', 'top');
    add_rewrite_rule('^pricing/?$', 'index.php?pixelnooks_page=pricing', 'top');
    add_rewrite_rule('^services/?$', 'index.php?pixelnooks_page=services', 'top');
    add_rewrite_rule('^blog/page/([0-9]+)/?$', 'index.php?pixelnooks_page=blog&paged=$matches[1]', 'top');
}
add_action('init', 'pixelnooks_register_routes');

function pixelnooks_maybe_flush_routes() {
    $version = '4.0.0-new-design';
    if (get_option('pixelnooks_routes_version') !== $version) {
        pixelnooks_register_routes();
        delete_option('rewrite_rules'); // force WordPress to fully rebuild rules, including core sitemap routes
        flush_rewrite_rules(true);
        update_option('pixelnooks_routes_version', $version);
    }
}
add_action('init', 'pixelnooks_maybe_flush_routes', 20);

// Safety net: explicitly confirm WordPress's built-in sitemap feature stays enabled.
// (Nothing in this theme disables it — this just guarantees it can never be
// accidentally turned off by a future plugin or setting without being obvious why.)
add_filter('wp_sitemaps_enabled', '__return_true');

function pixelnooks_template_router($template) {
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
add_filter('template_include', 'pixelnooks_template_router');

function pixelnooks_blog_seed_data() {
    return array(
        array(
            'slug' => 'early-malware-signs-wordpress',
            'title' => 'How to spot early malware signs on a WordPress website',
            'excerpt' => 'Unexpected redirects, unknown users, strange files, and SEO warnings can reveal malware before customers notice.',
            'content' => '<p>Malware rarely starts with a dramatic warning. Most compromises begin with small signals: a redirect that appears only sometimes, an unfamiliar administrator account, new PHP files inside uploads, or sudden search engine warnings.</p><p>Website owners should watch login activity, file changes, plugin updates, outbound email spikes, and analytics drops. These symptoms can appear before customers complain, which makes early review extremely valuable.</p><p>If something looks unusual, isolate the site, take a backup copy, scan the files, and review recent changes before overwriting evidence. A careful response helps identify how the issue happened and what needs to be hardened.</p><p>Pixel Nooks helps teams remove malicious files, review access, strengthen configuration, and build a monitoring plan so the same issue is less likely to return.</p>'
        ),
        array(
            'slug' => 'vps-monitoring-before-traffic-spikes',
            'title' => 'What to monitor on a VPS before traffic spikes',
            'excerpt' => 'CPU, memory, disk, PHP workers, database load, and logs show whether your VPS is ready for demand.',
            'content' => '<p>A VPS can feel healthy during normal traffic and still fail when a campaign, sale, or crawler spike arrives. Monitoring should cover CPU load, memory usage, disk I/O, network traffic, PHP workers, database slow queries, and web server error rates.</p><p>The goal is not to collect every possible metric. The goal is to know which resource becomes the bottleneck first and what action should be taken when it crosses a safe threshold.</p><p>Before a traffic spike, review caching, database indexes, queue workers, backup schedules, and log rotation. These checks reduce risk and make scaling decisions easier.</p><p>A prepared server is easier to scale, easier to troubleshoot, and much easier to recover when pressure increases suddenly.</p>'
        ),
        array(
            'slug' => 'why-backups-fail-without-restore-testing',
            'title' => 'Why backups fail when they are never tested',
            'excerpt' => 'Restore testing, off-site copies, and retention rules make backups useful when a real outage happens.',
            'content' => '<p>A backup is not a recovery plan until it has been restored successfully. Many businesses discover too late that their backup is incomplete, stored on the same server, corrupted, or missing the database version needed to bring the site back.</p><p>A stronger backup plan includes off-site copies, clear retention rules, database and file coverage, restore testing, and access control. Recovery time matters as much as backup frequency.</p><p>Testing also reveals operational issues: who has access, where credentials are stored, what order systems should be restored in, and how long the process takes.</p><p>Pixel Nooks recommends scheduled restore checks for business websites, especially e-commerce stores, client portals, and sites where downtime affects revenue.</p>'
        ),
        array(
            'slug' => 'server-optimization-basics-wordpress',
            'title' => 'Server optimization basics for faster WordPress sites',
            'excerpt' => 'Caching, PHP tuning, database cleanup, and plugin review can improve speed without rebuilding the site.',
            'content' => '<p>Fast WordPress performance usually comes from several practical improvements working together. Good caching reduces repeated work, tuned PHP settings prevent worker exhaustion, optimized databases keep queries efficient, and a lighter plugin stack lowers page generation time.</p><p>Start with measurement. Review real load times, server response time, slow queries, cache hit rate, and error logs. Then fix the bottleneck that actually affects users instead of chasing generic scores.</p><p>Common improvements include object caching, page caching, image optimization, database cleanup, cron review, and removing plugins that add heavy requests to every page.</p><p>For growing websites, performance tuning should be part of regular maintenance, not a one-time cleanup after customers notice a slowdown.</p>'
        ),
        array(
            'slug' => 'ddos-protection-online-businesses',
            'title' => 'How DDoS protection keeps online businesses available',
            'excerpt' => 'Layered filtering, CDN rules, and incident planning help websites remain reachable during abusive traffic spikes.',
            'content' => '<p>DDoS protection is about keeping legitimate visitors connected while filtering abusive traffic. A practical defense may include CDN rules, rate limiting, firewall policies, upstream filtering, and a response plan for sudden traffic surges.</p><p>Small businesses often wait until an attack begins before thinking about mitigation. That makes every decision harder. Prepare DNS access, provider contacts, cache rules, and emergency pages before an incident.</p><p>Good protection is layered. The hosting provider, CDN, firewall, application, and support team should all have a clear role so traffic can be controlled without taking the site offline unnecessarily.</p><p>Pixel Nooks helps businesses design layered protection that fits their hosting setup, traffic profile, and risk level.</p>'
        ),
    );
}

function pixelnooks_seed_blog_posts() {
    if (get_option('pixelnooks_seeded_posts_v3')) return;
    foreach (pixelnooks_blog_seed_data() as $post) {
        $existing = get_page_by_path($post['slug'], OBJECT, 'post');
        $post_data = array(
            'post_author' => 1,
            'post_status' => 'publish',
            'post_type' => 'post',
            'post_name' => $post['slug'],
            'post_title' => $post['title'],
            'post_excerpt' => $post['excerpt'],
            'post_content' => $post['content'],
        );
        if ($existing) {
            $post_data['ID'] = $existing->ID;
            wp_update_post($post_data);
        } else {
            wp_insert_post($post_data);
        }
    }
    update_option('pixelnooks_seeded_posts_v3', 1);
}
add_action('init', 'pixelnooks_seed_blog_posts', 30);

function pixelnooks_activate_theme() {
    pixelnooks_create_subscribers_table();
    pixelnooks_create_messages_table();
    pixelnooks_register_routes();
    flush_rewrite_rules();
    pixelnooks_seed_blog_posts();
    // Seed default team members if none exist yet
    if (!get_option('pixelnooks_team_members')) {
        update_option('pixelnooks_team_members', array(
            array('name' => 'Dhruv Kumar Bawa',   'role' => 'Junior Hosting Support Technician', 'country' => 'India',      'initials' => 'DK'),
            array('name' => 'Nisha Maya Gurung',   'role' => 'Technical Support Executive',       'country' => 'Nepal',      'initials' => 'NM'),
            array('name' => 'Javed Ahmed Reza',    'role' => 'Junior Web Security Specialist',    'country' => 'Pakistan',   'initials' => 'JA'),
            array('name' => 'Md. Ajmir Islam Apon','role' => 'Junior System Security Officer',    'country' => 'Bangladesh', 'initials' => 'MA'),
        ));
    }
}
add_action('after_switch_theme', 'pixelnooks_activate_theme');

function pixelnooks_save_subscriber($email) {
    if (!is_email($email)) return new WP_Error('invalid_email', 'Please enter a valid email address.');
    global $wpdb;
    pixelnooks_create_subscribers_table();
    $result = $wpdb->replace(pixelnooks_subscribers_table(), array('email' => sanitize_email($email), 'subscribed_at' => current_time('mysql')), array('%s', '%s'));
    if ($result === false) return new WP_Error('db_error', 'Subscription failed. Please try again.');
    return true;
}

function pixelnooks_handle_subscribe() {
    check_ajax_referer('pixelnooks_subscribe', 'nonce');
    $email = isset($_POST['email']) ? sanitize_email(wp_unslash($_POST['email'])) : '';
    $saved = pixelnooks_save_subscriber($email);
    if (is_wp_error($saved)) wp_send_json_error(array('message' => $saved->get_error_message()));
    wp_send_json_success(array('message' => 'Thank you. You are subscribed to Pixel Nooks updates.'));
}
add_action('wp_ajax_pixelnooks_subscribe', 'pixelnooks_handle_subscribe');
add_action('wp_ajax_nopriv_pixelnooks_subscribe', 'pixelnooks_handle_subscribe');

function pixelnooks_handle_subscribe_post() {
    $nonce = isset($_POST['pixelnooks_nonce']) ? sanitize_text_field(wp_unslash($_POST['pixelnooks_nonce'])) : '';
    if (!wp_verify_nonce($nonce, 'pixelnooks_subscribe_form')) wp_die('Security check failed.');
    $email = isset($_POST['email']) ? sanitize_email(wp_unslash($_POST['email'])) : '';
    $saved = pixelnooks_save_subscriber($email);
    $status = is_wp_error($saved) ? 'error' : 'success';
    wp_safe_redirect(add_query_arg('subscribed', $status, wp_get_referer() ?: home_url('/')));
    exit;
}
add_action('admin_post_pixelnooks_subscribe_post', 'pixelnooks_handle_subscribe_post');
add_action('admin_post_nopriv_pixelnooks_subscribe_post', 'pixelnooks_handle_subscribe_post');

function pixelnooks_admin_menu() {
    add_menu_page(
        'Pixel Nooks',
        'Pixel Nooks',
        'manage_options',
        'pixelnooks-settings',
        'pixelnooks_settings_page',
        'dashicons-admin-appearance',
        25
    );
    add_submenu_page('pixelnooks-settings', 'Theme Settings', 'Theme Settings',   'manage_options', 'pixelnooks-settings',     'pixelnooks_settings_page');
    add_submenu_page('pixelnooks-settings', 'Site Verification', 'Site Verification', 'manage_options', 'pixelnooks-verification', 'pixelnooks_verification_page');
    add_submenu_page('pixelnooks-settings', 'Reviews',       'Reviews',           'manage_options', 'pixelnooks-reviews',      'pixelnooks_reviews_page');
    add_submenu_page('pixelnooks-settings', 'Team Members',  'Team Members',      'manage_options', 'pixelnooks-team',         'pixelnooks_team_page');
    add_submenu_page('pixelnooks-settings', 'Blog',          'Blog',              'manage_options', 'pixelnooks-content',      'pixelnooks_content_page');
    add_submenu_page('pixelnooks-settings', 'Subscribers',   'Subscribers',       'manage_options', 'pixelnooks-subscribers',  'pixelnooks_subscribers_page');
    add_submenu_page('pixelnooks-settings', 'Contact Messages', 'Contact Messages', 'manage_options', 'pixelnooks-messages',     'pixelnooks_messages_page');
    add_submenu_page('pixelnooks-settings', 'Services',      'Services',          'manage_options', 'pixelnooks-services',     'pixelnooks_services_page');
    add_submenu_page('pixelnooks-settings', 'Pricing',       'Pricing',           'manage_options', 'pixelnooks-pricing',      'pixelnooks_pricing_page');
    add_submenu_page('pixelnooks-settings', 'Maintenance',   'Maintenance Mode',  'manage_options', 'pixelnooks-maintenance',  'pixelnooks_maintenance_page');
    add_submenu_page('pixelnooks-settings', 'Social & Announcement', 'Social & Announcement', 'manage_options', 'pixelnooks-social', 'pixelnooks_social_page');
}
add_action('admin_menu', 'pixelnooks_admin_menu');

function pixelnooks_save_settings() {
    if (!isset($_POST['pixelnooks_settings_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_settings_nonce'])), 'pixelnooks_save_settings') || !current_user_can('manage_options')) return;
    $logo_id = absint($_POST['pixelnooks_logo_id'] ?? 0);
    if ($logo_id > 0) {
        update_option('pixelnooks_logo_id', $logo_id);
        wp_safe_redirect(admin_url('admin.php?page=pixelnooks-settings&updated=1'));
    } else {
        delete_option('pixelnooks_logo_id');
        wp_safe_redirect(admin_url('admin.php?page=pixelnooks-settings&removed=1'));
    }
    exit;
}
add_action('admin_post_pixelnooks_save_settings', 'pixelnooks_save_settings');

function pixelnooks_save_seo_verification() {
    if (!isset($_POST['pixelnooks_seo_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_seo_nonce'])), 'pixelnooks_save_seo_verification') || !current_user_can('manage_options')) return;

    $raw_tag = isset($_POST['pixelnooks_verification_tags']) ? wp_unslash($_POST['pixelnooks_verification_tags']) : '';

    // Only allow <meta ...> tags through, stripped of anything else, as a safety measure
    // since this gets echoed raw into <head>. This blocks scripts/other HTML while still
    // allowing the standard verification tags Google, Bing, Pinterest, etc. ask site owners to paste.
    $lines = preg_split('/\r\n|\r|\n/', $raw_tag);
    $clean_lines = array();
    foreach ($lines as $line) {
        $line = trim($line);
        if ($line === '') continue;
        if (preg_match('/^<meta\s[^>]*>$/i', $line)) {
            $clean_lines[] = $line;
        }
    }
    $clean_tag = implode("\n", $clean_lines);

    update_option('pixelnooks_verification_tags', $clean_tag);
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-verification&seo_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_seo_verification', 'pixelnooks_save_seo_verification');

// Output the saved verification tag(s) in <head>, exactly as Google/Bing/etc. provide them.
function pixelnooks_output_verification_tags() {
    $tags = get_option('pixelnooks_verification_tags', '');
    if (!empty($tags)) {
        echo "\n<!-- Site verification tags (set from Dashboard > Pixel Nooks > Site Verification) -->\n";
        echo $tags . "\n";
    }
}
add_action('wp_head', 'pixelnooks_output_verification_tags', 0);

// ── Site Verification page ────────────────────────────────────────────────────
function pixelnooks_verification_page() {
    if (!current_user_can('manage_options')) return;
    $updated = isset($_GET['seo_updated']) && $_GET['seo_updated'] === '1';
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Site Verification
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Verification tag(s) saved.</strong></p></div><?php endif; ?>
        <div style="max-width:860px;margin-top:24px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
            <h2 style="margin-top:0;font-size:16px;border-bottom:1px solid #eee;padding-bottom:14px;margin-bottom:20px;">Google Search Console / Bing / Pinterest Verification</h2>
            <p style="color:#666;font-size:14px;margin-bottom:16px;">Paste the <code>&lt;meta ...&gt;</code> verification tag from Google Search Console, Bing Webmaster Tools, or any other service that uses "HTML tag" verification. It will be automatically added to every page's <code>&lt;head&gt;</code>.</p>
            <p style="color:#888;font-size:13px;background:#f6f7f7;border-left:3px solid #19aeb8;padding:10px 14px;margin-bottom:20px;">
                Example: <code>&lt;meta name="google-site-verification" content="abc123..." /&gt;</code><br>
                Multiple tags: paste one per line.
            </p>
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                <?php wp_nonce_field('pixelnooks_save_seo_verification', 'pixelnooks_seo_nonce'); ?>
                <input type="hidden" name="action" value="pixelnooks_save_seo_verification">
                <label style="display:grid;gap:6px;font-weight:600;margin-bottom:16px;">Verification Tag(s)
                    <textarea name="pixelnooks_verification_tags" rows="5" style="width:100%;font-family:monospace;font-size:13px;" placeholder='<meta name="google-site-verification" content="..." />'><?php echo esc_textarea(get_option('pixelnooks_verification_tags', '')); ?></textarea>
                </label>
                <input type="submit" class="button button-primary" value="Save Verification Tag" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
            </form>
        </div>
    </div>
    <?php
}

function pixelnooks_default_reviews() {
    return array();
}

function pixelnooks_get_reviews() {
    $saved = get_option('pixelnooks_home_reviews', array());
    if (!is_array($saved) || empty($saved)) return array();
    return array_values(array_filter($saved, function($r) {
        return !empty($r['name']) || !empty($r['quote']);
    }));
}

// Save reviews handler
function pixelnooks_save_reviews() {
    if (!isset($_POST['pixelnooks_reviews_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_reviews_nonce'])), 'pixelnooks_save_reviews') || !current_user_can('manage_options')) return;
    $raw = isset($_POST['pixelnooks_reviews']) && is_array($_POST['pixelnooks_reviews']) ? wp_unslash($_POST['pixelnooks_reviews']) : array();
    $clean = array();
    foreach ($raw as $item) {
        if (!is_array($item)) continue;
        $clean[] = array(
            'name'     => sanitize_text_field($item['name'] ?? ''),
            'role'     => sanitize_text_field($item['role'] ?? ''),
            'initials' => strtoupper(sanitize_text_field(substr($item['initials'] ?? '', 0, 3))),
            'quote'    => sanitize_textarea_field($item['quote'] ?? ''),
        );
    }
    update_option('pixelnooks_home_reviews', $clean);
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-reviews&reviews_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_reviews', 'pixelnooks_save_reviews');

// ── Reviews page ─────────────────────────────────────────────────────────────
function pixelnooks_reviews_page() {
    if (!current_user_can('manage_options')) return;
    $updated = isset($_GET['reviews_updated']) && $_GET['reviews_updated'] === '1';
    $reviews = pixelnooks_get_reviews();
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Reviews
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Reviews saved successfully.</strong></p></div><?php endif; ?>
        <div style="max-width:960px;margin-top:24px;">
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>" id="pn-reviews-form">
                <?php wp_nonce_field('pixelnooks_save_reviews', 'pixelnooks_reviews_nonce'); ?>
                <input type="hidden" name="action" value="pixelnooks_save_reviews">
                <div id="pn-reviews-list" style="display:grid;gap:16px;margin-bottom:20px;">
                    <?php foreach ($reviews as $i => $review) : ?>
                    <div class="pn-review-row" style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:20px 24px;position:relative;">
                        <button type="button" class="pn-delete-review" style="position:absolute;top:14px;right:14px;background:#d63638;color:#fff;border:none;border-radius:5px;padding:5px 12px;font-size:12px;font-weight:700;cursor:pointer;">Delete</button>
                        <div style="display:grid;gap:12px;grid-template-columns:1fr 1fr 90px;margin-bottom:12px;">
                            <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Name
                                <input type="text" name="pixelnooks_reviews[<?php echo $i; ?>][name]" value="<?php echo esc_attr($review['name']); ?>" style="width:100%;">
                            </label>
                            <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Role / Company
                                <input type="text" name="pixelnooks_reviews[<?php echo $i; ?>][role]" value="<?php echo esc_attr($review['role']); ?>" style="width:100%;">
                            </label>
                            <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Initials
                                <input type="text" maxlength="3" name="pixelnooks_reviews[<?php echo $i; ?>][initials]" value="<?php echo esc_attr($review['initials']); ?>" style="width:100%;">
                            </label>
                        </div>
                        <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Review Text
                            <textarea name="pixelnooks_reviews[<?php echo $i; ?>][quote]" rows="3" style="width:100%;"><?php echo esc_textarea($review['quote']); ?></textarea>
                        </label>
                    </div>
                    <?php endforeach; ?>
                </div>
                <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;">
                    <button type="button" id="pn-add-review" style="background:#fff;border:2px dashed #19aeb8;color:#19aeb8;border-radius:8px;padding:10px 20px;font-size:13px;font-weight:700;cursor:pointer;">+ Add New Review</button>
                    <input type="submit" class="button button-primary" value="Save All Reviews" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
                </div>
            </form>
        </div>
    </div>
    <script>
    (function(){
        var list = document.getElementById('pn-reviews-list');
        var count = list.querySelectorAll('.pn-review-row').length;
        document.getElementById('pn-add-review').addEventListener('click', function(){
            var i = count++;
            var div = document.createElement('div');
            div.className = 'pn-review-row';
            div.style.cssText = 'background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:20px 24px;position:relative;margin-top:0;';
            div.innerHTML = '<button type="button" class="pn-delete-review" style="position:absolute;top:14px;right:14px;background:#d63638;color:#fff;border:none;border-radius:5px;padding:5px 12px;font-size:12px;font-weight:700;cursor:pointer;">Delete</button>'
                + '<div style="display:grid;gap:12px;grid-template-columns:1fr 1fr 90px;margin-bottom:12px;">'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Name<input type="text" name="pixelnooks_reviews['+i+'][name]" style="width:100%;"></label>'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Role / Company<input type="text" name="pixelnooks_reviews['+i+'][role]" style="width:100%;"></label>'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Initials<input type="text" maxlength="3" name="pixelnooks_reviews['+i+'][initials]" style="width:100%;"></label>'
                + '</div>'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Review Text<textarea name="pixelnooks_reviews['+i+'][quote]" rows="3" style="width:100%;"></textarea></label>';
            list.appendChild(div);
            bindDelete(div.querySelector('.pn-delete-review'));
        });
        function bindDelete(btn){ btn.addEventListener('click', function(){ btn.closest('.pn-review-row').remove(); reindex(); }); }
        function reindex(){
            list.querySelectorAll('.pn-review-row').forEach(function(row, idx){
                row.querySelectorAll('input,textarea').forEach(function(el){
                    el.name = el.name.replace(/\[\d+\]/, '['+idx+']');
                });
            });
        }
        list.querySelectorAll('.pn-delete-review').forEach(bindDelete);
    })();
    </script>
    <?php
}

// ── Team Members ─────────────────────────────────────────────────────────────
function pixelnooks_get_team() {
    $saved = get_option('pixelnooks_team_members', array());
    if (!is_array($saved)) return array();
    return array_values($saved);
}

function pixelnooks_save_team() {
    if (!isset($_POST['pixelnooks_team_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_team_nonce'])), 'pixelnooks_save_team') || !current_user_can('manage_options')) return;
    $raw = isset($_POST['pixelnooks_team']) && is_array($_POST['pixelnooks_team']) ? wp_unslash($_POST['pixelnooks_team']) : array();
    $clean = array();
    foreach ($raw as $item) {
        if (!is_array($item)) continue;
        $name = sanitize_text_field($item['name'] ?? '');
        if (!$name) continue;
        $clean[] = array(
            'name'     => $name,
            'role'     => sanitize_text_field($item['role'] ?? ''),
            'country'  => sanitize_text_field($item['country'] ?? ''),
            'initials' => strtoupper(sanitize_text_field(substr($item['initials'] ?? '', 0, 3))),
        );
    }
    update_option('pixelnooks_team_members', $clean);
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-team&team_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_team', 'pixelnooks_save_team');

function pixelnooks_team_page() {
    if (!current_user_can('manage_options')) return;
    $updated = isset($_GET['team_updated']) && $_GET['team_updated'] === '1';
    $team = pixelnooks_get_team();
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Team Members
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Team members saved successfully.</strong></p></div><?php endif; ?>
        <p style="color:#666;font-size:14px;max-width:700px;">Team members added here will automatically appear on both the Homepage and the About Us page.</p>
        <div style="max-width:960px;margin-top:16px;">
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                <?php wp_nonce_field('pixelnooks_save_team', 'pixelnooks_team_nonce'); ?>
                <input type="hidden" name="action" value="pixelnooks_save_team">
                <div id="pn-team-list" style="display:grid;gap:14px;margin-bottom:20px;">
                    <?php foreach ($team as $i => $member) : ?>
                    <div class="pn-team-row" style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:18px 24px;position:relative;display:grid;gap:12px;grid-template-columns:1fr 1fr 1fr 90px 80px;align-items:end;">
                        <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Full Name
                            <input type="text" name="pixelnooks_team[<?php echo $i; ?>][name]" value="<?php echo esc_attr($member['name']); ?>" style="width:100%;" required>
                        </label>
                        <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Role / Title
                            <input type="text" name="pixelnooks_team[<?php echo $i; ?>][role]" value="<?php echo esc_attr($member['role']); ?>" style="width:100%;">
                        </label>
                        <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Country
                            <input type="text" name="pixelnooks_team[<?php echo $i; ?>][country]" value="<?php echo esc_attr($member['country']); ?>" style="width:100%;">
                        </label>
                        <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Initials
                            <input type="text" maxlength="3" name="pixelnooks_team[<?php echo $i; ?>][initials]" value="<?php echo esc_attr($member['initials']); ?>" style="width:100%;">
                        </label>
                        <div style="padding-bottom:2px;">
                            <button type="button" class="pn-delete-team" style="background:#d63638;color:#fff;border:none;border-radius:5px;padding:7px 14px;font-size:12px;font-weight:700;cursor:pointer;width:100%;">Delete</button>
                        </div>
                    </div>
                    <?php endforeach; ?>
                </div>
                <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;">
                    <button type="button" id="pn-add-team" style="background:#fff;border:2px dashed #19aeb8;color:#19aeb8;border-radius:8px;padding:10px 20px;font-size:13px;font-weight:700;cursor:pointer;">+ Add Team Member</button>
                    <input type="submit" class="button button-primary" value="Save Team" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
                </div>
            </form>
        </div>
    </div>
    <script>
    (function(){
        var list = document.getElementById('pn-team-list');
        var count = list.querySelectorAll('.pn-team-row').length;
        document.getElementById('pn-add-team').addEventListener('click', function(){
            var i = count++;
            var div = document.createElement('div');
            div.className = 'pn-team-row';
            div.style.cssText = 'background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:18px 24px;position:relative;display:grid;gap:12px;grid-template-columns:1fr 1fr 1fr 90px 80px;align-items:end;';
            div.innerHTML = '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Full Name<input type="text" name="pixelnooks_team['+i+'][name]" style="width:100%;" required></label>'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Role / Title<input type="text" name="pixelnooks_team['+i+'][role]" style="width:100%;"></label>'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Country<input type="text" name="pixelnooks_team['+i+'][country]" style="width:100%;"></label>'
                + '<label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Initials<input type="text" maxlength="3" name="pixelnooks_team['+i+'][initials]" style="width:100%;"></label>'
                + '<div style="padding-bottom:2px;"><button type="button" class="pn-delete-team" style="background:#d63638;color:#fff;border:none;border-radius:5px;padding:7px 14px;font-size:12px;font-weight:700;cursor:pointer;width:100%;">Delete</button></div>';
            list.appendChild(div);
            bindDelete(div.querySelector('.pn-delete-team'));
        });
        function bindDelete(btn){ btn.addEventListener('click', function(){ btn.closest('.pn-team-row').remove(); reindex(); }); }
        function reindex(){
            list.querySelectorAll('.pn-team-row').forEach(function(row, idx){
                row.querySelectorAll('input').forEach(function(el){
                    el.name = el.name.replace(/\[\d+\]/, '['+idx+']');
                });
            });
        }
        list.querySelectorAll('.pn-delete-team').forEach(bindDelete);
    })();
    </script>
    <?php
}

function pixelnooks_quick_blog_post() {
    if (!isset($_POST['pixelnooks_blog_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_blog_nonce'])), 'pixelnooks_quick_blog_post') || !current_user_can('publish_posts')) return;
    $title = sanitize_text_field(wp_unslash($_POST['pixelnooks_blog_title'] ?? ''));
    $excerpt = sanitize_textarea_field(wp_unslash($_POST['pixelnooks_blog_excerpt'] ?? ''));
    $content = wp_kses_post(wp_unslash($_POST['pixelnooks_blog_content'] ?? ''));
    if (!$title || !$content) {
        wp_safe_redirect(admin_url('admin.php?page=pixelnooks-content&blog_error=1'));
        exit;
    }
    $post_id = wp_insert_post(array(
        'post_type'    => 'post',
        'post_status'  => 'publish',
        'post_title'   => $title,
        'post_excerpt' => $excerpt,
        'post_content' => wpautop($content),
    ));
    $redirect = is_wp_error($post_id)
        ? admin_url('admin.php?page=pixelnooks-content&blog_error=1')
        : admin_url('admin.php?page=pixelnooks-content&blog_created=1');
    wp_safe_redirect($redirect);
    exit;
}
add_action('admin_post_pixelnooks_quick_blog_post', 'pixelnooks_quick_blog_post');

function pixelnooks_admin_scripts($hook) {
    if (strpos($hook, 'pixelnooks') === false) return;
    wp_enqueue_media();
    wp_enqueue_script('pixelnooks-admin', get_template_directory_uri() . '/js/admin.js', array('jquery'), '1.0', true);
}
add_action('admin_enqueue_scripts', 'pixelnooks_admin_scripts');

function pixelnooks_settings_page() {
    if (!current_user_can('manage_options')) return;
    $logo_id  = (int) get_option('pixelnooks_logo_id', 0);
    $logo_url = $logo_id ? wp_get_attachment_image_url($logo_id, 'medium') : '';
    $updated  = isset($_GET['updated']) && $_GET['updated'] === '1';
    $removed  = isset($_GET['removed']) && $_GET['removed'] === '1';
    $reviews = pixelnooks_get_reviews();
    $reviews_updated = isset($_GET['reviews_updated']) && $_GET['reviews_updated'] === '1';
    $blog_created = isset($_GET['blog_created']) && $_GET['blog_created'] === '1';
    $blog_error = isset($_GET['blog_error']) && $_GET['blog_error'] === '1';
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Theme Settings
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Logo updated successfully.</strong></p></div><?php endif; ?>
        <?php if ($removed): ?><div class="notice notice-success is-dismissible"><p><strong>Logo removed. Default logo is now active.</strong></p></div><?php endif; ?>
        <div style="max-width:860px;margin-top:24px;display:grid;gap:22px;">
            <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
                <h2 style="margin-top:0;font-size:16px;border-bottom:1px solid #eee;padding-bottom:14px;margin-bottom:20px;">Site Logo</h2>
                <p style="color:#666;margin-bottom:20px;font-size:14px;">Logo টি Header এবং Footer দুই জায়গাতেই দেখাবে। PNG বা SVG transparent background হলে সবচেয়ে ভালো।</p>
                <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                    <?php wp_nonce_field('pixelnooks_save_settings', 'pixelnooks_settings_nonce'); ?>
                    <input type="hidden" name="action" value="pixelnooks_save_settings">
                    <input type="hidden" name="pixelnooks_logo_id" id="pixelnooks_logo_id" value="<?php echo esc_attr($logo_id); ?>">
                    <div id="logo-preview-wrap" style="margin-bottom:18px;<?php echo $logo_url ? '' : 'display:none;'; ?>">
                        <div style="background:#f6f7f7;border:1px solid #ddd;border-radius:6px;display:inline-block;padding:14px 20px;margin-bottom:10px;">
                            <img id="logo-preview-img" src="<?php echo esc_url($logo_url); ?>" style="max-height:64px;max-width:280px;display:block;object-fit:contain;" alt="Current logo">
                        </div>
                    </div>
                    <div style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:24px;">
                        <button type="button" id="upload-logo-btn" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);color:#fff;border:none;border-radius:6px;padding:9px 18px;font-size:13px;font-weight:700;cursor:pointer;">
                            <?php echo $logo_url ? 'Change Logo' : 'Upload Logo'; ?>
                        </button>
                        <button type="button" id="remove-logo-btn" style="background:#fff;color:#d63638;border:1px solid #d63638;border-radius:6px;padding:9px 18px;font-size:13px;font-weight:700;cursor:pointer;<?php echo $logo_url ? '' : 'display:none;'; ?>">
                            Remove Logo
                        </button>
                    </div>
                    <input type="submit" class="button button-primary" value="Save Logo" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
                </form>
            </div>
            <div style="background:#f6f7f7;border:1px solid #c3c4c7;border-radius:8px;padding:20px 24px;">
                <h2 style="margin-top:0;font-size:15px;margin-bottom:12px;">Other Settings</h2>
                <div style="display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));">
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-verification')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">🔍 Site Verification</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-reviews')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">⭐ Reviews</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-team')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">👥 Team Members</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-content')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">✍️ Blog</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-subscribers')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">📧 Subscribers</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-messages')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">💬 Contact Messages</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-services')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">🛠️ Services</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-pricing')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">💰 Pricing</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-maintenance')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">🚧 Maintenance Mode</a>
                    <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-social')); ?>" style="background:#fff;border:1px solid #c3c4c7;border-radius:7px;padding:14px 18px;text-decoration:none;color:#1d2327;font-weight:600;font-size:13px;display:flex;align-items:center;gap:8px;">🔗 Social & Announcement</a>
                </div>
            </div>
        </div>
    </div>
    <?php
}


// ── Blog page ─────────────────────────────────────────────────────────────────
function pixelnooks_content_page() {
    if (!current_user_can('manage_options')) return;
    $blog_created = isset($_GET['blog_created']) && $_GET['blog_created'] === '1';
    $blog_error   = isset($_GET['blog_error'])   && $_GET['blog_error']   === '1';
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Blog
        </h1>
        <?php if ($blog_created): ?><div class="notice notice-success is-dismissible"><p><strong>Blog post published successfully.</strong></p></div><?php endif; ?>
        <?php if ($blog_error): ?><div class="notice notice-error is-dismissible"><p><strong>Please add a title and content before publishing.</strong></p></div><?php endif; ?>
        <div style="max-width:860px;margin-top:24px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
            <h2 style="margin-top:0;font-size:16px;border-bottom:1px solid #eee;padding-bottom:14px;margin-bottom:20px;">Quick Blog Post</h2>
            <p style="color:#666;font-size:14px;margin-bottom:20px;">Publish a new blog post directly. For full editing options (images, scheduling, formatting), use <a href="<?php echo esc_url(admin_url('post-new.php')); ?>">Dashboard → Posts → Add New</a>.</p>
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                <?php wp_nonce_field('pixelnooks_quick_blog_post', 'pixelnooks_blog_nonce'); ?>
                <input type="hidden" name="action" value="pixelnooks_quick_blog_post">
                <label style="display:grid;gap:6px;font-weight:600;margin-bottom:14px;">Post Title
                    <input type="text" name="pixelnooks_blog_title" required style="width:100%;">
                </label>
                <label style="display:grid;gap:6px;font-weight:600;margin-bottom:14px;">Post Content
                    <textarea name="pixelnooks_blog_content" rows="10" required style="width:100%;"></textarea>
                </label>
                <input type="submit" class="button button-primary" value="Publish Post" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
            </form>
        </div>
    </div>
    <?php
}

function pixelnooks_subscribers_page() {
    global $wpdb;
    pixelnooks_create_subscribers_table();
    $subscribers = $wpdb->get_results('SELECT email, subscribed_at FROM ' . pixelnooks_subscribers_table() . ' ORDER BY subscribed_at DESC LIMIT 500');
    echo '<div class="wrap"><h1>Pixel Nooks Subscribers</h1><p>Emails collected from the website newsletter form.</p><table class="widefat striped"><thead><tr><th>Email</th><th>Subscribed At</th></tr></thead><tbody>';
    if ($subscribers) {
        foreach ($subscribers as $subscriber) echo '<tr><td>' . esc_html($subscriber->email) . '</td><td>' . esc_html($subscriber->subscribed_at) . '</td></tr>';
    } else {
        echo '<tr><td colspan="2">No subscribers yet.</td></tr>';
    }
    echo '</tbody></table></div>';
}

function pixelnooks_notify_subscribers($new_status, $old_status, $post) {
    if ($old_status === 'publish' || $new_status !== 'publish' || $post->post_type !== 'post') return;
    global $wpdb;
    pixelnooks_create_subscribers_table();
    $emails = $wpdb->get_col('SELECT email FROM ' . pixelnooks_subscribers_table());
    if (!$emails) return;
    $subject = 'New Pixel Nooks blog: ' . get_the_title($post);
    $message = "A new Pixel Nooks blog post is live:\n\n" . get_the_title($post) . "\n" . get_permalink($post) . "\n\nThanks for subscribing.";
    foreach ($emails as $email) wp_mail($email, $subject, $message);
}
add_action('transition_post_status', 'pixelnooks_notify_subscribers', 10, 3);

// ════════════════════════════════════════════════════════════════════════════
// CONTACT FORM SUBMISSIONS
// ════════════════════════════════════════════════════════════════════════════

// Handle the public Contact Us form submission (works for logged-in + guests).
function pixelnooks_handle_contact_form() {
    $is_ajax = !empty($_SERVER['HTTP_X_REQUESTED_WITH']) && strtolower($_SERVER['HTTP_X_REQUESTED_WITH']) === 'xmlhttprequest';
    $referer = wp_get_referer() ?: home_url('/contact-us/');

    // Respond either as JSON (AJAX) or redirect (no-JS fallback).
    $respond = function ($success, $message, $name = '') use ($is_ajax, $referer) {
        if ($is_ajax) {
            if ($success) wp_send_json_success(array('message' => $message, 'name' => $name));
            wp_send_json_error(array('message' => $message));
        }
        wp_safe_redirect(add_query_arg('contact', $success ? 'success' : 'error', $referer));
        exit;
    };

    $nonce = isset($_POST['pixelnooks_contact_nonce']) ? sanitize_text_field(wp_unslash($_POST['pixelnooks_contact_nonce'])) : '';
    if (!wp_verify_nonce($nonce, 'pixelnooks_contact_form')) {
        $respond(false, 'Security check failed. Please refresh the page and try again.');
    }

    $name    = sanitize_text_field(wp_unslash($_POST['contact_name'] ?? ''));
    $email   = sanitize_email(wp_unslash($_POST['contact_email'] ?? ''));
    $subject = sanitize_text_field(wp_unslash($_POST['contact_subject'] ?? ''));
    $message = sanitize_textarea_field(wp_unslash($_POST['contact_message'] ?? ''));
    $website = sanitize_text_field(wp_unslash($_POST['contact_website'] ?? ''));
    if (!empty($_POST['contact_hp'])) { $respond(true, 'Thank you.'); } // bot trap
    if ($website !== '') { $message = 'Website: ' . $website . ($message !== '' ? "\n\n" . $message : ''); }
    if ($message === '') { $message = '(no details given)'; }

    if (!$name || !is_email($email) || !$message) {
        $missing = array();
        if (!$name)    $missing[] = 'name';
        if (!is_email($email)) $missing[] = 'email';
        if (!$message) $missing[] = 'message';
        $respond(false, 'Please fill in all required fields: ' . implode(', ', $missing) . '.');
    }

    global $wpdb;
    pixelnooks_create_messages_table();
    $inserted = $wpdb->insert(
        pixelnooks_messages_table(),
        array(
            'name'    => $name,
            'email'   => $email,
            'subject' => $subject,
            'message' => $message,
        ),
        array('%s', '%s', '%s', '%s')
    );

    if (!$inserted) {
        $respond(false, 'Something went wrong while sending your message. Please try again.');
    }

    // Notify the site admin about the new message.
    $to      = get_option('admin_email');
    $subj    = '[Pixel Nooks Contact] ' . ($subject ? $subject : '(no subject)');
    $body    = "New contact form submission:\n\nName: $name\nEmail: $email\nSubject: $subject\n\nMessage:\n$message\n";
    $headers = array('Reply-To: ' . $name . ' <' . $email . '>');
    @wp_mail($to, $subj, $body, $headers);

    $respond(true, "Thank you! Your message has been received. Our team will get back to you, usually within one business day.", $name);
}
add_action('admin_post_pixelnooks_contact_form', 'pixelnooks_handle_contact_form');
add_action('admin_post_nopriv_pixelnooks_contact_form', 'pixelnooks_handle_contact_form');

// Admin: list / view / delete / mark-read contact messages.
function pixelnooks_messages_page() {
    if (!current_user_can('manage_options')) return;
    global $wpdb;
    pixelnooks_create_messages_table();

    $view_id = isset($_GET['view']) ? absint($_GET['view']) : 0;

    // Single message view.
    if ($view_id > 0) {
        $wpdb->update(pixelnooks_messages_table(), array('is_read' => 1), array('id' => $view_id), array('%d'), array('%d'));
        $msg = $wpdb->get_row($wpdb->prepare('SELECT * FROM ' . pixelnooks_messages_table() . ' WHERE id = %d', $view_id));
        echo '<div class="wrap">';
        echo '<h1><a href="' . esc_url(admin_url('admin.php?page=pixelnooks-messages')) . '" style="text-decoration:none;">&#8592;</a> Contact Message</h1>';
        if (!$msg) {
            echo '<p>Message not found.</p></div>';
            return;
        }
        echo '<div style="max-width:760px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:24px 30px;">';
        echo '<p><strong>From:</strong> ' . esc_html($msg->name) . ' &lt;' . esc_html($msg->email) . '&gt;</p>';
        echo '<p><strong>Subject:</strong> ' . esc_html($msg->subject ?: '(no subject)') . '</p>';
        echo '<p><strong>Received:</strong> ' . esc_html($msg->submitted_at) . '</p>';
        echo '<hr><p style="white-space:pre-wrap;font-size:14px;line-height:1.6;">' . esc_html($msg->message) . '</p>';
        echo '<p style="margin-top:24px;">';
        echo '<a class="button" href="mailto:' . esc_attr($msg->email) . '">Reply by email</a> ';
        echo '<a class="button" href="' . esc_url(admin_url('admin-post.php?action=pixelnooks_delete_message&id=' . $msg->id . '&_wpnonce=' . wp_create_nonce('pixelnooks_delete_message'))) . '" style="color:#d63638;" onclick="return confirm(\'Delete this message permanently?\')">Delete</a>';
        echo '</p></div></div>';
        return;
    }

    $deleted = isset($_GET['deleted']) && $_GET['deleted'] === '1';
    $messages = $wpdb->get_results('SELECT * FROM ' . pixelnooks_messages_table() . ' ORDER BY submitted_at DESC LIMIT 500');
    $unread = (int) $wpdb->get_var('SELECT COUNT(*) FROM ' . pixelnooks_messages_table() . ' WHERE is_read = 0');

    echo '<div class="wrap">';
    echo '<h1>Pixel Nooks — Contact Messages</h1>';
    if ($deleted) echo '<div class="notice notice-success is-dismissible"><p>Message deleted.</p></div>';
    echo '<p>Messages submitted through the Contact Us page. <strong>' . $unread . '</strong> unread.</p>';
    echo '<table class="widefat striped"><thead><tr><th width="40">ID</th><th>Name</th><th>Email</th><th>Subject</th><th>Received</th><th width="90">Status</th><th width="160">Action</th></tr></thead><tbody>';
    if ($messages) {
        foreach ($messages as $m) {
            $status_label = $m->is_read ? '<span style="color:#888;">Read</span>' : '<strong style="color:#d63638;">New</strong>';
            echo '<tr style="cursor:pointer;" onclick="window.location=\'' . esc_url(admin_url('admin.php?page=pixelnooks-messages&view=' . $m->id)) . '\'" onmouseover="this.style.background=\'#f6f7f7\'" onmouseout="this.style.background=\'\'">';
            echo '<td>' . esc_html($m->id) . '</td>';
            echo '<td>' . esc_html($m->name) . '</td>';
            echo '<td>' . esc_html($m->email) . '</td>';
            echo '<td>' . esc_html($m->subject ?: '(no subject)') . '</td>';
            echo '<td>' . esc_html($m->submitted_at) . '</td>';
            echo '<td>' . $status_label . '</td>';
            echo '<td><a class="button button-small" href="' . esc_url(admin_url('admin.php?page=pixelnooks-messages&view=' . $m->id)) . '">View</a> ';
            echo '<a class="button button-small" style="color:#d63638;" href="' . esc_url(admin_url('admin-post.php?action=pixelnooks_delete_message&id=' . $m->id . '&_wpnonce=' . wp_create_nonce('pixelnooks_delete_message'))) . '" onclick="event.stopPropagation();return confirm(\'Delete this message?\')">Delete</a></td>';
            echo '</tr>';
        }
    } else {
        echo '<tr><td colspan="7">No contact messages yet.</td></tr>';
    }
    echo '</tbody></table></div>';
}

function pixelnooks_delete_message() {
    if (!current_user_can('manage_options') || !isset($_GET['_wpnonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_GET['_wpnonce'])), 'pixelnooks_delete_message')) wp_die('Security check failed.');
    global $wpdb;
    $id = absint($_GET['id'] ?? 0);
    if ($id > 0) {
        $wpdb->delete(pixelnooks_messages_table(), array('id' => $id), array('%d'));
    }
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-messages&deleted=1'));
    exit;
}
add_action('admin_post_pixelnooks_delete_message', 'pixelnooks_delete_message');

// ════════════════════════════════════════════════════════════════════════════
// SERVICES MANAGEMENT
// ════════════════════════════════════════════════════════════════════════════

function pixelnooks_save_services() {
    if (!isset($_POST['pixelnooks_services_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_services_nonce'])), 'pixelnooks_save_services') || !current_user_can('manage_options')) return;
    $raw = isset($_POST['pixelnooks_services']) && is_array($_POST['pixelnooks_services']) ? wp_unslash($_POST['pixelnooks_services']) : array();
    $defaults  = pixelnooks_default_services();
    $existing  = get_option('pixelnooks_services_overrides', array());
    if (!is_array($existing)) $existing = array();

    $clean = array();
    foreach ($defaults as $slug => $default) {
        $item    = isset($raw[$slug]) && is_array($raw[$slug]) ? $raw[$slug] : array();
        $title   = sanitize_text_field($item['title'] ?? '');
        $summary = sanitize_textarea_field($item['summary'] ?? '');
        // Pricing fields are managed on the Pricing dashboard page — keep whatever is already saved there untouched.
        $price        = isset($existing[$slug]['price']) ? $existing[$slug]['price'] : '';
        $price_hidden = !empty($existing[$slug]['price_hidden']) ? 1 : 0;
        // Keep override only if something is customized.
        if ($title === $default['title'] && $summary === $default['summary'] && $price === '' && $price_hidden === 0) {
            continue;
        }
        $clean[$slug] = array(
            'title'        => $title ?: $default['title'],
            'summary'      => $summary ?: $default['summary'],
            'price'        => $price,
            'price_hidden' => $price_hidden,
        );
    }
    update_option('pixelnooks_services_overrides', $clean);
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-services&services_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_services', 'pixelnooks_save_services');

function pixelnooks_services_page() {
    if (!current_user_can('manage_options')) return;
    $updated = isset($_GET['services_updated']) && $_GET['services_updated'] === '1';
    $defaults   = pixelnooks_default_services();
    $services   = pixelnooks_services(); // merged with overrides
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Services
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Services saved successfully.</strong> Changes are now live on the website.</p></div><?php endif; ?>
        <p style="color:#666;font-size:14px;max-width:760px;">Edit each service's <strong>name</strong> and <strong>description</strong>. Leave any field blank to keep using its default value. Pricing for these services is managed on the <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-pricing')); ?>">Pricing</a> page.</p>
        <div style="max-width:1000px;margin-top:16px;">
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                <?php wp_nonce_field('pixelnooks_save_services', 'pixelnooks_services_nonce'); ?>
                <input type="hidden" name="action" value="pixelnooks_save_services">

                <div style="display:grid;gap:16px;">
                    <?php foreach ($defaults as $slug => $default) :
                        $current = isset($services[$slug]) ? $services[$slug] : $default;
                        $is_changed = (isset($services[$slug]['title']) && $services[$slug]['title'] !== $default['title'])
                                   || (isset($services[$slug]['summary']) && $services[$slug]['summary'] !== $default['summary']);
                    ?>
                    <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:22px 26px;border-left:4px solid #19aeb8;">
                        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
                            <h2 style="margin:0;font-size:15px;">Service slug: <code><?php echo esc_html($slug); ?></code></h2>
                            <?php if ($is_changed): ?><span style="background:#e7f7f9;color:#0a5a78;border-radius:12px;padding:3px 10px;font-size:11px;font-weight:700;">CUSTOMIZED</span><?php endif; ?>
                        </div>
                        <div style="display:grid;gap:14px;">
                            <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Service Name
                                <input type="text" name="pixelnooks_services[<?php echo esc_attr($slug); ?>][title]" value="<?php echo esc_attr($current['title']); ?>" style="width:100%;max-width:500px;">
                            </label>
                            <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Description
                                <textarea name="pixelnooks_services[<?php echo esc_attr($slug); ?>][summary]" rows="3" style="width:100%;"><?php echo esc_textarea($current['summary']); ?></textarea>
                            </label>
                        </div>
                    </div>
                    <?php endforeach; ?>
                </div>
                <p style="margin-top:20px;">
                    <input type="submit" class="button button-primary" value="Save Services" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
                    <a class="button" href="<?php echo esc_url(admin_url('admin-post.php?action=pixelnooks_reset_services&_wpnonce=' . wp_create_nonce('pixelnooks_reset_services'))); ?>" style="color:#d63638;margin-left:8px;" onclick="return confirm('Reset ALL services back to their default values? This removes all your customizations.');">Reset All to Defaults</a>
                </p>
            </form>
        </div>
    </div>
    <?php
}

function pixelnooks_reset_services() {
    if (!current_user_can('manage_options') || !isset($_GET['_wpnonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_GET['_wpnonce'])), 'pixelnooks_reset_services')) wp_die('Security check failed.');
    // Only clear name/description customizations — prices live on the Pricing page and are kept.
    $existing = get_option('pixelnooks_services_overrides', array());
    if (is_array($existing)) {
        $clean = array();
        foreach ($existing as $slug => $item) {
            if (!is_array($item)) continue;
            $price        = isset($item['price']) ? $item['price'] : '';
            $price_hidden = !empty($item['price_hidden']) ? 1 : 0;
            if ($price === '' && $price_hidden === 0) continue;
            $clean[$slug] = array('title' => '', 'summary' => '', 'price' => $price, 'price_hidden' => $price_hidden);
        }
        update_option('pixelnooks_services_overrides', $clean);
    }
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-services&services_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_reset_services', 'pixelnooks_reset_services');

// ════════════════════════════════════════════════════════════════════════════
// MAINTENANCE MODE
// ════════════════════════════════════════════════════════════════════════════

function pixelnooks_save_maintenance() {
    if (!isset($_POST['pixelnooks_maintenance_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_maintenance_nonce'])), 'pixelnooks_save_maintenance') || !current_user_can('manage_options')) return;
    $enabled  = isset($_POST['pixelnooks_maintenance_enabled']) ? 1 : 0;
    $title    = sanitize_text_field(wp_unslash($_POST['pixelnooks_maintenance_title'] ?? ''));
    $message  = sanitize_textarea_field(wp_unslash($_POST['pixelnooks_maintenance_message'] ?? ''));
    $show_login = isset($_POST['pixelnooks_maintenance_show_login']) ? 1 : 0;
    update_option('pixelnooks_maintenance_enabled', $enabled);
    update_option('pixelnooks_maintenance_title', $title);
    update_option('pixelnooks_maintenance_message', $message);
    update_option('pixelnooks_maintenance_show_login', $show_login);
    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-maintenance&maintenance_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_maintenance', 'pixelnooks_save_maintenance');

function pixelnooks_maintenance_page() {
    if (!current_user_can('manage_options')) return;
    $updated    = isset($_GET['maintenance_updated']) && $_GET['maintenance_updated'] === '1';
    $enabled    = (int) get_option('pixelnooks_maintenance_enabled', 0);
    $title      = get_option('pixelnooks_maintenance_title', '');
    $message    = get_option('pixelnooks_maintenance_message', '');
    $show_login = (int) get_option('pixelnooks_maintenance_show_login', 1);
    if (empty($title))   $title   = 'We\'ll be right back';
    if (empty($message)) $message = 'Pixel Nooks is currently performing scheduled maintenance to improve your experience. Please check back shortly.';
    $is_on = $enabled === 1;
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Maintenance Mode
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Maintenance settings saved.</strong></p></div><?php endif; ?>

        <?php if ($is_on): ?>
        <div class="notice notice-warning" style="border-left:4px solid #f2b84b;"><p><span class="dashicons dashicons-warning" style="color:#f2b84b;vertical-align:middle;"></span> <strong>Maintenance Mode is currently ACTIVE.</strong> Visitors see the maintenance page. Logged-in administrators can still view the site normally.</p></div>
        <?php else: ?>
        <div class="notice notice-info"><p>Maintenance Mode is currently <strong>OFF</strong>. Turn it on below when updating or fixing the site.</p></div>
        <?php endif; ?>

        <div style="max-width:760px;margin-top:20px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
            <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
                <?php wp_nonce_field('pixelnooks_save_maintenance', 'pixelnooks_maintenance_nonce'); ?>
                <input type="hidden" name="action" value="pixelnooks_save_maintenance">

                <label style="display:flex;align-items:center;gap:10px;font-size:15px;font-weight:700;cursor:pointer;margin-bottom:24px;padding:14px 16px;background:<?php echo $is_on ? '#fef9e7' : '#f6f7f7'; ?>;border-radius:8px;border:1px solid <?php echo $is_on ? '#f2b84b' : '#ddd'; ?>;">
                    <input type="checkbox" name="pixelnooks_maintenance_enabled" value="1" <?php checked($enabled, 1); ?> style="width:20px;height:20px;">
                    Enable Maintenance Mode
                </label>

                <label style="display:grid;gap:6px;font-weight:600;margin-bottom:16px;">Page Title
                    <input type="text" name="pixelnooks_maintenance_title" value="<?php echo esc_attr($title); ?>" style="width:100%;">
                </label>
                <label style="display:grid;gap:6px;font-weight:600;margin-bottom:16px;">Message to Visitors
                    <textarea name="pixelnooks_maintenance_message" rows="4" style="width:100%;"><?php echo esc_textarea($message); ?></textarea>
                </label>
                <label style="display:flex;align-items:center;gap:8px;font-weight:600;margin-bottom:24px;cursor:pointer;">
                    <input type="checkbox" name="pixelnooks_maintenance_show_login" value="1" <?php checked($show_login, 1); ?>>
                    Show a small "Admin Login" link at the bottom of the maintenance page
                </label>
                <input type="submit" class="button button-primary" value="Save Maintenance Settings" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
            </form>
        </div>
    </div>
    <?php
}

// Front-end: when maintenance mode is on, show the maintenance page to
// non-logged-in visitors (and to logged-in users who can't manage options).
function pixelnooks_maybe_maintenance_mode() {
    if ((int) get_option('pixelnooks_maintenance_enabled', 0) !== 1) return;
    if (current_user_can('manage_options')) return; // admins always see the live site

    $title      = get_option('pixelnooks_maintenance_title', "We'll be right back");
    $message    = get_option('pixelnooks_maintenance_message', 'Pixel Nooks is currently performing scheduled maintenance. Please check back shortly.');
    $show_login = (int) get_option('pixelnooks_maintenance_show_login', 1);

    status_header(503); // Service Unavailable — tells search engines this is temporary
    nocache_headers();
    $site = get_bloginfo('name');
    $login_link = $show_login ? '<p style="margin-top:40px;font-size:13px;color:#888;"><a href="' . esc_url(wp_login_url()) . '" style="color:#19aeb8;">Admin Login</a></p>' : '';
    echo '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">' . "\n";
    echo '<title>' . esc_html($title) . ' — ' . esc_html($site) . '</title>' . "\n";
    echo '<style>
        body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;background:radial-gradient(circle at 50% 30%,#0b3144 0%,#041019 100%);color:#eef4ff;padding:24px;text-align:center;}
        .box{max-width:560px;}
        .logo{font-size:22px;font-weight:800;letter-spacing:-.5px;margin-bottom:8px;color:#58c7b3;}
        h1{font-size:34px;line-height:1.15;margin:18px 0 16px;font-weight:800;}
        p{font-size:17px;line-height:1.65;color:#9aa8bf;}
        .pulse{width:14px;height:14px;background:#19aeb8;border-radius:50%;display:inline-block;margin:0 6px;animation:pulse 1.4s infinite;}
        @keyframes pulse{0%,100%{opacity:.3;}50%{opacity:1;}}
    </style></head><body><div class="box">
        <div class="logo">' . esc_html($site) . '</div>
        <h1>' . esc_html($title) . '</h1>
        <p>' . nl2br(esc_html($message)) . '</p>
        <div style="margin-top:24px;font-size:14px;color:#19aeb8;"><span class="pulse"></span> Maintenance in progress</div>
        ' . $login_link . '
    </div></body></html>';
    exit;
}
add_action('template_redirect', 'pixelnooks_maybe_maintenance_mode', 1);

// ════════════════════════════════════════════════════════════════════════════
// SOCIAL MEDIA + ANNOUNCEMENT BAR
// ════════════════════════════════════════════════════════════════════════════

function pixelnooks_get_social_links() {
    $saved = get_option('pixelnooks_social_links', array());
    if (!is_array($saved)) return array();
    // Only return links that actually have a URL set.
    return array_filter($saved, function ($url) { return !empty(trim((string) $url)); });
}

function pixelnooks_save_social() {
    if (!isset($_POST['pixelnooks_social_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_social_nonce'])), 'pixelnooks_save_social') || !current_user_can('manage_options')) return;

    // Social links (raw URLs are validated below).
    $raw_links = isset($_POST['pixelnooks_social']) && is_array($_POST['pixelnooks_social']) ? wp_unslash($_POST['pixelnooks_social']) : array();
    $clean_links = array();
    foreach ($raw_links as $platform => $url) {
        $url = trim((string) $url);
        if ($url === '') continue;
        // Accept anything that looks like a URL or handle; sanitize via esc_url_raw.
        $clean = esc_url_raw($url);
        if ($clean) $clean_links[sanitize_key($platform)] = $clean;
    }
    update_option('pixelnooks_social_links', $clean_links);

    // Announcement bar settings.
    $ann_enabled  = isset($_POST['pixelnooks_announcement_enabled']) ? 1 : 0;
    $ann_fixed    = sanitize_text_field(wp_unslash($_POST['pixelnooks_announcement_fixed'] ?? 'scroll')); // scroll | fixed | marquee
    $ann_text     = sanitize_text_field(wp_unslash($_POST['pixelnooks_announcement_text'] ?? ''));
    $ann_link     = esc_url_raw(wp_unslash($_POST['pixelnooks_announcement_link'] ?? ''));
    $ann_link_txt = sanitize_text_field(wp_unslash($_POST['pixelnooks_announcement_link_text'] ?? ''));
    update_option('pixelnooks_announcement_enabled', $ann_enabled);
    update_option('pixelnooks_announcement_fixed', $ann_fixed);
    update_option('pixelnooks_announcement_text', $ann_text);
    update_option('pixelnooks_announcement_link', $ann_link);
    update_option('pixelnooks_announcement_link_text', $ann_link_txt);

    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-social&social_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_social', 'pixelnooks_save_social');

function pixelnooks_social_page() {
    if (!current_user_can('manage_options')) return;
    $updated = isset($_GET['social_updated']) && $_GET['social_updated'] === '1';

    $platforms = array(
        'facebook'  => array('label' => 'Facebook',  'icon' => 'f', 'placeholder' => 'https://facebook.com/yourpage'),
        'twitter'   => array('label' => 'Twitter / X', 'icon' => 'X', 'placeholder' => 'https://twitter.com/yourhandle'),
        'linkedin'  => array('label' => 'LinkedIn',  'icon' => 'in', 'placeholder' => 'https://linkedin.com/company/yourcompany'),
        'instagram' => array('label' => 'Instagram', 'icon' => 'ig', 'placeholder' => 'https://instagram.com/yourhandle'),
        'youtube'   => array('label' => 'YouTube',   'icon' => 'yt', 'placeholder' => 'https://youtube.com/@yourchannel'),
        'github'    => array('label' => 'GitHub',    'icon' => 'gh', 'placeholder' => 'https://github.com/yourorg'),
    );
    $social = get_option('pixelnooks_social_links', array());

    $ann_enabled  = (int) get_option('pixelnooks_announcement_enabled', 0);
    $ann_fixed    = get_option('pixelnooks_announcement_fixed', 'scroll'); // scroll | fixed | marquee
    $ann_text     = get_option('pixelnooks_announcement_text', '');
    $ann_link     = get_option('pixelnooks_announcement_link', '');
    $ann_link_txt = get_option('pixelnooks_announcement_link_text', '');
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Social & Announcement
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Saved successfully.</strong> Changes are live on the website.</p></div><?php endif; ?>

        <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
            <?php wp_nonce_field('pixelnooks_save_social', 'pixelnooks_social_nonce'); ?>
            <input type="hidden" name="action" value="pixelnooks_save_social">

            <!-- ANNOUNCEMENT BAR -->
            <div style="max-width:820px;margin-top:24px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
                <h2 style="margin-top:0;font-size:16px;border-bottom:1px solid #eee;padding-bottom:14px;margin-bottom:20px;">📢 Announcement Bar</h2>
                <p style="color:#666;font-size:13px;margin-bottom:18px;">A thin colored bar shown at the very top of every page. Great for promotions, news, or notices. Leave it disabled to hide it.</p>
                <label style="display:flex;align-items:center;gap:10px;font-weight:700;cursor:pointer;margin-bottom:18px;padding:12px 14px;background:<?php echo $ann_enabled ? '#e7f7f9' : '#f6f7f7'; ?>;border-radius:8px;border:1px solid <?php echo $ann_enabled ? '#19aeb8' : '#ddd'; ?>;">
                    <input type="checkbox" name="pixelnooks_announcement_enabled" value="1" <?php checked($ann_enabled, 1); ?> style="width:18px;height:18px;">
                    Show announcement bar on the website
                </label>

                <fieldset style="border:1px solid #ddd;border-radius:8px;padding:14px 18px;margin-bottom:18px;">
                    <legend style="font-weight:700;padding:0 8px;">Bar Position</legend>
                    <p style="color:#888;font-size:12px;margin:0 0 10px;">How should the bar behave on the page?</p>
                    <label style="display:flex;align-items:center;gap:8px;cursor:pointer;font-weight:600;margin-bottom:8px;">
                        <input type="radio" name="pixelnooks_announcement_fixed" value="scroll" <?php checked($ann_fixed, 'scroll'); ?>>
                        <span>🔄 <strong>Scroll with page</strong> — bar scrolls away normally</span>
                    </label>
                    <label style="display:flex;align-items:center;gap:8px;cursor:pointer;font-weight:600;margin-bottom:8px;">
                        <input type="radio" name="pixelnooks_announcement_fixed" value="fixed" <?php checked($ann_fixed, 'fixed'); ?>>
                        <span>📌 <strong>Fixed / Sticky</strong> — bar stays pinned at top while scrolling</span>
                    </label>
                    <label style="display:flex;align-items:center;gap:8px;cursor:pointer;font-weight:600;">
                        <input type="radio" name="pixelnooks_announcement_fixed" value="marquee" <?php checked($ann_fixed, 'marquee'); ?>>
                        <span>&#10145; <strong>Scrolling Ticker</strong> — text scrolls left to right continuously</span>
                    </label>
                </fieldset>
                <label style="display:grid;gap:6px;font-weight:600;margin-bottom:16px;">Announcement Text
                    <input type="text" name="pixelnooks_announcement_text" value="<?php echo esc_attr($ann_text); ?>" placeholder="🎉 New: 24/7 security monitoring is now available" style="width:100%;">
                </label>
                <div style="display:grid;gap:14px;grid-template-columns:1fr 1fr;">
                    <label style="display:grid;gap:6px;font-weight:600;">Button Text <span style="font-weight:400;color:#999;">(optional)</span>
                        <input type="text" name="pixelnooks_announcement_link_text" value="<?php echo esc_attr($ann_link_txt); ?>" placeholder="Learn more" style="width:100%;">
                    </label>
                    <label style="display:grid;gap:6px;font-weight:600;">Button Link <span style="font-weight:400;color:#999;">(optional)</span>
                        <input type="text" name="pixelnooks_announcement_link" value="<?php echo esc_attr($ann_link); ?>" placeholder="/services/security-monitoring/" style="width:100%;">
                    </label>
                </div>
            </div>

            <!-- SOCIAL LINKS -->
            <div style="max-width:820px;margin-top:22px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
                <h2 style="margin-top:0;font-size:16px;border-bottom:1px solid #eee;padding-bottom:14px;margin-bottom:20px;">🔗 Social Media Links</h2>
                <p style="color:#666;font-size:13px;margin-bottom:18px;">Add your profile URLs. Only platforms with a filled-in URL will be shown in the footer. Leave blank to hide a platform.</p>
                <div style="display:grid;gap:14px;">
                    <?php foreach ($platforms as $key => $p) : ?>
                    <label style="display:grid;gap:6px;font-weight:600;grid-template-columns:140px 1fr;align-items:center;">
                        <span><?php echo esc_html($p['label']); ?></span>
                        <input type="url" name="pixelnooks_social[<?php echo esc_attr($key); ?>]" value="<?php echo esc_attr($social[$key] ?? ''); ?>" placeholder="<?php echo esc_attr($p['placeholder']); ?>" style="width:100%;">
                    </label>
                    <?php endforeach; ?>
                </div>
            </div>

            <p style="margin-top:20px;">
                <input type="submit" class="button button-primary" value="Save Settings" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
            </p>
        </form>
    </div>
    <?php
}

// Render the announcement bar at the very top of the page (before the nav).
function pixelnooks_render_announcement_bar() {
    if ((int) get_option('pixelnooks_announcement_enabled', 0) !== 1) return;
    $text     = get_option('pixelnooks_announcement_text', '');
    $link     = get_option('pixelnooks_announcement_link', '');
    $link_txt = get_option('pixelnooks_announcement_link_text', '');
    if (trim((string) $text) === '') return;
    $position = get_option('pixelnooks_announcement_fixed', 'scroll'); // scroll | fixed | marquee
    $button = '';
    if (!empty($link_txt) && !empty($link)) {
        $href = (strpos($link, 'http') !== 0) ? home_url('/' . ltrim($link, '/')) : $link;
        $button = '<a href="' . esc_url($href) . '" class="pn-announce-btn">' . esc_html($link_txt) . '</a>';
    }

    if ($position === 'marquee') {
        // Scrolling ticker: text loops left→right
        $item = '<span>' . esc_html($text) . '</span>' . ($button ? $button : '');
        echo '<div class="pn-announcement-bar pn-announcement-marquee"><div class="pn-marquee-track" id="pn-marquee-track"><div class="pn-marquee-inner" id="pn-marquee-a">' . $item . '</div><div class="pn-marquee-inner" id="pn-marquee-b" aria-hidden="true">' . $item . '</div></div></div>';
    } elseif ($position === 'fixed') {
        // Fixed: pinned to viewport top, JS adds padding-top to body
        echo '<div class="pn-announcement-bar pn-announcement-fixed" id="pn-ann-bar"><div class="pn-announcement-inner"><span>' . esc_html($text) . '</span>' . $button . '</div></div>';
    } else {
        // Default: scroll with page (static position)
        echo '<div class="pn-announcement-bar"><div class="pn-announcement-inner"><span>' . esc_html($text) . '</span>' . $button . '</div></div>';
    }
}
// announcement bar is rendered by pn_announcement() in inc/front.php

// Render social links — used inside the footer via this helper.
function pixelnooks_render_social_links() {
    $platforms = array(
        'facebook'  => 'Facebook',
        'twitter'   => 'Twitter / X',
        'linkedin'  => 'LinkedIn',
        'instagram' => 'Instagram',
        'youtube'   => 'YouTube',
        'github'    => 'GitHub',
    );
    $social = pixelnooks_get_social_links();
    if (empty($social)) return '';
    $icons = array(
        'facebook'  => '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.4h-1.2c-1.2 0-1.6.8-1.6 1.6V12h2.7l-.4 2.9h-2.3v7A10 10 0 0 0 22 12z"/></svg>',
        'twitter'   => '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M18.2 2H21l-6.6 7.6L22 22h-6.8l-5-6.6L4.4 22H1.6l7.1-8.1L2 2h6.9l4.5 6 5-6zm-1.2 18h1.5L7.1 3.5H5.5L17 20z"/></svg>',
        'linkedin'  => '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M4.98 3.5A2.5 2.5 0 1 1 0 3.5a2.5 2.5 0 0 1 4.98 0zM0 8h5v16H0V8zm7.5 0H12v2.2h.07c.63-1.2 2.16-2.46 4.45-2.46C21.4 7.74 24 10.1 24 14.6V24h-5v-8.3c0-2-.04-4.55-2.77-4.55-2.78 0-3.2 2.17-3.2 4.4V24h-5V8z"/></svg>',
        'instagram' => '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor"/></svg>',
        'youtube'   => '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M23 12s0-3.8-.5-5.6c-.3-1-1-1.8-2-2C18.8 4 12 4 12 4s-6.8 0-8.5.4c-1 .2-1.8 1-2 2C1 8.2 1 12 1 12s0 3.8.5 5.6c.2 1 1 1.8 2 2 1.7.4 8.5.4 8.5.4s6.8 0 8.5-.4c1-.2 1.8-1 2-2 .5-1.8.5-5.6.5-5.6zM10 15.5v-7l6 3.5-6 3.5z"/></svg>',
        'github'    => '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor"><path d="M12 2a10 10 0 0 0-3.16 19.5c.5.08.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.46-1.16-1.12-1.47-1.12-1.47-.9-.62.07-.6.07-.6 1 .07 1.53 1.04 1.53 1.04.9 1.53 2.34 1.09 2.91.83.1-.65.35-1.1.63-1.35-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 0 1 5 0c1.9-1.3 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.94.36.31.68.92.68 1.85v2.74c0 .27.18.57.69.48A10 10 0 0 0 12 2z"/></svg>',
    );
    $out = '<div class="pn-social-links">';
    foreach ($social as $key => $url) {
        $label = isset($platforms[$key]) ? $platforms[$key] : ucfirst($key);
        $icon  = isset($icons[$key]) ? $icons[$key] : '';
        $out .= '<a href="' . esc_url($url) . '" target="_blank" rel="noopener noreferrer" aria-label="' . esc_attr($label) . '" title="' . esc_attr($label) . '">' . $icon . '</a>';
    }
    $out .= '</div>';
    return $out;
}

/**
 * Basic on-page SEO: meta description, Open Graph, Twitter Card, and
 * Organization schema. This works even without an SEO plugin installed.
 * If Yoast or RankMath is active later, their output will simply take
 * priority for posts/pages where they've been configured.
 */
function pixelnooks_seo_meta_tags() {
    // Skip if a major SEO plugin is already active and handling this.
    if (defined('WPSEO_VERSION') || defined('RANK_MATH_VERSION')) {
        return;
    }

    $site_name = get_bloginfo('name');
    $home_desc = 'Pixel Nooks provides managed hosting support, server management, security monitoring, malware and DDoS protection, backup and recovery, and server optimization for businesses that depend on stable, secure online infrastructure.';

    if (is_singular()) {
        global $post;
        $description = has_excerpt($post) ? wp_strip_all_tags(get_the_excerpt($post)) : wp_trim_words(wp_strip_all_tags($post->post_content), 30);
        $title = get_the_title($post);
        $url = get_permalink($post);
        $image = has_post_thumbnail($post) ? get_the_post_thumbnail_url($post, 'large') : '';
    } elseif (is_front_page()) {
        $description = $home_desc;
        $title = $site_name . ' — Managed Hosting, Security & Server Support';
        $url = home_url('/');
        $image = '';
    } else {
        $description = $home_desc;
        $title = wp_get_document_title();
        $url = home_url(add_query_arg(array(), $GLOBALS['wp']->request ?? ''));
        $image = '';
    }

    $description = esc_attr(wp_trim_words($description, 35, '...'));
    $title = esc_attr($title);

    echo "\n<!-- Pixel Nooks SEO -->\n";
    echo '<meta name="description" content="' . $description . '">' . "\n";
    echo '<link rel="canonical" href="' . esc_url($url) . '">' . "\n";
    echo '<meta property="og:type" content="' . (is_singular('post') ? 'article' : 'website') . '">' . "\n";
    echo '<meta property="og:title" content="' . $title . '">' . "\n";
    echo '<meta property="og:description" content="' . $description . '">' . "\n";
    echo '<meta property="og:url" content="' . esc_url($url) . '">' . "\n";
    echo '<meta property="og:site_name" content="' . esc_attr($site_name) . '">' . "\n";
    if ($image) {
        echo '<meta property="og:image" content="' . esc_url($image) . '">' . "\n";
    }
    echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
    echo '<meta name="twitter:title" content="' . $title . '">' . "\n";
    echo '<meta name="twitter:description" content="' . $description . '">' . "\n";
    if ($image) {
        echo '<meta name="twitter:image" content="' . esc_url($image) . '">' . "\n";
    }

    // Organization schema — helps Google associate the logo/favicon with search results.
    if (is_front_page()) {
        $logo_id = (int) get_option('pixelnooks_logo_id', 0);
        $logo_url = $logo_id ? wp_get_attachment_image_url($logo_id, 'medium') : get_template_directory_uri() . '/assets/nooks-logo.png';
        $schema = array(
            '@context' => 'https://schema.org',
            '@type' => 'Organization',
            'name' => $site_name,
            'url' => home_url('/'),
            'logo' => $logo_url,
            'description' => $home_desc,
            'email' => 'support@pixelnooks.com',
        );
        echo '<script type="application/ld+json">' . wp_json_encode($schema) . '</script>' . "\n";
    }
    echo "<!-- /Pixel Nooks SEO -->\n";
}
add_action('wp_head', 'pixelnooks_seo_meta_tags', 1);

// ── PRICING PAGE FUNCTIONS ────────────────────────────────────────────────────

// Default pricing data
function pixelnooks_default_pricing() {
    return array(
        'tiers' => array(
            'starter' => array(
                'name'       => 'Starter',
                'price'      => '49',
                'period'     => '/mo',
                'tagline'    => 'Perfect for small websites and startups.',
                'highlight'  => false,
                'features'   => array(
                    'Up to 1 server managed',
                    'Monthly security check',
                    'Basic uptime monitoring',
                    'Email support (48h response)',
                    '1 backup configuration',
                ),
                'cta_text'   => 'Get Started',
            ),
            'professional' => array(
                'name'       => 'Professional',
                'price'      => '149',
                'period'     => '/mo',
                'tagline'    => 'For growing businesses that need reliability.',
                'highlight'  => true,
                'features'   => array(
                    'Up to 3 servers managed',
                    'Weekly security review',
                    '24/7 uptime monitoring',
                    'Priority email support (12h)',
                    'Full backup strategy',
                    'Malware scanning included',
                    'Monthly performance report',
                ),
                'cta_text'   => 'Get Started',
            ),
            'enterprise' => array(
                'name'       => 'Enterprise',
                'price'      => '349',
                'period'     => '/mo',
                'tagline'    => 'Dedicated support for critical infrastructure.',
                'highlight'  => false,
                'features'   => array(
                    'Unlimited servers',
                    'Daily security audit',
                    '24/7 monitoring + alerts',
                    'Priority Slack/email (4h)',
                    'Disaster recovery planning',
                    'DDoS & malware response',
                    'Quarterly strategy call',
                    'Custom SLA available',
                ),
                'cta_text'   => 'Contact Us',
            ),
        ),
        'page_title'    => 'Simple, Transparent Pricing',
        'page_subtitle' => 'No hidden fees. No long-term contracts. Cancel anytime.',
        'page_kicker'   => 'Pricing',
        'contact_email' => '',
        'contact_label' => 'Contact Us',
        'show_per_service' => '1',
        'per_service_kicker'   => 'Individual Services',
        'per_service_title'    => 'Pay only for what you need.',
        'per_service_subtitle' => 'Each service is available on its own — mix and match to build the right support plan.',
    );
}

function pixelnooks_get_pricing() {
    $defaults  = pixelnooks_default_pricing();
    $overrides = get_option('pixelnooks_pricing_data', array());
    if (empty($overrides) || !is_array($overrides)) return $defaults;
    // Merge top-level scalars
    foreach (array('page_title','page_subtitle','page_kicker','contact_email','contact_label','show_per_service','per_service_kicker','per_service_title','per_service_subtitle') as $k) {
        if (isset($overrides[$k]) && $overrides[$k] !== '') $defaults[$k] = $overrides[$k];
    }
    // Merge tiers
    if (!empty($overrides['tiers']) && is_array($overrides['tiers'])) {
        foreach ($defaults['tiers'] as $slug => $tier) {
            if (!isset($overrides['tiers'][$slug])) continue;
            $ov = $overrides['tiers'][$slug];
            foreach (array('name','price','period','tagline','cta_text') as $f) {
                if (isset($ov[$f]) && $ov[$f] !== '') $defaults['tiers'][$slug][$f] = $ov[$f];
            }
            $defaults['tiers'][$slug]['highlight'] = !empty($ov['highlight']);
            if (!empty($ov['features']) && is_array($ov['features'])) {
                $feats = array_values(array_filter(array_map('sanitize_text_field', $ov['features']), 'strlen'));
                if (!empty($feats)) $defaults['tiers'][$slug]['features'] = $feats;
            }
        }
    }
    return $defaults;
}

// Save handler
function pixelnooks_save_pricing() {
    if (!isset($_POST['pixelnooks_pricing_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['pixelnooks_pricing_nonce'])), 'pixelnooks_save_pricing') || !current_user_can('manage_options')) return;

    $data = array(
        'page_title'       => sanitize_text_field(wp_unslash($_POST['pricing_page_title'] ?? '')),
        'page_subtitle'    => sanitize_text_field(wp_unslash($_POST['pricing_page_subtitle'] ?? '')),
        'page_kicker'      => sanitize_text_field(wp_unslash($_POST['pricing_page_kicker'] ?? '')),
        'contact_email'    => sanitize_email(wp_unslash($_POST['pricing_contact_email'] ?? '')),
        'contact_label'    => sanitize_text_field(wp_unslash($_POST['pricing_contact_label'] ?? 'Contact Us')),
        'show_per_service' => isset($_POST['pricing_show_per_service']) ? '1' : '0',
        'per_service_kicker'   => sanitize_text_field(wp_unslash($_POST['pricing_per_service_kicker'] ?? '')),
        'per_service_title'    => sanitize_text_field(wp_unslash($_POST['pricing_per_service_title'] ?? '')),
        'per_service_subtitle' => sanitize_text_field(wp_unslash($_POST['pricing_per_service_subtitle'] ?? '')),
        'tiers'            => array(),
    );

    $raw_tiers = isset($_POST['pricing_tiers']) && is_array($_POST['pricing_tiers']) ? wp_unslash($_POST['pricing_tiers']) : array();
    foreach (array('starter','professional','enterprise') as $slug) {
        $t = $raw_tiers[$slug] ?? array();
        $raw_feats = isset($t['features']) ? $t['features'] : '';
        $feats = array_values(array_filter(array_map('sanitize_text_field', preg_split('/\r?\n/', $raw_feats)), 'strlen'));
        $data['tiers'][$slug] = array(
            'name'      => sanitize_text_field($t['name'] ?? ''),
            'price'     => sanitize_text_field($t['price'] ?? ''),
            'period'    => sanitize_text_field($t['period'] ?? '/mo'),
            'tagline'   => sanitize_text_field($t['tagline'] ?? ''),
            'highlight' => !empty($t['highlight']) ? 1 : 0,
            'cta_text'  => sanitize_text_field($t['cta_text'] ?? 'Get Started'),
            'features'  => $feats,
        );
    }

    update_option('pixelnooks_pricing_data', $data);

    // Global currency (symbol + code) — now managed from this page.
    $currency_code   = sanitize_text_field(wp_unslash($_POST['pixelnooks_currency_code'] ?? 'USD'));
    $currency_symbol = sanitize_text_field(wp_unslash($_POST['pixelnooks_currency_symbol'] ?? '$'));
    update_option('pixelnooks_currency_code', $currency_code);
    update_option('pixelnooks_currency_symbol', $currency_symbol);

    // Per-service pricing — preserve title/summary overrides set on the Services page.
    $service_defaults = pixelnooks_default_services();
    $existing_overrides = get_option('pixelnooks_services_overrides', array());
    if (!is_array($existing_overrides)) $existing_overrides = array();
    $raw_prices = isset($_POST['pixelnooks_service_prices']) && is_array($_POST['pixelnooks_service_prices']) ? wp_unslash($_POST['pixelnooks_service_prices']) : array();

    $clean_overrides = array();
    foreach ($service_defaults as $slug => $default) {
        $title   = isset($existing_overrides[$slug]['title'])   ? $existing_overrides[$slug]['title']   : '';
        $summary = isset($existing_overrides[$slug]['summary']) ? $existing_overrides[$slug]['summary'] : '';
        $p = $raw_prices[$slug] ?? array();
        $price        = sanitize_text_field($p['price'] ?? '');
        $price_hidden = isset($p['price_hidden']) ? 1 : 0;

        if ($title === '' && $summary === '' && $price === '' && $price_hidden === 0) {
            continue;
        }
        $clean_overrides[$slug] = array(
            'title'        => $title,
            'summary'      => $summary,
            'price'        => $price,
            'price_hidden' => $price_hidden,
        );
    }
    update_option('pixelnooks_services_overrides', $clean_overrides);

    wp_safe_redirect(admin_url('admin.php?page=pixelnooks-pricing&pricing_updated=1'));
    exit;
}
add_action('admin_post_pixelnooks_save_pricing', 'pixelnooks_save_pricing');

// Dashboard page
function pixelnooks_pricing_page() {
    if (!current_user_can('manage_options')) return;
    $updated = isset($_GET['pricing_updated']) && $_GET['pricing_updated'] === '1';
    $pricing = pixelnooks_get_pricing();
    $cur_code   = get_option('pixelnooks_currency_code', 'USD');
    $cur_symbol = get_option('pixelnooks_currency_symbol', '$');
    $service_defaults = pixelnooks_default_services();
    $services_overrides = get_option('pixelnooks_services_overrides', array());
    if (!is_array($services_overrides)) $services_overrides = array();
    ?>
    <div class="wrap">
        <h1 style="display:flex;align-items:center;gap:10px;">
            <span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
            Pixel Nooks — Pricing
        </h1>
        <?php if ($updated): ?><div class="notice notice-success is-dismissible"><p><strong>Pricing saved.</strong> Changes are now live at <a href="<?php echo esc_url(home_url('/pricing/')); ?>" target="_blank">/pricing/</a></p></div><?php endif; ?>
        <p style="color:#666;font-size:13px;max-width:720px;margin-bottom:18px;">Manage your pricing page. The page lives at <code><?php echo esc_html(home_url('/pricing/')); ?></code>. All pricing — tiers, per-service prices, and currency — is controlled from this single page. Service names and descriptions stay on the <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-services')); ?>">Services</a> page.</p>

        <form method="post" action="<?php echo esc_url(admin_url('admin-post.php')); ?>">
            <?php wp_nonce_field('pixelnooks_save_pricing', 'pixelnooks_pricing_nonce'); ?>
            <input type="hidden" name="action" value="pixelnooks_save_pricing">

            <!-- GLOBAL CURRENCY -->
            <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:20px 26px;margin-bottom:16px;border-left:4px solid #f2b84b;">
                <h2 style="margin-top:0;font-size:15px;margin-bottom:6px;">💱 Global Currency</h2>
                <p style="color:#888;font-size:12px;margin:0 0 14px;">Used for every price shown on the site — tiers and individual services alike. Current: <strong><?php echo esc_html(pixelnooks_currency_label()); ?></strong></p>
                <div style="display:grid;gap:14px;grid-template-columns:1fr 1fr;max-width:520px;">
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Currency Code
                        <input type="text" name="pixelnooks_currency_code" value="<?php echo esc_attr($cur_code); ?>" placeholder="USD / BDT / EUR / INR" style="width:100%;">
                    </label>
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Currency Symbol
                        <input type="text" name="pixelnooks_currency_symbol" value="<?php echo esc_attr($cur_symbol); ?>" placeholder="$ / ৳ / € / ₹" maxlength="4" style="width:100%;">
                    </label>
                </div>
                <p style="color:#888;font-size:12px;margin:10px 0 0;">Quick pick:
                    <?php
                    $quick = array('USD $'=>'USD|$', 'BDT ৳'=>'BDT|৳', 'EUR €'=>'EUR|€', 'GBP £'=>'GBP|£', 'INR ₹'=>'INR|₹', 'PKR ₨'=>'PKR|₨');
                    foreach ($quick as $label => $val) {
                        echo '<button type="button" class="pn-currency-quick button button-small" data-val="' . esc_attr($val) . '" style="margin:2px;">' . esc_html($label) . '</button>';
                    }
                    ?>
                </p>
            </div>
            <script>
            document.querySelectorAll('.pn-currency-quick').forEach(function(b){
                b.addEventListener('click', function(){
                    var parts = b.getAttribute('data-val').split('|');
                    document.querySelector('input[name="pixelnooks_currency_code"]').value = parts[0];
                    document.querySelector('input[name="pixelnooks_currency_symbol"]').value = parts[1];
                });
            });
            </script>

            <!-- PAGE HEADER -->
            <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:22px 26px;margin-bottom:16px;border-left:4px solid #19aeb8;">
                <h2 style="margin-top:0;font-size:15px;margin-bottom:14px;">📄 Page Header</h2>
                <div style="display:grid;gap:12px;">
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Kicker
                        <input type="text" name="pricing_page_kicker" value="<?php echo esc_attr($pricing['page_kicker']); ?>" placeholder="Pricing" style="width:100%;max-width:320px;">
                    </label>
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Page Title
                        <input type="text" name="pricing_page_title" value="<?php echo esc_attr($pricing['page_title']); ?>" style="width:100%;max-width:600px;">
                    </label>
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Subtitle
                        <input type="text" name="pricing_page_subtitle" value="<?php echo esc_attr($pricing['page_subtitle']); ?>" style="width:100%;max-width:600px;">
                    </label>
                </div>
            </div>

            <!-- TIERS -->
            <div style="display:grid;gap:14px;grid-template-columns:repeat(3,1fr);margin-bottom:16px;">
            <?php foreach ($pricing['tiers'] as $slug => $tier) :
                $feat_text = implode("\n", $tier['features']);
                $border_color = $tier['highlight'] ? '#f2b84b' : '#c3c4c7';
            ?>
                <div style="background:#fff;border:1px solid <?php echo $border_color; ?>;border-radius:8px;padding:20px 22px;border-top:4px solid <?php echo $tier['highlight'] ? '#f2b84b' : '#19aeb8'; ?>;">
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
                        <h2 style="margin:0;font-size:14px;"><?php echo esc_html(ucfirst($slug)); ?></h2>
                        <label style="display:flex;align-items:center;gap:5px;font-size:12px;color:#555;cursor:pointer;">
                            <input type="checkbox" name="pricing_tiers[<?php echo $slug; ?>][highlight]" value="1" <?php checked(!empty($tier['highlight'])); ?>>
                            Most popular
                        </label>
                    </div>
                    <div style="display:grid;gap:10px;">
                        <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">Tier Name
                            <input type="text" name="pricing_tiers[<?php echo $slug; ?>][name]" value="<?php echo esc_attr($tier['name']); ?>" style="width:100%;">
                        </label>
                        <div style="display:grid;grid-template-columns:1fr 80px;gap:8px;">
                            <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">Price (<?php echo esc_html($cur_symbol); ?>)
                                <input type="text" name="pricing_tiers[<?php echo $slug; ?>][price]" value="<?php echo esc_attr($tier['price']); ?>" placeholder="99" style="width:100%;">
                            </label>
                            <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">Period
                                <input type="text" name="pricing_tiers[<?php echo $slug; ?>][period]" value="<?php echo esc_attr($tier['period']); ?>" placeholder="/mo" style="width:100%;">
                            </label>
                        </div>
                        <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">Tagline
                            <input type="text" name="pricing_tiers[<?php echo $slug; ?>][tagline]" value="<?php echo esc_attr($tier['tagline']); ?>" style="width:100%;">
                        </label>
                        <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">CTA Button Text
                            <input type="text" name="pricing_tiers[<?php echo $slug; ?>][cta_text]" value="<?php echo esc_attr($tier['cta_text']); ?>" placeholder="Get Started" style="width:100%;">
                        </label>
                        <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">Features <span style="font-weight:400;color:#888;">(one per line)</span>
                            <textarea name="pricing_tiers[<?php echo $slug; ?>][features]" rows="8" style="width:100%;font-size:12px;line-height:1.5;"><?php echo esc_textarea($feat_text); ?></textarea>
                        </label>
                    </div>
                </div>
            <?php endforeach; ?>
            </div>

            <!-- PER-SERVICE SECTION TEXT -->
            <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:22px 26px;margin-bottom:16px;border-left:4px solid #f2b84b;">
                <h2 style="margin-top:0;font-size:15px;margin-bottom:6px;">🧩 Individual Services Section</h2>
                <p style="color:#888;font-size:12px;margin:0 0 14px;">Heading shown above the per-service pricing cards. Service names &amp; descriptions are managed under <a href="<?php echo esc_url(admin_url('admin.php?page=pixelnooks-services')); ?>">Services</a>.</p>
                <div style="display:grid;gap:12px;max-width:640px;">
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Kicker
                        <input type="text" name="pricing_per_service_kicker" value="<?php echo esc_attr($pricing['per_service_kicker']); ?>" placeholder="Individual Services" style="width:100%;max-width:320px;">
                    </label>
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Title
                        <input type="text" name="pricing_per_service_title" value="<?php echo esc_attr($pricing['per_service_title']); ?>" placeholder="Pay only for what you need." style="width:100%;">
                    </label>
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Subtitle
                        <input type="text" name="pricing_per_service_subtitle" value="<?php echo esc_attr($pricing['per_service_subtitle']); ?>" placeholder="Each service is available on its own — mix and match to build the right support plan." style="width:100%;">
                    </label>
                </div>
            </div>

            <!-- SERVICE PRICES -->
            <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:22px 26px;margin-bottom:16px;border-left:4px solid #19aeb8;">
                <h2 style="margin-top:0;font-size:15px;margin-bottom:6px;">🏷️ Service Prices</h2>
                <p style="color:#888;font-size:12px;margin:0 0 16px;">Set the price for each individual service shown on the pricing page's cards below the tiers. Leave blank and check "Custom / hide price" for services that need a quote instead of a fixed price.</p>
                <div style="display:grid;gap:12px;">
                    <?php foreach ($service_defaults as $slug => $default) :
                        $raw_price = isset($services_overrides[$slug]['price']) ? $services_overrides[$slug]['price'] : '';
                        $is_hidden = !empty($services_overrides[$slug]['price_hidden']);
                        $display_title = !empty($services_overrides[$slug]['title']) ? $services_overrides[$slug]['title'] : $default['title'];
                    ?>
                    <div style="display:grid;grid-template-columns:1fr 200px 170px;gap:12px;align-items:end;border:1px solid #e2e2e2;border-radius:8px;padding:14px 16px;">
                        <div style="font-weight:700;font-size:13px;align-self:center;"><?php echo esc_html($display_title); ?></div>
                        <label style="display:grid;gap:4px;font-weight:600;font-size:12px;">Price (<?php echo esc_html($cur_symbol); ?>)
                            <input type="text" name="pixelnooks_service_prices[<?php echo esc_attr($slug); ?>][price]" value="<?php echo esc_attr($raw_price); ?>" placeholder="199 /mo" style="width:100%;">
                        </label>
                        <label style="display:flex;align-items:center;gap:7px;cursor:pointer;font-size:12px;color:#555;align-self:center;">
                            <input type="checkbox" name="pixelnooks_service_prices[<?php echo esc_attr($slug); ?>][price_hidden]" value="1" <?php checked($is_hidden, true); ?>>
                            <span>Custom / hide price</span>
                        </label>
                    </div>
                    <?php endforeach; ?>
                </div>
            </div>

            <!-- CONTACT + SETTINGS -->
            <div style="background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:22px 26px;margin-bottom:16px;border-left:4px solid #a855f7;">
                <h2 style="margin-top:0;font-size:15px;margin-bottom:14px;">✉️ Contact & Settings</h2>
                <div style="display:grid;gap:12px;max-width:560px;">
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Contact Email <span style="font-weight:400;color:#888;">(shown as mailto: link on pricing page)</span>
                        <input type="email" name="pricing_contact_email" value="<?php echo esc_attr($pricing['contact_email']); ?>" placeholder="hello@pixelnooks.com" style="width:100%;">
                    </label>
                    <label style="display:grid;gap:5px;font-weight:600;font-size:13px;">Contact Button Label
                        <input type="text" name="pricing_contact_label" value="<?php echo esc_attr($pricing['contact_label']); ?>" placeholder="Contact Us" style="width:100%;max-width:260px;">
                    </label>
                    <label style="display:flex;align-items:center;gap:8px;cursor:pointer;font-size:13px;font-weight:600;">
                        <input type="checkbox" name="pricing_show_per_service" value="1" <?php checked($pricing['show_per_service'], '1'); ?>>
                        Show per-service pricing table below tier cards
                    </label>
                </div>
            </div>

            <p style="margin-top:16px;">
                <input type="submit" class="button button-primary" value="Save Pricing" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
            </p>
        </form>
    </div>
    <?php
}
