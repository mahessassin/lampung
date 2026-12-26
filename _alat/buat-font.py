# Membuat font "Pesagi" untuk aksara Lampung (Had Lampung, Surat Lampung).
# Aksara ini belum ada di Unicode (usulan blok U+1E700, L2/25-247). Di sini dipakai Private Use Area U+E200–U+E234
# dengan urutan yang sama seperti usulan itu (U+1E7xx → U+E2xx), ditambah bentuk posisi untuk anak huruf
# (tanda vokal yang dinaikkan saat bertumpuk, dan tanda vokal yang pindah ke antara dua huruf pada suku tertutup).
# Rentang ini tidak bertabrakan dengan Tambo Alam U+E000, Adil Talino U+E100–U+E12F, Lut Tawar U+E140–U+E15F,
# Nunusaku U+E180–U+E1AA, dan Batang Ai U+E1C0–U+E1FA.
# Bentuknya mengikuti bentuk baku Musyawarah Pemuka Adat Lampung 1985 (Pudjiastuti 1996) yang diajarkan di sekolah,
# digambar ulang dengan goresan bulat dan miring.
# Nama font diambil dari Gunung Pesagi, tempat asal-usul orang Lampung dalam cerita Skala Brak.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, math, json

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 40
W = 500            # lebar semua huruf induk (sama, agar anak huruf bisa diletakkan tanpa OpenType)
TENGAH = -250      # titik tengah huruf sebelumnya, dilihat dari tanda berlebar nol
NAIK = 120         # tanda vokal atas dinaikkan bila ada tanda konsonan atas

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Pesagi-Regular', 'Pesagi', 'Pesagi Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 800, 200
f.os2_winascent, f.os2_windescent = 950, 300
f.hhea_ascent, f.hhea_descent = 950, -300
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 800, -200, 0


def O(cx, cy, rx, ry=None):
    ry = ry or rx
    k = 0.5523
    return [(cx, cy + ry), ('c', cx + k * rx, cy + ry, cx + rx, cy + k * ry, cx + rx, cy), ('c', cx + rx, cy - k * ry, cx + k * rx, cy - ry, cx, cy - ry),
            ('c', cx - k * rx, cy - ry, cx - rx, cy - k * ry, cx - rx, cy), ('c', cx - rx, cy + k * ry, cx - k * rx, cy + ry, cx, cy + ry)]


def L(*p):
    return list(p)


def busur(cx, cy, r, a0, a1, n=20, ry=None):
    ry = ry or r
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def geser(jalur, dx=0, dy=0):
    out = []
    for g in jalur:
        h = []
        for t in g:
            if t[0] == 'c': h.append(('c', t[1] + dx, t[2] + dy, t[3] + dx, t[4] + dy, t[5] + dx, t[6] + dy))
            else: h.append((t[0] + dx, t[1] + dy))
        out.append(h)
    return out


# ---------- Huruf induk (kelabai surat) ----------
# Kotak gambar: x 30..470, alas 0, puncak sekitar 340. Goresan miring naik ke kanan seperti tulisan tangan Lampung.
H = {}
H['a'] = [L((20, 60), (190, 250), (225, 150), (470, 300)), L((150, 210), (135, 0))]
H['ka'] = [L((20, 20), (175, 320)),
           [(165, 300), ('c', 205, 385, 285, 385, 275, 270), (260, 120)],
           [(270, 255), ('c', 320, 375, 400, 375, 390, 250), (370, 110)]]
H['ga'] = [L((40, 20), (220, 320)), [(215, 310), ('c', 270, 395, 345, 385, 335, 260), (315, 110)]]
H['nga'] = [L((20, 40), (200, 330), (235, 200), (470, 340)), L((215, 175), (195, 0))]
H['ca'] = [[(40, 310), (35, 120), ('c', 33, 70, 60, 55, 95, 70), (260, 190)], L((165, 300), (160, 30)),
           [(330, 320), ('c', 400, 290, 405, 150, 340, 100)]]
