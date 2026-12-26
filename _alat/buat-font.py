# Membuat font "Pesagi" untuk aksara Lampung (Had Lampung, Surat Lampung).
# Pesagi adalah Versi Modifikasi (SIL Open Font License 1.1) dari font Lampung karya Ridwan Maulana
# (Writing Tradition Project, bit.ly/Font_MenulisTradisi); berkas aslinya ada di _alat/sumber/.
# Font asli menaruh aksara di slot huruf Latin (k = ka, i = ulan, ...). Di sini glifnya dipindah ke
# Area Penggunaan Pribadi U+E200–U+E234 dengan urutan usulan Unicode (U+1E7xx → U+E2xx), slot Latin dibuang,
# dan ditambah bentuk posisi untuk tanda vokal yang pindah ke antara dua huruf pada suku tertutup.
# "Lampung" adalah Reserved Font Name milik font asli, jadi font turunan ini memakai nama lain: Pesagi
# (Gunung Pesagi, gunung tertinggi di Lampung).
# Rentang ini tidak bertabrakan dengan Tambo Alam U+E000, Adil Talino U+E100–U+E12F, Lut Tawar U+E140–U+E15F,
# Nunusaku U+E180–U+E1AA, dan Batang Ai U+E1C0–U+E1FA.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, psMat, os, json

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
f = fontforge.open(os.path.join(AKAR, '_alat', 'sumber', 'Lampung-Regular.ttf'))
f.em = 1000   # skala ulang dari 2048
f.is_quadratic = False   # kerja dengan kurva kubik; diubah lagi saat dibuat TTF

# Slot Latin font asli (lihat bagan "Huruf – Aksara – Keyboard") → nama di sini
SUMBER = {
    'a': 'a', 'ka': 'k', 'ga': 'g', 'nga': 'N', 'ca': 'c', 'ja': 'j', 'nya': 'Y', 'ta': 't', 'da': 'd', 'na': 'n',
    'pa': 'p', 'ba': 'b', 'ma': 'm', 'ya': 'y', 'ra': 'r', 'la': 'l', 'wa': 'w', 'sa': 's', 'ha': 'h',
    'i': 'i', 'u': 'u', 'e': 'e', 'ng': 'M', 'n': 'L', 'y': 'I', 'r': 'R', 'w': 'U', 'h': 'H',
    'nengen': 'x', 'matahari': 'A', 'ee': 'E', 'o': 'o',
    'gra': 'G', 'koma': ',', 'titik': '.', 'seru': 'S', 'tanya': 'T',
}
KODE = {n: 0xE200 + i for i, n in enumerate(['a', 'ka', 'ga', 'nga', 'ca', 'ja', 'nya', 'ta', 'da', 'na', 'pa', 'ba', 'ma', 'ya', 'ra', 'la', 'wa', 'sa', 'ha'])}
KODE.update({'i': 0xE213, 'u': 0xE214, 'e': 0xE215, 'ng': 0xE216, 'n': 0xE217, 'y': 0xE218, 'r': 0xE219, 'w': 0xE21A, 'h': 0xE21B,
             'nengen': 0xE21C, 'matahari': 0xE21D, 'bulan': 0xE21E, 'ee': 0xE21F, 'o': 0xE220,
             'gra': 0xE221, 'koma': 0xE222, 'titik': 0xE223, 'seru': 0xE224, 'tanya': 0xE225})
# Font asli sudah menaruh tanda vokal atas di kiri dan tanda konsonan atas di kanan, jadi keduanya tidak bertumpuk.
# Kode "dinaikkan" (dipakai mesin bila vokal atas bertemu konsonan atas) cukup berisi glif yang sama.
TINGGI = {'i': 0xE228, 'e': 0xE229, 'ee': 0xE22A}
ANTARA = {'i': 0xE230, 'u': 0xE231, 'e': 0xE232, 'ee': 0xE233, 'o': 0xE234}
TANDA_NOL = ['i', 'u', 'e', 'ng', 'n', 'r', 'w', 'ee', 'o']   # anak huruf berlebar nol


