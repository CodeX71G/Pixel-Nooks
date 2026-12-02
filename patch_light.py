s=open('build_v4.py').read()
def rp(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# 1) light CSS generator appended to main.css
rp("W('assets/css/main.css', ff + G.CSS + EXTRA)", r'''LT = 'html[data-theme=light]'
ISL = ':is(.chat,.glass,.cbox,.con .panel,.solo .panel)'
INL = [('color', '#8b9fa9', '#51656f'), ('color', '#586d78', '#71848d'), ('color', '#e8f1f4', '#0d1b21'), ('color', '#fff', '#071319'), ('color', '#5fe3cf', '#0b8f8a'),
       ('color', '#c9d6dc', '#2c3f48'), ('color', '#9ff5e8', '#0a7f7a'), ('color', '#ffb3b5', '#b3262c'), ('color', '#f4b24a', '#9a6100'), ('color', '#ff8a8d', '#b3262c'),
       ('border-bottom', '1px solid rgba(140,200,220,.07)', '1px solid rgba(10,50,60,.1)'), ('border', '1px solid rgba(140,200,220,.08)', '1px solid rgba(10,50,60,.1)'),
       ('border', '1px solid rgba(140,200,220,.09)', '1px solid rgba(10,50,60,.1)'), ('border', '1px solid rgba(140,200,220,.2)', '1px solid rgba(10,50,60,.18)'),
       ('background', 'rgba(255,255,255,.02)', 'rgba(10,50,60,.03)'), ('background', '#06131b', '#ffffff'), ('background', '#071b24', '#f0faf9'), ('background', '#051018', '#ffffff'),
       ('background', '#0c2731', '#e4f4f3'), ('background', '#0b2a33', '#e4f4f3'), ('background', '#061620', '#ffffff')]
light = [f"{LT} .pn{{background:#f4f7f8!important;color:#0d1b21!important;--line:rgba(10,50,60,.12)}}"]
for p, d, l in INL:
    light.append(f'{LT} .pn [style*="{p}: {d}"]:not({ISL} *):not({ISL}){{{p}:{l}!important}}')
light.append(LT + r""" {color-scheme:light;scrollbar-color:#c3d4d9 #f4f7f8}
html[data-theme=light] ::-webkit-scrollbar-track{background:#f4f7f8}html[data-theme=light] ::-webkit-scrollbar-thumb{background:#c3d4d9;border-color:#f4f7f8}
html[data-theme=light] body{background:#f4f7f8}
html[data-theme=light] .pn a{color:#0b8f8a}html[data-theme=light] .pn a:hover{color:#06625e}
html[data-theme=light] .pn a:not(.b):not(.qc):not(.row):not(.pitem):not(.lg):not(.tab):not(.svc):not(.bcard),html[data-theme=light] :is(.tab .tt,.tn,.gt,.svc .st,.bcard .bt,.acc .ico+div>div:first-child){background-image:linear-gradient(#0b8f8a,#0b8f8a)}
html[data-theme=light] .hd{background:#f4f7f8}
html[data-theme=light] .pn .nl{color:#51656f}html[data-theme=light] .pn .nl:hover,html[data-theme=light] .pn .nl.now{color:#071319}
html[data-theme=light] .pn .lg{color:#071319!important}
html[data-theme=light] .b2{border-color:rgba(10,50,60,.2);color:#0d1b21!important;background:#fff}html[data-theme=light] .b2:hover{border-color:#19aeb8}
html[data-theme=light] .pn .b1{color:#021015!important}
html[data-theme=light] .panel:not(.con .panel):not(.solo .panel){background:#fff;border-color:rgba(10,50,60,.12);box-shadow:0 24px 60px -36px rgba(10,40,50,.35)}
html[data-theme=light] .pn .qc{background:#fff;color:#0d1b21}
html[data-theme=light] .tab:hover{background:rgba(10,50,60,.04)}html[data-theme=light] .tab .tt,html[data-theme=light] .tab .td{color:#51656f}
html[data-theme=light] .con label.tab{border-color:transparent}
""" + ''.join(f"html[data-theme=light] .con:has(#s{i}:checked) label[for=s{i}]{{background:#fff;border-color:rgba(11,143,138,.35)}}html[data-theme=light] .con:has(#s{i}:checked) label[for=s{i}] .tt{{color:#071319}}" for i in range(1, 7)) + r"""
html[data-theme=light] .con:not(:has(.sr:checked)) label[for=s1]{background:#fff;border-color:rgba(11,143,138,.35)}html[data-theme=light] .con:not(:has(.sr:checked)) label[for=s1] .tt{color:#071319}
html[data-theme=light] .row:hover{background:rgba(10,50,60,.03)}
html[data-theme=light] .pn :is(.svc,.bcard,.tcard,.mcard,.kl li,.steps3 div){background:#fff;border-color:rgba(10,50,60,.12);color:#2c3f48}
html[data-theme=light] .pn .bcard:hover{background:#fff}
html[data-theme=light] .pn :is(.svc .st,.bcard .bt,.mcard b,.tstep .tn2,.pgh h1,.ptitle,.endbox b,.prose h2,.prose h3){color:#071319}
html[data-theme=light] .pn :is(.svc .sd,.bcard .be,.tcard .tr,.mcard div,.pgh p.lead,.crumb,.crumb a,.tstep .tx,.endbox span,.fcols ul a){color:#51656f}
html[data-theme=light] .pn :is(.bcard time,.tcard .tc,.fcols h3,.meta,.toc b){color:#71848d}
html[data-theme=light] .pn :is(.svc .spr,.tstep .tm,.steps3 div::before,.bcard .bf span:last-child){color:#0b8f8a}
html[data-theme=light] .tav{background:#e4f4f3;color:#0a7f7a}
html[data-theme=light] .sico{background:rgba(11,143,138,.08);border-color:rgba(11,143,138,.25);color:#0b8f8a}
html[data-theme=light] .ico{background:rgba(11,143,138,.08);border-color:rgba(11,143,138,.25);color:#0b8f8a}
html[data-theme=light] .tstep::before{background:#f4f7f8;border-color:#0b8f8a}
html[data-theme=light] .fpanel{background:#fff;border-color:rgba(10,50,60,.14);box-shadow:0 30px 70px -40px rgba(10,40,50,.4)}
html[data-theme=light] .ocard{border-color:#cfdde2}html[data-theme=light] .ocard b{color:#0d1b21}html[data-theme=light] .ocard span{color:#51656f}html[data-theme=light] .ocard:has(input:checked){background:#e9f7f6;border-color:#19aeb8}
html[data-theme=light] .flab{color:#2c3f48}
html[data-theme=light] .inp{background:#f7fafb;border-color:#cfdde2;color:#0d1b21}
html[data-theme=light] .ann{background:#e6f1f2;color:#2c3f48}
html[data-theme=light] .prose{color:#2c3f48}html[data-theme=light] .pn .prose a{color:#0b8f8a}html[data-theme=light] .prose code{background:#e6f1f2;color:#06625e}html[data-theme=light] .prose pre{background:#fff}html[data-theme=light] .prose blockquote{color:#0d1b21}
html[data-theme=light] .toc,html[data-theme=light] .endbox{background:#fff}html[data-theme=light] .toc a{color:#2c3f48}
html[data-theme=light] .pager .page-numbers{color:#2c3f48}
html[data-theme=light] .fok{color:#06625e}html[data-theme=light] .ferr{color:#b3262c}
html[data-theme=light] .mnav ul a{color:#0d1b21}
html[data-theme=light] .ptx{color:#51656f}
html[data-theme=light] .bd{background:rgba(10,50,60,.03)}
html.tt-run *,html.tt-run *::before{transition:background-color .35s ease,color .35s ease,border-color .35s ease!important}
""")
W('assets/css/main.css', ff + G.CSS + EXTRA + '\n/* light mode */\n' + '\n'.join(light))''')
# 2) toggle button css (both modes)
rp("/* announcement */", """/* theme toggle */
.tgl{display:inline-flex;width:38px;height:38px;align-items:center;justify-content:center;border-radius:9px;border:1px solid rgba(140,200,220,.2);background:none;color:#c9d6dc;cursor:pointer;transition:border-color .2s,color .2s}
.tgl:hover{border-color:#5fe3cf;color:#fff}html[data-theme=light] .tgl{border-color:rgba(10,50,60,.2);color:#2c3f48}html[data-theme=light] .tgl:hover{color:#071319;border-color:#19aeb8}
.tgl .mo{display:none}html[data-theme=light] .tgl .mo{display:block}html[data-theme=light] .tgl .su{display:none}
.tgl svg{transition:transform .5s cubic-bezier(.2,.7,.2,1)}.tgl:hover svg{transform:rotate(25deg)}
/* announcement */""")
# 3) header button
TG = '<button class="tgl theme-toggle" type="button" aria-label="Switch light or dark mode"><svg class="su" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="mo" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/></svg></button>'
rp("hd = hd.replace('<button class=\"mob\" type=\"button\" aria-label=\"Open menu\"'", "hd = hd.replace('<a class=\"nl desk\" href=\"Contact.dc.html\">Contact</a>', '<a class=\"nl desk\" href=\"Contact.dc.html\">Contact</a>" + TG.replace("'", "\\'") + "')\nhd = hd.replace('<button class=\"mob\" type=\"button\" aria-label=\"Open menu\"'")
# 4) head script: theme before paint (same key as 3.5)
rp("""add_action( 'wp_head', function () { echo "<script>document.documentElement.classList.add('js')</script>\\n"; }, 0 );""",
   """add_action( 'wp_head', function () { echo "<script>(function(d){d.classList.add('js');var t='dark';try{t=localStorage.getItem('pixelnooks-theme')||'dark'}catch(e){}d.setAttribute('data-theme',t)})(document.documentElement)</script>\\n"; }, 0 );""")
# 5) toggle JS
rp("var rv = document.querySelectorAll('.rv, .stg');", """document.addEventListener('click', function (e) {
  var t = e.target.closest && e.target.closest('.theme-toggle'); if (!t) return;
  var h = document.documentElement, n = h.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
  h.classList.add('tt-run'); h.setAttribute('data-theme', n); try { localStorage.setItem('pixelnooks-theme', n); } catch (x) {}
  setTimeout(function () { h.classList.remove('tt-run'); }, 450);
});
var rv = document.querySelectorAll('.rv, .stg');""")
open('build_v4.py','w').write(s); print('ok')
