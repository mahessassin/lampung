# Bangun ~/alih-aksara-lampung/index.html dari halaman Jawa (mengikuti buat-iban.py)
# Aksara Lampung (Had Lampung) belum ada di Unicode (usulan U+1E700): ditulis di Area Penggunaan Pribadi U+E200–U+E234
# dan ditampilkan dengan font Pesagi.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def af(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000

(SALAM, JUDUL, TERIMA, KATA_A, HURUF_A, ANAK_A, LAIN_A, TANYA_A, GAMBAR_A) = af(
    'Tabik pun', 'Had Lampung', 'Terima kasih', 'Lampung', 'Kelabai', 'Benah', 'Tanda', 'Tanya', 'Gambar')
C_LAMPUNG, C_TIP, C_PING, C_PULAU, C_SAI, C_TAPIS, C_GHADU, C_KAPI = af(
    'Lampung', 'tip', 'ping', 'pulau', 'sai', 'tapis', 'ghadu', 'kapi')
KA = '\uE201'   # huruf ka, ikon merek
LANG = 'ljp-Qaaa'
LANG_LATN = 'id'
AKSEN, AKSEN_GELAP = '#8a5a00', '#e9b949'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Lampung (Had Lampung) secara langsung, lengkap dengan anak huruf, nengen, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Lampung · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Lampung Online: Latin ke Aksara Lampung (Had Lampung) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Lampung: Latin ⇄ aksara Lampung (Had Lampung)')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/lampung')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/lampung'")
s = s.replace('aksara-jawa.png', 'aksara-lampung.png')
rep('content="#efe5d6" media', 'content="#f3ead7" media')
rep('content="#1e1712" media', 'content="#1a140b" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Lampung: siger emas di atas kain tapis bertulis aksara Lampung"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Pesagi-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Lampung (Had Lampung, Surat Lampung) dan sebaliknya. Aksara Lampung adalah abugida turunan Kawi dengan 19 huruf induk (kelabai surat), anak huruf (benah surat) di atas, di bawah, dan di samping huruf, serta nengen untuk huruf mati. Aksara ini belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Pesagi, turunan font Lampung karya Ridwan Maulana. Ada uraian tiap suku kata, editor gambar, serta kata-kata budaya Lampung. Tampilannya berwarna emas siger dan merah tapis, dengan siger yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Lampung';src:url('fonts/Pesagi-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:115%;unicode-range:U+E200-E234}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Lampung'")
s = s.replace('"Aksara Jawa"', '"Aksara Lampung"')

# Palet: emas siger, merah marun kain tapis, krem, dan cokelat kayu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f3ead7,#1a140b);--g1:light-dark(#d9bf86,#5a4520);--g2:light-dark(#e4cf9f,#4a391b);--g3:light-dark(#eddcb8,#3a2d16);--g4:light-dark(#f4e8cf,#2b2111);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#7a5208,#a8802c);--lempeng-isi:light-dark(#6b1420,#5a1019);--kilau:light-dark(#ffffff,#fff6dc);--bulan:light-dark(#fbf5e8,#2a2112);--aksen-ink:light-dark(#ffffff,#2a1c00);\n'
       ' --kayu:light-dark(#5a3a24,#7a5238);--kain-tinta:#f0c75e;\n'
       ' --bg:light-dark(#fbf8f1,#110d07);--card:light-dark(#ffffff,#1b160d);--ink:light-dark(#221a0c,#f2ead8);\n'
       ' --soft:light-dark(#6b5d45,#bbaa88);--line:light-dark(#ece3cf,#3a3020);--hover:light-dark(#f7f0de,#2a2214);\n'
       ' --aks:light-dark(#221a0c,#f7efdc);')
for a, b in [('#3a2717', '#221a0c'), ('%233a2717', '%23221a0c'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#7a5208'), ('#f8f1e6', '#fcf8ee')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "emas: ['#f3dc9c', '#d4a63a']")
rep("sogan: ['#5a3518', '#26140a']", "tapis: ['#6b1420', '#2a060b']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'emas siger']").replace("['#221a0c', 'cokelat sogan']", "['#221a0c', 'cokelat tua']")

# ---------------- Hero: kain pua kumbu bertulis aksara Lampung ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 724px}\n'
    '.lempeng-svg text{font-family:\'Aksara Lampung\',sans-serif;fill:var(--kain-tinta)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-22px;height:200px;width:auto;max-width:none}')

# Siger: mahkota emas pengantin perempuan Lampung, berlekuk sembilan (Pepadun). Di bawahnya kain tapis merah marun
# bersulam emas, bertulis "Lampung" dalam aksara Lampung.
EMAS, EMAS_TUA, MARUN, KREM = '#e0b23a', '#9a6b0c', '#6b1420', '#f6e7c1'
TULISAN_A = af('Lampung')[0]
def lekuk(k):
    """Satu lekuk siger: daun runcing yang melengkung keluar, makin ke tengah makin tinggi."""
    cx = 262 + k * 31; t = 300 - abs(k) * 34; miring = k * 9
    puncak = (cx + miring, 430 - t)
    return (f'<path d="M{cx - 17},432 C{cx - 26},{432 - t * .45} {puncak[0] - 12},{puncak[1] + 40} {puncak[0]},{puncak[1]} '
            f'C{puncak[0] + 12},{puncak[1] + 40} {cx + 26},{432 - t * .45} {cx + 17},432 Z" fill="url(#emas)" stroke="{EMAS_TUA}" stroke-width="2"/>'
            f'<path d="M{cx},428 L{puncak[0]},{puncak[1] + 14}" stroke="{EMAS_TUA}" stroke-width="1.4" opacity=".7"/>'
            f'<circle cx="{puncak[0]:.1f}" cy="{puncak[1] - 6:.1f}" r="6" fill="{EMAS}" stroke="{EMAS_TUA}" stroke-width="1.5"/>'
            f'<circle cx="{cx + miring * .45:.1f}" cy="{432 - t * .5:.1f}" r="4" fill="{MARUN}"/>')
lekuk_semua = ''.join(lekuk(k) for k in sorted(range(-4, 5), key=abs, reverse=True))
pita_siger = (f'<path d="M112,430 Q262,404 412,430 L408,470 Q262,446 116,470 Z" fill="url(#emas)" stroke="{EMAS_TUA}" stroke-width="2"/>'
              + ''.join(f'<path d="M{x},{437 + abs(x - 262) * .03:.1f} l9,12 l-9,12 l-9,-12 Z" fill="{MARUN}"/>' for x in range(136, 400, 28)))
X0, X1, Y0, Y1 = 146, 378, 486, 724
TEPI = f'M{X0},{Y0} H{X1} V{Y1} H{X0} Z'
garis_tapis = ''.join(f'<rect x="{X0}" y="{y}" width="{X1 - X0}" height="{h}" fill="{EMAS}" opacity="{o}"/>'
                      for y, h, o in ((500, 6, .95), (512, 2, .8), (690, 2, .8), (698, 6, .95)))
zigzag = ''.join(f'<path d="M{X0 + 8},{y} ' + ' '.join(f'L{X0 + 8 + i * 18},{y + (9 if i % 2 else 0)}' for i in range(1, 13)) + f'" fill="none" stroke="{EMAS}" stroke-width="2.2"/>'
                 for y in (528, 668))
ketupat_tapis = ''.join(f'<path d="M{x},{y - 11} l9,11 l-9,11 l-9,-11 Z" fill="none" stroke="{EMAS}" stroke-width="1.6"/>' for x in range(166, 370, 24) for y in (553, 650))
tulisan = f'<text x="262" y="626" text-anchor="middle" font-size="64">{TULISAN_A}</text>'
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".45"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <linearGradient id="emas" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#f7dc7a"/><stop offset=".55" stop-color="{EMAS}"/><stop offset="1" stop-color="#b8860b"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="M100,60 H424 V740 H100 Z"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="380" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Ombak Teluk Lampung -->
      <path d="M-40,742 C40,728 90,752 160,740 S280,726 340,740 S460,752 560,740"/>
      <path d="M20,766 C90,756 140,774 210,764 S330,752 400,764 S500,774 580,764"/>
      <path d="M-40,170 C40,156 90,182 160,170 S280,156 340,170"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Siger berlekuk sembilan di atas kain tapis. Tulisannya dalam aksara Lampung: LAMPUNG. -->
      <g id="lempeng" role="presentation">
        <path d="{TEPI}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="3"/>
        {garis_tapis}{zigzag}{ketupat_tapis}
        <g style="fill:{EMAS}">{tulisan.replace('<text ', '<text style="fill:var(--kain-tinta)" ')}</g>
        {lekuk_semua}{pita_siger}
        <g clip-path="url(#atap-klip)"><rect x="100" y="60" width="324" height="690" fill="url(#kilau)" opacity=".9"/></g>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: siger bergoyang dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik siger: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 4).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 720;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Had Lampung';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../rejang/" title="Alih aksara Rejang">Aksara Rejang</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Lampung</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-lampung">Kata Lampung</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Tabik pun</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Lampung</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-lampung">Kata Lampung</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../rejang/">Aksara Rejang</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Lampung (Had Lampung) dari Sumatra bagian selatan: 19 huruf induk, anak huruf, dan nengen. Ketik dalam huruf Latin, aksaranya langsung muncul. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Pesagi yang disertakan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Had Lampung").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Had Lampung di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Tabik pun.
Sang Bumi Ruwa Jurai.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Lampung yang disalin dari situs ini. Awal kalimat otomatis diberi huruf kapital.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Tiap huruf induk berbunyi a. Anak huruf menambah vokal atau konsonan akhir, dan <b>nengen</b> mematikan huruf. '
       f'Pada suku tertutup, tanda vokal pindah ke antara dua huruf: <b>tip</b> → <span class="aks">{C_TIP}</span>. '
       f'Tanda vokal atas ditulis di kiri dan tanda konsonan atas di kanan, jadi tidak bertumpuk: <b>ping</b> → <span class="aks">{C_PING}</span>. Angka dan tanda baca tetap Latin.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Lampung</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Lampung di aplikasi lain?</b> Aksara ini belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Pesagi terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Pesagi-Regular.ttf" download>Unduh font Pesagi</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Lampung',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, INDUK, TANDA, HURUF } = window.AksaraLampung;")