def salin(dari, ke, nama):
    f.selection.select(('unicode',), ord(dari)); f.copy()
    f.createChar(ke, nama)
    f.selection.select(('unicode',), ke); f.paste()
    g = f[ke]; g.glyphname = nama
    return g


for n, ch in SUMBER.items():
    g = salin(ch, KODE[n], 'lp.' + n)
    if n in TANDA_NOL: g.width = 0
for n, kode in TINGGI.items():
    salin(SUMBER[n], kode, 'lp.' + n + '.tinggi').width = 0
for n, kode in ANTARA.items():
    # Pindahkan tanda ke batas antara dua huruf (titik pena), sedikit masuk ke huruf kedua
    g = salin(SUMBER[n], kode, 'lp.' + n + '.antara')
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(40 - (x0 + x1) / 2, 0))
    g.width = 0

# Tanda bulan (penutup teks) tidak ada di font asli: lingkaran setebal goresan titik
b = f.createChar(KODE['bulan'], 'lp.bulan')
pen = b.glyphPen()
k, cx, cy, r = 0.5523, 160, 230, 150
pen.moveTo((cx, cy + r)); pen.curveTo((cx + k * r, cy + r), (cx + r, cy + k * r), (cx + r, cy)); pen.curveTo((cx + r, cy - k * r), (cx + k * r, cy - r), (cx, cy - r))
pen.curveTo((cx - k * r, cy - r), (cx - r, cy - k * r), (cx - r, cy)); pen.curveTo((cx - r, cy + k * r), (cx - k * r, cy + r), (cx, cy + r)); pen.closePath()
pen = None
b.stroke('circular', 40, 'round', 'round'); b.removeOverlap(); b.correctDirection(); b.width = 330

# Buang slot Latin dan fitur font asli (pecahan, ligatur Latin); simpan hanya spasi dan PUA
for l in list(f.gsub_lookups) + list(f.gpos_lookups):
    f.removeLookup(l)
SIMPAN = set(KODE.values()) | set(TINGGI.values()) | set(ANTARA.values()) | {0x20, 0xA0}
for g in list(f.glyphs()):
    if g.glyphname == '.notdef': continue
    if g.unicode not in SIMPAN: f.removeGlyph(g)
if 0xA0 not in [g.unicode for g in f.glyphs()]:
    nb = f.createChar(0xA0, 'nbspace'); nb.width = f[0x20].width

f.fontname, f.familyname, f.fullname = 'Pesagi-Regular', 'Pesagi', 'Pesagi Regular'
f.version = '1.0'
f.copyright = ('Copyright (c) 2017-2023, Ridwan Maulana (bit.ly/Font_MenulisTradisi), with Reserved Font Name Lampung. '
               'Copyright (c) 2026, Mahesa Muhammad Elba (aksara.terus.in/lampung): Pesagi, a modified version moved to the Private Use Area.')
nama = [x for x in f.sfnt_names if x[1] == 'Trademark']
f.sfnt_names = tuple(nama) + (
    ('English (US)', 'Copyright', f.copyright),
    ('English (US)', 'Family', 'Pesagi'), ('English (US)', 'SubFamily', 'Regular'),
    ('English (US)', 'Fullname', 'Pesagi Regular'), ('English (US)', 'PostScriptName', 'Pesagi-Regular'),
    ('English (US)', 'Version', 'Version 1.0'),
    ('English (US)', 'Designer', 'Ridwan Maulana (original glyphs); Mahesa Muhammad Elba (Private Use Area encoding, positional forms)'),
    ('English (US)', 'Vendor URL', 'https://aksara.terus.in/lampung/'),
    ('English (US)', 'License', 'This Font Software is licensed under the SIL Open Font License, Version 1.1.'),
    ('English (US)', 'License URL', 'https://openfontlicense.org'),
)

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Pesagi-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Pesagi-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
