<?php
/**
 * Pixel Nooks — Login Security
 * - Hides the default wp-login.php / wp-admin login behind a secret address
 * - Blocks an IP after too many wrong passwords
 * - Optional two-factor login (TOTP, Google Authenticator / Authy compatible), per user
 *
 * EMERGENCY OFF SWITCH
 * If you ever get locked out, open wp-config.php in your hosting file manager
 * and add this line above "/* That's all, stop editing! * /":
 *     define( 'PN_SECURITY_OFF', true );
 * That turns off the custom login address, the lockout, and 2FA immediately.
 * Remove the line again once you are back in.
 */

if ( defined( 'PN_SECURITY_OFF' ) && PN_SECURITY_OFF ) {
	return;
}

// ════════════════════════════════════════════════════════════════════════════
// HELPERS
// ════════════════════════════════════════════════════════════════════════════

function pn_sec_ip() {
	// Only REMOTE_ADDR by default — the X-Forwarded-For header can be faked by
	// a visitor. If the site runs behind Cloudflare, define PN_TRUST_CF_IP in
	// wp-config.php to trust Cloudflare's own header instead.
	if ( defined( 'PN_TRUST_CF_IP' ) && PN_TRUST_CF_IP && ! empty( $_SERVER['HTTP_CF_CONNECTING_IP'] ) ) {
		return sanitize_text_field( wp_unslash( $_SERVER['HTTP_CF_CONNECTING_IP'] ) );
	}
	return isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
}

function pn_sec_login_slug() {
	$slug = sanitize_title( get_option( 'pn_sec_login_slug', 'pn-secure-access' ) );
	return $slug ? $slug : 'pn-secure-access';
}

function pn_sec_max_attempts() {
	return max( 1, (int) get_option( 'pn_sec_max_attempts', 5 ) );
}

function pn_sec_lockout_minutes() {
	return max( 1, (int) get_option( 'pn_sec_lockout_minutes', 30 ) );
}

function pn_sec_whitelist() {
	$raw = (string) get_option( 'pn_sec_whitelist', '' );
	return array_filter( array_map( 'trim', explode( "\n", $raw ) ) );
}

function pn_sec_is_whitelisted( $ip = null ) {
	$ip = $ip ? $ip : pn_sec_ip();
	return in_array( $ip, pn_sec_whitelist(), true );
}

function pn_sec_is_locked( $ip = null ) {
	$ip = $ip ? $ip : pn_sec_ip();
	if ( pn_sec_is_whitelisted( $ip ) ) {
		return false;
	}
	return (bool) get_transient( 'pn_sec_lock_' . md5( $ip ) );
}

function pn_sec_record_failure( $ip = null ) {
	$ip = $ip ? $ip : pn_sec_ip();
	if ( pn_sec_is_whitelisted( $ip ) ) {
		return;
	}
	$key   = 'pn_sec_fail_' . md5( $ip );
	$count = (int) get_transient( $key ) + 1;
	set_transient( $key, $count, 15 * MINUTE_IN_SECONDS );
	if ( $count >= pn_sec_max_attempts() ) {
		set_transient( 'pn_sec_lock_' . md5( $ip ), time(), pn_sec_lockout_minutes() * MINUTE_IN_SECONDS );
	}
}

// accepted_args is explicitly 0 — WordPress passes the attempted username as
// $1 to this action, and we must not let it fall into our $ip parameter.
add_action( 'wp_login_failed', 'pn_sec_record_failure', 10, 0 );

// ════════════════════════════════════════════════════════════════════════════
// HIDE THE DEFAULT LOGIN ADDRESS
// ════════════════════════════════════════════════════════════════════════════

// Make every WP-generated login/logout/lost-password/register link point at
// the secret address instead of wp-login.php.
add_filter(
	'site_url',
	function ( $url, $path, $scheme, $blog_id ) {
		if ( 0 === strpos( (string) $path, 'wp-login.php' ) ) {
			$rest = substr( (string) $path, strlen( 'wp-login.php' ) ); // '' or '?action=...'
			return home_url( '/' . pn_sec_login_slug() . '/' . $rest );
		}
		return $url;
	},
	10,
	4
);

function pn_sec_block_default_login() {
	status_header( 404 );
	nocache_headers();
	header( 'Content-Type: text/html; charset=utf-8' );
	echo '<!doctype html><html><head><meta charset="utf-8"><title>Not Found</title></head><body><h1>Not Found</h1><p>The requested URL was not found on this server.</p></body></html>';
	exit;
}