s = s.replace("'aksj-'", "'akslp-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Lampung')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Lampung';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Lampung' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = a === 'maju' ? '{LANG}' : '{LANG_LATN}';\n    latin.lang = a === 'maju' ? '{LANG_LATN}' : '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Lampung', 'Bandar Lampung', 'Krakatau', 'Way Kambas', 'Pesagi', 'Liwa', 'Metro', 'Kotabumi', 'Menggala', 'Gamolan'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  // Huruf induk (kelabai surat): 19 huruf, bervokal a
  $('g-wyanjana').innerHTML = HURUF.map(h => tile(INDUK[h], h, '')).join('');
  // Anak huruf (benah surat), dicontohkan pada huruf ka
  const ANAK = [['ki', 'ulan i'], ['ké', 'ulan é'], ['ke', 'bicek e'], ['ku', 'bitan u'], ['ko', 'bitan o'], ['kan', 'datas n'], ['kang', 'tekelubang ng'],
    ['kar', 'rejenjung r'], ['kau', 'tekelungau w'], ['kai', 'tekelingai ai'], ['kah', 'keleniah h'], ['k', 'nengen']];
  $('g-ngimbang').innerHTML = ANAK.map(([l, n]) => tile(alihAksara(l), l, n)).join('');
  // Tanda lain dari pembakuan 1985: hanya untuk dilihat, tidak disisipkan
  const LAIN = [['gra', 'gra', 'huruf ke-20 (1985)'], ['koma', ',', 'koma'], ['titik', '.', 'beradu titik'], ['seru', '!', 'seru'], ['tanya', '?', 'ngulih tanya'],
    ['matahari', '☀', 'tanda matahari'], ['bulan', '☾', 'tanda bulan']];
  $('g-sandhangan').innerHTML = LAIN.map(([k, l, n]) => tile(TANDA[k], l, n, '')).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai aksara Lampung hanya bila font Pesagi terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Lampung (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': 'Sang Bumi Ruwa Jurai', 'a': 'Semboyan Provinsi Lampung: satu bumi, dua golongan. Dua golongan itu adalah masyarakat adat Pepadun di pedalaman dan Saibatin di pesisir, yang hidup bersama di satu tanah.',
     's': 'Semboyan'},
    {'l': 'Piil pesenggiri', 'a': 'Falsafah hidup orang Lampung tentang harga diri: hidup terhormat, menjaga nama baik, dan bertanggung jawab. Unsurnya antara lain juluk adek, nemui nyimah, nengah nyappur, dan sakai sambayan.',
     's': 'Falsafah'},
    {'l': 'Nemui nyimah', 'a': 'Ramah dan murah hati kepada tamu. Tamu disambut dengan baik dan dijamu dengan apa yang ada, salah satu unsur piil pesenggiri.',
     's': 'Falsafah'},
    {'l': 'Sakai sambayan', 'a': 'Tolong-menolong dan gotong royong, saling membantu dalam pekerjaan dan hajat bersama. Juga salah satu unsur piil pesenggiri.',
     's': 'Falsafah'},
    {'l': 'Tapis', 'a': 'Kain tenun khas perempuan Lampung yang disulam benang emas atau perak. Dipakai sebagai sarung dalam upacara adat, dengan motif kapal, pucuk rebung, dan tumbuhan.',
     's': 'Kain'},
    {'l': 'Siger', 'a': 'Mahkota emas pengantin perempuan Lampung, berlekuk sembilan pada adat Pepadun dan tujuh pada adat Saibatin. Bentuknya menjadi lambang Provinsi Lampung.',
     's': 'Mahkota'},
]
for k in KATA_DATA:
    k['x'] = af(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="{LANG_LATN}">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-lampung"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Sai Bumi Ruwa Jurai</p>
    <h2>Kata-kata Lampung</h2>
    <p class="isi">Semboyan, falsafah hidup, kain, dan mahkota dari tanah Lampung, ditulis dalam aksara Lampung. Klik <b>Tulis di alat</b> untuk melihat uraian tiap simbolnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Lampung */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Lampung: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf aksara Lampung</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf diambil dari font Lampung karya Ridwan Maulana (Writing Tradition Project), mengikuti bentuk yang diajarkan di sekolah. Kodenya di Area Penggunaan Pribadi Unicode, karena aksara Lampung belum ada di Unicode.</p>
  </div>
  <h3>Kelabai surat <span class="aks" aria-hidden="true">{HURUF_A}</span><small>19 huruf induk, berbunyi a</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Benah surat <span class="aks" aria-hidden="true">{ANAK_A}</span><small>anak huruf, dicontohkan pada huruf ka</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda lain <span class="aks" aria-hidden="true">{LAIN_A}</span><small>hanya untuk dilihat; situs ini memakai tanda baca Latin</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: <a href="https://www.unicode.org/L2/L2025/25247-lampung-script.pdf">Updated Proposal to Encode the Lampung Script</a> (Febri Muhammad Nasrullah, L2/25-247, 2025); '
               '<a href="https://www.unicode.org/L2/L2022/22044-lampung.pdf">Proposal to Encode Lampung</a> (Anshuman Pandey, L2/22-044); '
               '<a href="https://id.wikipedia.org/wiki/Aksara_Lampung">Wikipedia: Aksara Lampung</a>.')
