<?php
/**
 * Pixel Nooks — scheduled-post safety net.
 *
 * Problem this fixes: WordPress's own "wp-cron" normally fires by making a
 * loopback HTTP request to itself on every page view. On some shared hosts
 * that loopback request is blocked (firewall / security plugin / server
 * config), so a scheduled post can stay stuck even though the site is still
 * getting visits.
 *
 * Fix: on an ordinary page view, check directly (no loopback request needed)
 * whether any post's scheduled time has passed but it is still unpublished,
 * and publish it right there. This runs IN ADDITION to WordPress's own
 * scheduler, not instead of it — if the normal wp-cron already published a
 * post, this simply finds nothing to do.
 *
 * OFF SWITCH
 * To turn this off without touching anything else, add this line in
 * wp-config.php above "/* That's all, stop editing! * /":
 *     define( 'PN_CRON_FALLBACK_OFF', true );
 */

if ( defined( 'PN_CRON_FALLBACK_OFF' ) && PN_CRON_FALLBACK_OFF ) {
	return;
}

add_action( 'template_redirect', 'pn_cron_fallback_check' );
add_action( 'admin_init', 'pn_cron_fallback_check' );

function pn_cron_fallback_check() {
	// Don't hit the database on every single page view -- once every 5
	// minutes is plenty to catch anything the real wp-cron missed.
	if ( false !== get_transient( 'pn_cron_fallback_checked' ) ) {
		return;
	}
	set_transient( 'pn_cron_fallback_checked', 1, 5 * MINUTE_IN_SECONDS );

	$due = get_posts(
		array(
			'post_type'      => 'any',
			'post_status'    => 'future',
			'posts_per_page' => 20,
			'orderby'        => 'date',
			'order'          => 'ASC',
			'date_query'     => array(
				array(
					'column' => 'post_date_gmt',
					'before' => gmdate( 'Y-m-d H:i:s' ),
				),
			),
		)
	);

	foreach ( $due as $post ) {
		// Re-fetch so we act on the current status, in case WordPress's own
		// cron published it in the instant between the query above and here.
		$fresh = get_post( $post->ID );
		if ( $fresh && 'future' === $fresh->post_status ) {
			wp_publish_post( $fresh->ID );
		}
	}
}