function pn_sec_route_login() {
	if ( empty( $_SERVER['REQUEST_URI'] ) ) {
		return;
	}
	$home_path = trim( (string) wp_parse_url( home_url( '/' ), PHP_URL_PATH ), '/' );
	$req_path  = trim( (string) wp_parse_url( wp_unslash( $_SERVER['REQUEST_URI'] ), PHP_URL_PATH ), '/' );
	if ( '' !== $home_path && 0 === strpos( $req_path, $home_path ) ) {
		$req_path = trim( substr( $req_path, strlen( $home_path ) ), '/' );
	}
	if ( $req_path === pn_sec_login_slug() ) {
		require ABSPATH . 'wp-login.php';
		exit;
	}
	if ( 0 === strpos( $req_path, 'wp-login.php' ) ) {
		pn_sec_block_default_login();
	}
}
add_action( 'init', 'pn_sec_route_login', 1 );

// ════════════════════════════════════════════════════════════════════════════
// LOCKOUT + 2FA GATE (runs after WordPress checks the password)
// ════════════════════════════════════════════════════════════════════════════

add_filter(
	'authenticate',
	function ( $user, $username, $password ) {
		if ( '' === $username && '' === $password ) {
			return $user; // the empty first pass through the filter
		}
		if ( pn_sec_is_locked() ) {
			return new WP_Error( 'pn_locked', __( '<strong>Error:</strong> too many wrong attempts from this address. Please wait and try again.' ) );
		}
		if ( ! ( $user instanceof WP_User ) ) {
			return $user; // wrong username/password — let WordPress report it as usual
		}
		if ( pn_sec_2fa_is_enabled( $user->ID ) ) {
			$token = wp_generate_password( 32, false );
			set_transient(
				'pn_sec_2fa_' . $token,
				array(
					'user_id'     => $user->ID,
					'redirect_to' => isset( $_REQUEST['redirect_to'] ) ? sanitize_text_field( wp_unslash( $_REQUEST['redirect_to'] ) ) : admin_url(),
				),
				5 * MINUTE_IN_SECONDS
			);
			wp_safe_redirect( add_query_arg( 'pn_2fa', $token, wp_login_url() ) );
			exit;
		}
		return $user;
	},
	30,
	3
);

// ════════════════════════════════════════════════════════════════════════════
// 2FA: THE CODE-ENTRY STEP
// ════════════════════════════════════════════════════════════════════════════

function pn_sec_2fa_is_enabled( $user_id ) {
	return (bool) get_user_meta( $user_id, '_pn_2fa_enabled', true );
}

add_action( 'login_init', 'pn_sec_2fa_intercept' );
function pn_sec_2fa_intercept() {
	if ( isset( $_POST['pn_sec_2fa_submit'] ) ) {
		pn_sec_2fa_handle_submit();
		return;
	}
	if ( ! isset( $_GET['pn_2fa'] ) ) {
		return;
	}
	$token = sanitize_text_field( wp_unslash( $_GET['pn_2fa'] ) );
	$data  = get_transient( 'pn_sec_2fa_' . $token );
	if ( ! $data ) {
		wp_safe_redirect( wp_login_url() );
		exit;
	}
	pn_sec_2fa_render_form( $token );
	exit;
}

function pn_sec_2fa_handle_submit() {
	$token = isset( $_POST['pn_sec_2fa_token'] ) ? sanitize_text_field( wp_unslash( $_POST['pn_sec_2fa_token'] ) ) : '';
	$data  = $token ? get_transient( 'pn_sec_2fa_' . $token ) : false;
	if ( ! $data ) {
		wp_safe_redirect( wp_login_url() );
		exit;
	}
	if ( pn_sec_is_locked() ) {
		pn_sec_2fa_render_form( $token, __( 'Too many wrong attempts from this address. Please wait and try again.' ) );
		exit;
	}
	$code   = isset( $_POST['pn_sec_2fa_code'] ) ? sanitize_text_field( wp_unslash( $_POST['pn_sec_2fa_code'] ) ) : '';
	$secret = get_user_meta( $data['user_id'], '_pn_2fa_secret', true );
	if ( $secret && pn_sec_totp_verify( $secret, $code ) ) {
		delete_transient( 'pn_sec_2fa_' . $token );
		$user = get_user_by( 'id', $data['user_id'] );
		wp_set_auth_cookie( $data['user_id'] );
		wp_set_current_user( $data['user_id'] );
		do_action( 'wp_login', $user->user_login, $user );
		wp_safe_redirect( $data['redirect_to'] ? $data['redirect_to'] : admin_url() );
		exit;
	}
	pn_sec_record_failure();
	pn_sec_2fa_render_form( $token, __( 'That code did not work. Check your authenticator app and try again.' ) );
	exit;
}