FAQ = [
    ('Apa itu aksara Lampung?',
     'Aksara Lampung, disebut juga Had Lampung atau Surat Lampung, adalah aksara orang Lampung di Sumatra bagian selatan. Aksara ini turunan aksara Kawi dan sekeluarga dengan aksara Rejang dan Incung. Dulu ditulis di bambu, kulit kayu, dan tanduk. Ada 19 huruf induk (kelabai surat) yang masing-masing berbunyi a, ditambah anak huruf (benah surat) untuk mengubah vokal atau menambah konsonan akhir, dan nengen untuk mematikan huruf.',
     'Aksara Lampung, disebut juga <b>Had Lampung</b> atau <i>Surat Lampung</i>, adalah aksara orang Lampung di Sumatra bagian selatan. Aksara ini turunan aksara Kawi dan sekeluarga dengan aksara <a href="../rejang/">Rejang</a> dan <a href="../incung/">Incung</a>. Dulu ditulis di bambu, kulit kayu, dan tanduk. Ada <b>19 huruf induk</b> (<i>kelabai surat</i>) yang masing-masing berbunyi a, ditambah <b>anak huruf</b> (<i>benah surat</i>) untuk mengubah vokal atau menambah konsonan akhir, dan <b>nengen</b> untuk mematikan huruf.'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Lampung belum ada di Unicode, standar huruf komputer. Usulannya sedang diajukan dengan nama blok Lampung di U+1E700. Sementara itu, situs ini menaruh hurufnya di Area Penggunaan Pribadi (Private Use Area) U+E200–U+E234, yang hanya tampil dengan font Pesagi yang disertakan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Lampung belum ada di <b>Unicode</b>, standar huruf komputer. Usulannya sedang diajukan dengan nama blok Lampung di U+1E700. Sementara itu, situs ini menaruh hurufnya di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E200–U+E234, yang hanya tampil dengan font <b>Pesagi</b> yang disertakan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/Pesagi-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Bagaimana cara aksara Lampung menulis kata?',
     'Setiap huruf induk berbunyi a: ka, ga, nga, dan seterusnya. Vokal lain ditulis dengan anak huruf: ulan untuk i dan é di atas, bicek untuk e pepet di atas, bitan untuk u dan o di bawah. Konsonan akhir n, ng, r, w, ai, dan h juga punya anak huruf. Konsonan akhir lain ditulis dengan huruf yang dimatikan nengen. Pada suku tertutup seperti tip, tanda vokal pindah ke antara kedua huruf: ta, ulan, pa, nengen. Tanda vokal atas ditulis di kiri dan tanda konsonan atas di kanan, jadi pada kata seperti ping keduanya tidak bertumpuk.',
     'Setiap huruf induk berbunyi a: <i>ka, ga, nga</i>, dan seterusnya. Vokal lain ditulis dengan anak huruf: <b>ulan</b> untuk i dan é di atas, <b>bicek</b> untuk e pepet di atas, <b>bitan</b> untuk u dan o di bawah. Konsonan akhir n, ng, r, w, ai, dan h juga punya anak huruf. Konsonan akhir lain ditulis dengan huruf yang dimatikan <b>nengen</b>: <i>Lampung</i> ' + A_(C_LAMPUNG) + '.<br>Pada suku tertutup, tanda vokal pindah ke antara kedua huruf: <i>tip</i> ' + A_(C_TIP) + ' (ta, ulan, pa, nengen). Tanda vokal atas ditulis di kiri dan tanda konsonan atas di kanan, jadi keduanya tidak bertumpuk: <i>ping</i> ' + A_(C_PING) + '.'),
    ('Apakah semua aturan di situs ini pasti benar?',
     'Belum tentu. Situs ini mengikuti bentuk baku hasil musyawarah 1985 yang diajarkan di sekolah, sebagaimana dijelaskan dalam usulan Unicode. Bentuk dalam naskah lama beragam. Beberapa pilihan situs ini: ulan é dan bitan o dipakai walau baru muncul dalam pembakuan 1985; bunyi r Lampung yang ditulis gh atau kh ditulis dengan huruf ra, bukan huruf gra; vokal tanpa konsonan ditulis dengan huruf a sebagai pembawa; ai dan au di akhir suku ditulis dengan tekelingai dan tekelungau; f, v, z, q, x ditulis p, b, j, k, ks; dan spasi antarkata tetap dipakai, padahal tulisan tradisional tidak berspasi. Bila tahu aturan yang lebih tepat, kirim masukan lewat tombol Saran.',
     'Belum tentu. Situs ini mengikuti bentuk baku hasil musyawarah 1985 yang diajarkan di sekolah, sebagaimana dijelaskan dalam usulan Unicode. Bentuk dalam naskah lama beragam. Beberapa pilihan situs ini:<br>1. <b>Ulan é</b> dan <b>bitan o</b> dipakai walau baru muncul dalam pembakuan 1985.<br>2. Bunyi r Lampung yang ditulis <b>gh</b> atau <b>kh</b> ditulis dengan huruf ra, bukan huruf gra: <i>ghadu</i> ' + A_(C_GHADU) + '. Huruf gra hanya ditampilkan di tabel.<br>3. Vokal tanpa konsonan ditulis dengan huruf a sebagai pembawa.<br>4. <b>ai</b> dan <b>au</b> di akhir suku ditulis dengan tekelingai dan tekelungau: <i>sai</i> ' + A_(C_SAI) + ', <i>pulau</i> ' + A_(C_PULAU) + '.<br>5. <b>f, v, z, q, x</b> ditulis p, b, j, k, ks.<br>6. Spasi antarkata tetap dipakai, padahal tulisan tradisional tidak berspasi.<br>Bila tahu aturan yang lebih tepat, kirim masukan lewat tombol <b>Saran</b>.'),
    ('Apakah aksara Lampung masih diajarkan?',
     'Ya. Aksara Lampung diajarkan sebagai muatan lokal di sekolah-sekolah di Provinsi Lampung, dan Peraturan Gubernur Lampung Nomor 39 Tahun 2014 mewajibkan pelajaran bahasa dan aksara Lampung. Aksara ini juga tampil di papan nama jalan dan kantor di Lampung.',
     'Ya. Aksara Lampung diajarkan sebagai muatan lokal di sekolah-sekolah di Provinsi Lampung, dan Peraturan Gubernur Lampung Nomor 39 Tahun 2014 mewajibkan pelajaran bahasa dan aksara Lampung. Aksara ini juga tampil di papan nama jalan dan kantor di Lampung.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Lampung?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Lampung langsung muncul di sebelahnya. Sorot atau sentuh huruf untuk melihat cara membacanya. Untuk arah sebaliknya, pilih Aksara → Latin.',
     'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Lampung langsung muncul di sebelahnya: <i>Tabik pun</i> ' + A_(SALAM) + '. Sorot atau sentuh huruf untuk melihat cara membacanya. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Apakah aksara Lampung punya angka?',
     'Tidak. Aksara Lampung tidak punya angka sendiri, jadi angka ditulis dengan angka Latin. Pembakuan 1985 memuat tanda baca sendiri seperti koma, beradu titik, seru, dan ngulih tanya. Tanda-tanda itu ditampilkan di tabel, tetapi situs ini memakai tanda baca Latin.',
     'Tidak. Aksara Lampung tidak punya angka sendiri, jadi angka ditulis dengan angka Latin. Pembakuan 1985 memuat tanda baca sendiri seperti koma, beradu titik, seru, dan ngulih tanya. Tanda-tanda itu ditampilkan di <a href="#huruf">tabel</a>, tetapi situs ini memakai tanda baca Latin.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Bentuk hurufnya berasal dari font Lampung karya Ridwan Maulana (Writing Tradition Project), yang dirilis dengan lisensi SIL Open Font License 1.1. Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke Area Penggunaan Pribadi dengan urutan usulan Unicode dan menambahkan bentuk tanda vokal di antara dua huruf. Karena nama Lampung dicadangkan untuk font aslinya, font turunan ini diberi nama Pesagi, dari Gunung Pesagi, gunung tertinggi di Lampung.',
     'Bentuk hurufnya berasal dari <b>font Lampung karya Ridwan Maulana</b> (<a href="https://bit.ly/Font_MenulisTradisi">Writing Tradition Project</a>), yang dirilis dengan lisensi SIL Open Font License 1.1. Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke Area Penggunaan Pribadi dengan urutan usulan Unicode dan menambahkan bentuk tanda vokal di antara dua huruf. Karena nama <i>Lampung</i> dicadangkan untuk font aslinya, font turunan ini diberi nama <b>Pesagi</b>, dari Gunung Pesagi, gunung tertinggi di Lampung.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah alih aksara Lampung ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Lampung ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, Bilang-bilang, Sumbawa, Sunda Kuno, Lota, Gayo, Alifuru, dan Iban, '
                'serta font Sunda Pasangan, Tambo Alam, Yupa, Sangaji Kai, Adil Talino, Pakuan, Kelimutu, Lut Tawar, Nunusaku, dan Batang Ai.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in [
        ('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
        ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
        ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno'), ('lota', 'Lota'), ('gayo', 'Gayo'), ('alifuru', 'Alifuru')]) + ', dan <a href="../iban/">Iban</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Lampung</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/lampung/'; node['image'] = 'https://aksara.terus.in/lampung/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/lampung/#aplikasi'; node['name'] = 'Alih Aksara Lampung'
        node['url'] = 'https://aksara.terus.in/lampung/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/lampung/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Lampung (Had Lampung)', 'Alih aksara Lampung ke Latin', '19 huruf induk, anak huruf, dan nengen',
                               'Uraian tiap simbol', 'Editor gambar aksara Lampung', 'Kata-kata budaya Lampung', 'Font Pesagi (turunan font Lampung karya Ridwan Maulana)']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/lampung/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Lampung di halaman ini ditampilkan dengan font <a href="fonts/Pesagi-Regular.ttf" download>Pesagi</a>, turunan font Lampung karya Ridwan Maulana (SIL Open Font License 1.1), di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../rejang/">Rejang</a>, <a href="../incung/">Incung</a>, <a href="../kawi/">Kawi</a>, <a href="../jawi/">Jawi</a>, <a href="../batak/">Batak</a>, <a href="../lontara/">Lontara</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Pesagi: turunan font Lampung © 2017–2023 Ridwan Maulana (Writing Tradition Project), diubah oleh Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Lampung%20(Had%20Lampung)%20lengkap%20dengan%20anak%20huruf')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Flampung%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraLampung')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Lampung belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Lampung,')
rep('Agar tetap berbentuk aksara Lampung, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Lampung, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraLampung.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Tabik pun', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Tabik pun',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Sang Bumi\\nRuwa Jurai', jenis: 'dua', ukuran: 80, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in range(0xE201, 0xE213)) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Lampung di aksara.terus.in/lampung';")
rep("document.fonts.load('400 100px \"Aksara Lampung\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Lampung\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Lampung\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Lampung\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Lampung').replace('alih aksara Jawa ini', 'alih aksara Lampung ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/lampung')
s = s.replace('aksara Jawa', 'aksara Lampung').replace('Aksara Jawa', 'Aksara Lampung')
s = s.replace('aksara <a href="../jawa/">Lampung</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE1FF/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Lampung */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'lampung', '#22140f')
rep('.lead{', '.lead a{color:var(--aksen)}\n#lbl-kanan+.aks{margin-left:8px}\n.lead{')
assert not re.search(r'AksaraIban|AksaraAlifuru|BatangAi|E1C0|Sarawak|Dunging|[Pp]ua kumbu|Urup|Kenyalang|Selamat datai|Gawai', s), ('sisa Iban', re.findall(r'.{40}(?:AksaraIban|AksaraAlifuru|BatangAi|E1C0|Sarawak|Dunging|[Pp]ua kumbu|Urup|Kenyalang|Selamat datai|Gawai).{40}', s)[:5])
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran aksara Lampung</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