H['ja'] = [L((20, 170), (190, 205)), L((105, 320), (95, 0)),
           [(200, 300), (205, 200), (300, 215)], L((300, 330), (290, 50)), L((300, 215), (430, 250))]
H['nya'] = [L((20, 40), (175, 220)),
            [(175, 220), ('c', 200, 275, 235, 275, 245, 210), (265, 90), ('c', 275, 45, 320, 45, 335, 100), (470, 340)]]
H['ta'] = [L((20, 30), (250, 330)), [(140, 210), (205, 150), (130, 70), ('c', 165, 40, 235, 55, 330, 120)]]
H['da'] = [L((20, 140), (360, 330)), [(215, 240), (220, 95), ('c', 220, 40, 160, 25, 115, 70)]]
H['na'] = [L((20, 40), (160, 270)),
           [(158, 265), ('c', 195, 335, 250, 330, 250, 250), (240, 150)],
           [(245, 240), ('c', 285, 340, 370, 335, 360, 205), ('c', 350, 120, 320, 40, 285, 0)]]
H['pa'] = [[(50, 320), ('c', 20, 240, 15, 120, 50, 65), ('c', 80, 25, 125, 30, 165, 60), (470, 310)]]
H['ba'] = [[(50, 330), (48, 205), ('c', 47, 175, 65, 165, 95, 168), (225, 185), (430, 330)], L((225, 185), (215, 0))]
H['ma'] = [[(40, 320), ('c', 15, 200, 25, 70, 85, 65), ('c', 140, 62, 165, 140, 175, 270)],
           [(178, 220), ('c', 175, 110, 225, 65, 285, 80), (470, 320)]]
H['ya'] = [[(35, 250), (45, 90), ('c', 52, 35, 115, 35, 135, 95), (160, 210), ('c', 170, 75, 235, 45, 265, 105), (305, 300),
            ('c', 320, 365, 370, 365, 380, 320)]]
H['ra'] = [[(20, 30), (175, 230), ('c', 205, 295, 300, 295, 290, 220), ('c', 280, 150, 195, 140, 175, 175)], L((185, 150), (450, 270))]
H['la'] = [L((20, 20), (215, 190), (240, 110), (480, 310))]
H['wa'] = [L((20, 210), (215, 250)), L((165, 320), (145, 140)), L((50, 80), (420, 180))]
H['sa'] = [L((20, 110), (190, 150)), L((110, 310), (100, 15)), L((190, 150), (200, 265), (335, 255), (320, 60))]
H['ha'] = [[(40, 210), ('c', 15, 130, 35, 65, 95, 65), (300, 180), ('c', 340, 200, 350, 160, 335, 105)]]
# Huruf ke-20 (gra/gha/kha) dari 1985: hanya untuk tabel, bukan untuk alih aksara
H['gra'] = [[(70, 320), ('c', 50, 270, 65, 240, 105, 240), (350, 330)], L((50, 30), (300, 210), (320, 90))]

URUT_HURUF = ['a', 'ka', 'ga', 'nga', 'ca', 'ja', 'nya', 'ta', 'da', 'na', 'pa', 'ba', 'ma', 'ya', 'ra', 'la', 'wa', 'sa', 'ha']

# ---------- Anak huruf (benah surat) ----------
# Digambar berpusat di x = 0; tanda berlebar nol lalu digeser ke atas/bawah huruf sebelumnya.
ATAS = 450
T = {}
T['i'] = [busur(0, ATAS + 85, 46, 200, 340)]                                       # ulan (bunyi i)
T['e'] = [L((-8, ATAS + 15), (8, ATAS + 115))]                                     # bicek (pepet)
T['ee'] = [busur(0, ATAS + 20, 44, 20, 160)]                                       # ulan (bunyi é), 1985
T['ng'] = [L((-60, ATAS + 50), (60, ATAS + 55))]                                   # tekelubang
T['n'] = [L((-60, ATAS + 25), (45, ATAS + 60)), L((-45, ATAS + 75), (60, ATAS + 110))]   # datas
T['r'] = [[(-45, ATAS + 115), (-45, ATAS + 40), ('c', -45, ATAS + 18, -25, ATAS + 12, 0, ATAS + 18), (50, ATAS + 35), (48, ATAS + 105), (28, ATAS + 88)]]  # rejenjung
BAWAH = -70
T['u'] = [busur(0, BAWAH + 90, 70, 215, 325)]                                      # bitan (bunyi u)
T['o'] = [L((0, BAWAH), (-6, BAWAH - 110))]                                        # bitan (bunyi o), 1985
T['w'] = [busur(0, BAWAH - 10, 40, 180, 360)]                                      # tekelungau