function pn_sec_2fa_render_form( $token, $error = '' ) {
	login_header( __( 'Verification code' ), '', $error ? new WP_Error( 'pn_2fa', $error ) : null );
	?>
	<form name="pn2faform" id="loginform" action="<?php echo esc_url( add_query_arg( 'pn_2fa', $token, wp_login_url() ) ); ?>" method="post">
		<p>
			<label for="pn_sec_2fa_code"><?php esc_html_e( 'Enter the 6-digit code from your authenticator app' ); ?></label>
			<input type="text" name="pn_sec_2fa_code" id="pn_sec_2fa_code" class="input" value="" size="20" autocomplete="one-time-code" inputmode="numeric" pattern="[0-9]*" autofocus>
		</p>
		<input type="hidden" name="pn_sec_2fa_token" value="<?php echo esc_attr( $token ); ?>">
		<p class="submit">
			<input type="submit" name="pn_sec_2fa_submit" id="pn-2fa-submit" class="button button-primary button-large" value="<?php esc_attr_e( 'Verify' ); ?>">
		</p>
	</form>
	<p id="backtoblog"><a href="<?php echo esc_url( home_url( '/' ) ); ?>"><?php printf( esc_html__( '&larr; Go to %s' ), esc_html( get_bloginfo( 'title' ) ) ); ?></a></p>
	<?php
	login_footer();
}

// ════════════════════════════════════════════════════════════════════════════
// TOTP (RFC 6238) — no external library, no external service
// ════════════════════════════════════════════════════════════════════════════

function pn_sec_base32_encode( $data ) {
	$alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
	$bits     = '';
	foreach ( str_split( $data ) as $char ) {
		$bits .= str_pad( decbin( ord( $char ) ), 8, '0', STR_PAD_LEFT );
	}
	$out = '';
	foreach ( str_split( $bits, 5 ) as $chunk ) {
		$chunk = str_pad( $chunk, 5, '0', STR_PAD_RIGHT );
		$out  .= $alphabet[ bindec( $chunk ) ];
	}
	return $out;
}

function pn_sec_base32_decode( $b32 ) {
	$alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
	$b32      = strtoupper( preg_replace( '/[^A-Za-z2-7]/', '', (string) $b32 ) );
	$bits     = '';
	foreach ( str_split( $b32 ) as $char ) {
		$pos = strpos( $alphabet, $char );
		if ( false === $pos ) {
			continue;
		}
		$bits .= str_pad( decbin( $pos ), 5, '0', STR_PAD_LEFT );
	}
	$bytes = '';
	foreach ( str_split( $bits, 8 ) as $byte ) {
		if ( strlen( $byte ) < 8 ) {
			continue;
		}
		$bytes .= chr( bindec( $byte ) );
	}
	return $bytes;
}

function pn_sec_generate_secret() {
	return pn_sec_base32_encode( random_bytes( 20 ) );
}

function pn_sec_totp_code( $secret_b32, $time = null ) {
	$time    = null === $time ? time() : $time;
	$key     = pn_sec_base32_decode( $secret_b32 );
	$counter = (int) floor( $time / 30 );
	$bin     = pack( 'N*', 0 ) . pack( 'N*', $counter );
	$hash    = hash_hmac( 'sha1', $bin, $key, true );
	$offset  = ord( substr( $hash, -1 ) ) & 0x0F;
	$value   = unpack( 'N', substr( $hash, $offset, 4 ) )[1] & 0x7FFFFFFF;
	return str_pad( (string) ( $value % 1000000 ), 6, '0', STR_PAD_LEFT );
}

function pn_sec_totp_verify( $secret_b32, $code, $window = 1 ) {
	$code = preg_replace( '/\s+/', '', (string) $code );
	if ( ! preg_match( '/^\d{6}$/', $code ) ) {
		return false;
	}
	for ( $i = -$window; $i <= $window; $i++ ) {
		if ( hash_equals( pn_sec_totp_code( $secret_b32, time() + ( $i * 30 ) ), $code ) ) {
			return true;
		}
	}
	return false;
}

