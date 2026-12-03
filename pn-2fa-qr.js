/*
 * Pixel Nooks login security — renders the 2FA setup QR code.
 * Uses the qrcodegen library (Project Nayuki, MIT License) loaded just before this file.
 * Runs entirely in the browser; the otpauth secret never leaves the page.
 */
document.addEventListener( 'DOMContentLoaded', function () {
	var el = document.getElementById( 'pn-2fa-qr' );
	if ( ! el || typeof qrcodegen === 'undefined' ) {
		return;
	}
	var uri = el.getAttribute( 'data-uri' );
	if ( ! uri ) {
		return;
	}
	try {
		var qr = qrcodegen.QrCode.encodeText( uri, qrcodegen.QrCode.Ecc.MEDIUM );
		var border = 2;
		var size = qr.size;
		var scale = Math.max( 4, Math.floor( 220 / ( size + border * 2 ) ) );
		var dim = ( size + border * 2 ) * scale;
		var parts = [
			'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + dim + ' ' + dim + '" width="' + dim + '" height="' + dim + '" shape-rendering="crispEdges" role="img" aria-label="Two-factor setup QR code"><rect width="100%" height="100%" fill="#fff"/>'
		];
		for ( var y = 0; y < size; y++ ) {
			for ( var x = 0; x < size; x++ ) {
				if ( qr.getModule( x, y ) ) {
					parts.push( '<rect x="' + ( ( x + border ) * scale ) + '" y="' + ( ( y + border ) * scale ) + '" width="' + scale + '" height="' + scale + '" fill="#000"/>' );
				}
			}
		}
		parts.push( '</svg>' );
		el.innerHTML = parts.join( '' );
	} catch ( e ) {
		el.textContent = '';
	}
} );