# Tanda sejajar huruf (berlebar sendiri)
S = {}
S['y'] = ([L((60, 0), (75, 330))], 150)                                            # tekelingai (ai)
S['h'] = ([[(35, 250), (35, 90), ('c', 35, 35, 105, 35, 115, 90), (125, 190)], L((115, 110), (205, 250), (205, 50))], 260)   # keleniah
S['nengen'] = ([L((40, 0), (150, 330))], 200)                                       # nengen (mematikan vokal)
S['koma'] = ([[(40, 160), (45, 50), (150, 100)]], 200)
S['titik'] = ([O(90, 70, 42)], 190)
S['seru'] = ([L((45, 260), (45, 170)), L((110, 340), (110, 0))], 170)
S['tanya'] = ([L((40, 330), (40, 170), (170, 200)), L((140, 340), (150, 0))], 220)
SINAR = [L((150 + 75 * math.cos(math.radians(a)), 170 + 75 * math.sin(math.radians(a))), (150 + 130 * math.cos(math.radians(a + 18)), 170 + 130 * math.sin(math.radians(a + 18))))
         for a in range(0, 360, 45)]
S['matahari'] = ([O(150, 170, 50)] + SINAR, 300)                                    # pembuka teks
S['bulan'] = ([O(110, 170, 70)], 220)                                              # penutup teks

# ---------- Kode ----------
KODE = {}
for i, n in enumerate(URUT_HURUF): KODE[n] = 0xE200 + i
KODE.update({'i': 0xE213, 'u': 0xE214, 'e': 0xE215, 'ng': 0xE216, 'n': 0xE217, 'y': 0xE218, 'r': 0xE219, 'w': 0xE21A, 'h': 0xE21B,
             'nengen': 0xE21C, 'matahari': 0xE21D, 'bulan': 0xE21E, 'ee': 0xE21F, 'o': 0xE220,
             'gra': 0xE221, 'koma': 0xE222, 'titik': 0xE223, 'seru': 0xE224, 'tanya': 0xE225})
# Bentuk posisi: tanda vokal atas yang dinaikkan, dan tanda vokal di antara dua huruf (suku tertutup)
TINGGI = {'i': 0xE228, 'e': 0xE229, 'ee': 0xE22A}
ANTARA = {'i': 0xE230, 'u': 0xE231, 'e': 0xE232, 'ee': 0xE233, 'o': 0xE234}


def gambar(g, jalur):
    pen = g.glyphPen()
    for gores in jalur:
        if not gores: continue
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap(); g.correctDirection()


def buat(kode, nama, jalur, lebar):
    g = f.createChar(kode, nama)
    gambar(g, jalur)
    g.width = lebar
    return g


for n in URUT_HURUF + ['gra']:
    buat(KODE[n], 'lp.' + n, H[n], W)
for n, j in T.items():
    buat(KODE[n], 'lp.' + n, geser(j, TENGAH), 0)
for n, kode in TINGGI.items():
    buat(kode, 'lp.' + n + '.tinggi', geser(T[n], TENGAH, NAIK), 0)
for n, kode in ANTARA.items():
    buat(kode, 'lp.' + n + '.antara', geser(T[n], 0), 0)
for n, (j, lebar) in S.items():
    buat(KODE[n], 'lp.' + n, j, lebar)

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Pesagi-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Pesagi-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