// ════════════════════════════════════════════════════════════════════════════
// 2FA: EACH USER TURNS IT ON FOR THEMSELVES, FROM THEIR OWN PROFILE PAGE
// ════════════════════════════════════════════════════════════════════════════

add_action( 'admin_enqueue_scripts', 'pn_sec_2fa_assets' );
function pn_sec_2fa_assets( $hook ) {
	if ( 'profile.php' !== $hook && 'user-edit.php' !== $hook ) {
		return;
	}
	$dir = get_template_directory_uri() . '/assets/js/';
	$ver = wp_get_theme()->get( 'Version' );
	wp_enqueue_script( 'pn-sec-qrcodegen', $dir . 'qrcodegen.js', array(), $ver, true );
	wp_enqueue_script( 'pn-sec-2fa-qr', $dir . 'pn-2fa-qr.js', array( 'pn-sec-qrcodegen' ), $ver, true );
}

/**
 * otpauth:// URI for the authenticator app. Built and used only in the
 * current user's own browser (via the QR code / manual key); never sent
 * anywhere else.
 */
function pn_sec_2fa_otpauth_uri( $secret, $user ) {
	$issuer = wp_specialchars_decode( get_bloginfo( 'name' ), ENT_QUOTES );
	$issuer = $issuer ? $issuer : 'Pixel Nooks';
	$label  = rawurlencode( $issuer . ':' . $user->user_login );
	return 'otpauth://totp/' . $label . '?secret=' . $secret . '&issuer=' . rawurlencode( $issuer ) . '&digits=6&period=30';
}

add_action( 'show_user_profile', 'pn_sec_2fa_profile_fields' );
add_action( 'edit_user_profile', 'pn_sec_2fa_profile_fields' );
function pn_sec_2fa_profile_fields( $user ) {
	if ( get_current_user_id() !== $user->ID ) {
		echo '<h2 id="pn-2fa">' . esc_html__( 'Two-Factor Authentication' ) . '</h2><p>' . ( pn_sec_2fa_is_enabled( $user->ID ) ? esc_html__( 'Enabled.' ) : esc_html__( 'Not enabled.' ) ) . ' ' . esc_html__( 'Each person turns this on for their own account.' ) . '</p>';
		return;
	}

	$msg = get_transient( 'pn_sec_2fa_msg_' . $user->ID );
	if ( $msg ) {
		delete_transient( 'pn_sec_2fa_msg_' . $user->ID );
		printf( '<div class="notice notice-%s"><p>%s</p></div>', esc_attr( $msg['type'] ), esc_html( $msg['text'] ) );
	}

	$enabled = pn_sec_2fa_is_enabled( $user->ID );
	$pending = get_user_meta( $user->ID, '_pn_2fa_pending_secret', true );
	if ( ! $enabled && ! $pending ) {
		$pending = pn_sec_generate_secret();
		update_user_meta( $user->ID, '_pn_2fa_pending_secret', $pending );
	}
	wp_nonce_field( 'pn_sec_2fa_save', 'pn_sec_2fa_nonce' );
	?>
	<h2 id="pn-2fa"><?php esc_html_e( 'Two-Factor Authentication' ); ?></h2>
	<table class="form-table">
		<?php if ( $enabled ) : ?>
			<tr>
				<th><?php esc_html_e( 'Status' ); ?></th>
				<td>
					<p style="color:#1a7f37;font-weight:600;">✓ <?php esc_html_e( 'Enabled' ); ?></p>
					<label><input type="checkbox" name="pn_sec_2fa_disable" value="1"> <?php esc_html_e( 'Turn off two-factor login for my account' ); ?></label>
				</td>
			</tr>
		<?php else : ?>
			<tr>
				<th><?php esc_html_e( 'Set up' ); ?></th>
				<td>
					<p><?php esc_html_e( 'Scan this with Google Authenticator, Authy, or a similar app:' ); ?></p>
					<div id="pn-2fa-qr" data-uri="<?php echo esc_attr( pn_sec_2fa_otpauth_uri( $pending, $user ) ); ?>" style="width:220px;height:220px;background:#fff;border:1px solid #dcdcde;border-radius:4px;display:flex;align-items:center;justify-content:center;color:#787c82;font-size:12px;">Loading…</div>
					<p><?php esc_html_e( 'Can\'t scan? Choose "enter a setup key" in the app and type this instead:' ); ?></p>
					<p><code style="font-size:16px;letter-spacing:2px;background:#f0f0f1;padding:8px 12px;display:inline-block;"><?php echo esc_html( chunk_split( $pending, 4, ' ' ) ); ?></code></p>
					<p><?php esc_html_e( 'Then enter the 6-digit code it shows, to turn this on:' ); ?></p>
					<input type="text" name="pn_sec_2fa_code" inputmode="numeric" pattern="[0-9]*" maxlength="6" style="width:120px;letter-spacing:4px;font-size:18px;" placeholder="000000" autocomplete="one-time-code">
				</td>
			</tr>
		<?php endif; ?>
	</table>
	<?php
}

add_action( 'personal_options_update', 'pn_sec_2fa_save_profile' );
add_action( 'edit_user_profile_update', 'pn_sec_2fa_save_profile' );
function pn_sec_2fa_save_profile( $user_id ) {
	if ( (int) $user_id !== get_current_user_id() ) {
		return; // each person manages only their own 2FA
	}
	if ( ! isset( $_POST['pn_sec_2fa_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['pn_sec_2fa_nonce'] ) ), 'pn_sec_2fa_save' ) ) {
		return;
	}
	if ( ! empty( $_POST['pn_sec_2fa_disable'] ) ) {
		delete_user_meta( $user_id, '_pn_2fa_enabled' );
		delete_user_meta( $user_id, '_pn_2fa_secret' );
		delete_user_meta( $user_id, '_pn_2fa_pending_secret' );
		set_transient( 'pn_sec_2fa_msg_' . $user_id, array(
			'type' => 'success',
			'text' => __( 'Two-factor login is now off for your account.' ),
		), 60 );
		return;
	}
	$code = isset( $_POST['pn_sec_2fa_code'] ) ? sanitize_text_field( wp_unslash( $_POST['pn_sec_2fa_code'] ) ) : '';
	if ( '' === $code ) {
		return;
	}
	$pending = get_user_meta( $user_id, '_pn_2fa_pending_secret', true );
	if ( $pending && pn_sec_totp_verify( $pending, $code ) ) {
		update_user_meta( $user_id, '_pn_2fa_secret', $pending );
		update_user_meta( $user_id, '_pn_2fa_enabled', 1 );
		delete_user_meta( $user_id, '_pn_2fa_pending_secret' );
		set_transient( 'pn_sec_2fa_msg_' . $user_id, array(
			'type' => 'success',
			'text' => __( 'Two-factor login is now on for your account.' ),
		), 60 );
	} else {
		set_transient( 'pn_sec_2fa_msg_' . $user_id, array(
			'type' => 'error',
			'text' => __( 'That code did not match. Two-factor login was not turned on — try again.' ),
		), 60 );
	}
}

// ════════════════════════════════════════════════════════════════════════════
// SETTINGS PAGE: login address, lockout, whitelist
// ════════════════════════════════════════════════════════════════════════════

add_action( 'admin_menu', 'pn_sec_admin_menu' );
function pn_sec_admin_menu() {
	add_submenu_page( 'pixelnooks-settings', 'Login Security', 'Login Security', 'manage_options', 'pixelnooks-login-security', 'pn_sec_settings_page' );
}

function pn_sec_settings_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$updated   = isset( $_GET['pn_sec_updated'] );
	$slug      = pn_sec_login_slug();
	$max       = pn_sec_max_attempts();
	$mins      = pn_sec_lockout_minutes();
	$whitelist = (string) get_option( 'pn_sec_whitelist', '' );
	$my_ip     = pn_sec_ip();
	?>
	<div class="wrap">
		<h1 style="display:flex;align-items:center;gap:10px;">
			<span style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-radius:8px;color:#fff;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;font-size:14px;font-weight:900;">PN</span>
			Pixel Nooks — Login Security
		</h1>
		<?php if ( $updated ) : ?><div class="notice notice-success is-dismissible"><p><strong>Login security settings saved.</strong></p></div><?php endif; ?>

		<div class="notice notice-warning"><p><strong>If you ever get locked out:</strong> open <code>wp-config.php</code> in your hosting file manager and add this line above <code>/* That's all, stop editing! */</code>:<br><code>define('PN_SECURITY_OFF', true);</code><br>That turns off the custom login address, the lockout, and two-factor login right away. Remove the line again once you're back in.</p></div>

		<div style="max-width:760px;margin-top:20px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
			<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
				<?php wp_nonce_field( 'pn_sec_save_settings', 'pn_sec_settings_nonce' ); ?>
				<input type="hidden" name="action" value="pn_sec_save_settings">

				<label style="display:block;font-weight:600;margin-bottom:6px;">Login page address</label>
				<div style="display:flex;align-items:center;gap:4px;margin-bottom:6px;">
					<span style="color:#666;"><?php echo esc_html( home_url( '/' ) ); ?></span>
					<input type="text" name="pn_sec_login_slug" value="<?php echo esc_attr( $slug ); ?>" style="flex:1;">
					<span style="color:#666;">/</span>
				</div>
				<p style="color:#666;margin-top:0;margin-bottom:20px;font-size:13px;">The normal <code>/wp-login.php</code> and <code>/wp-admin</code> login page will stop working. Use this address instead — save it somewhere safe.</p>

				<label style="display:grid;gap:6px;font-weight:600;margin-bottom:16px;">Block after this many wrong passwords
					<input type="number" name="pn_sec_max_attempts" min="1" max="20" value="<?php echo esc_attr( $max ); ?>" style="width:100px;">
				</label>
				<label style="display:grid;gap:6px;font-weight:600;margin-bottom:20px;">Block for this many minutes
					<input type="number" name="pn_sec_lockout_minutes" min="1" max="1440" value="<?php echo esc_attr( $mins ); ?>" style="width:100px;">
				</label>

				<label style="display:block;font-weight:600;margin-bottom:6px;">Allowed IP addresses (never blocked — one per line)</label>
				<textarea name="pn_sec_whitelist" id="pn-sec-whitelist" rows="4" style="width:100%;font-family:monospace;"><?php echo esc_textarea( $whitelist ); ?></textarea>
				<p style="color:#666;margin-top:6px;margin-bottom:20px;font-size:13px;">Your current address is <code><?php echo esc_html( $my_ip ); ?></code>. <a href="#" id="pn-sec-add-ip">Add it to the list</a></p>
				<script>
				document.getElementById('pn-sec-add-ip').addEventListener('click', function(e){
					e.preventDefault();
					var f = document.getElementById('pn-sec-whitelist');
					f.value = f.value.trim() ? f.value.trim() + '\n<?php echo esc_js( $my_ip ); ?>' : '<?php echo esc_js( $my_ip ); ?>';
				});
				</script>

				<input type="submit" class="button button-primary" value="Save Login Security Settings" style="background:linear-gradient(135deg,#19aeb8,#0a5a78);border-color:#19aeb8;border-radius:6px;padding:8px 22px;height:auto;font-size:14px;font-weight:700;">
			</form>
		</div>

		<div style="max-width:760px;margin-top:24px;background:#fff;border:1px solid #c3c4c7;border-radius:8px;padding:28px 32px;">
			<h2 style="margin-top:0;">Two-factor login (2FA)</h2>
			<p>Each admin turns this on for their own account from <a href="<?php echo esc_url( admin_url( 'profile.php' ) ); ?>#pn-2fa">their own Profile page</a>, under "Two-Factor Authentication". It is off for everyone until they set it up themselves, so turning this theme feature on will not lock anyone out.</p>
		</div>
	</div>
	<?php
}

function pn_sec_save_settings() {
	if ( ! isset( $_POST['pn_sec_settings_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['pn_sec_settings_nonce'] ) ), 'pn_sec_save_settings' ) || ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$slug = sanitize_title( wp_unslash( $_POST['pn_sec_login_slug'] ?? '' ) );
	update_option( 'pn_sec_login_slug', $slug ? $slug : 'pn-secure-access' );
	update_option( 'pn_sec_max_attempts', max( 1, (int) ( $_POST['pn_sec_max_attempts'] ?? 5 ) ) );
	update_option( 'pn_sec_lockout_minutes', max( 1, (int) ( $_POST['pn_sec_lockout_minutes'] ?? 30 ) ) );
	$lines = array_filter( array_map( 'trim', explode( "\n", sanitize_textarea_field( wp_unslash( $_POST['pn_sec_whitelist'] ?? '' ) ) ) ) );
	$valid = array_filter( $lines, function ( $ip ) {
		return false !== filter_var( $ip, FILTER_VALIDATE_IP );
	} );
	update_option( 'pn_sec_whitelist', implode( "\n", $valid ) );
	wp_safe_redirect( admin_url( 'admin.php?page=pixelnooks-login-security&pn_sec_updated=1' ) );
	exit;
}
add_action( 'admin_post_pn_sec_save_settings', 'pn_sec_save_settings' );
