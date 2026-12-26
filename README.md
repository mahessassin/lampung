# Alih Aksara Lampung

Kode sumber situs **[aksara.terus.in/lampung](https://aksara.terus.in/lampung/)**: alat gratis untuk menulis aksara Lampung (Had Lampung, Surat Lampung).

Aksara Lampung adalah abugida turunan aksara Kawi dari Lampung, Sumatra bagian selatan:

- 19 huruf induk (kelabai surat): a ka ga nga ca ja nya ta da na pa ba ma ya ra la wa sa ha, masing-masing berbunyi a;
- anak huruf (benah surat): ulan i dan é, bicek e (pepet) di atas; bitan u dan o di bawah; datas n, tekelubang ng, rejenjung r di atas; tekelungau w di bawah; tekelingai ai dan keleniah h di samping;
- nengen mematikan huruf;
- pada suku tertutup, tanda vokal pindah ke antara kedua huruf: TIP = ta ·ulan· pa nengen;
- bila tanda vokal atas bertemu tanda konsonan atas, tanda konsonan lebih dekat ke huruf dan tanda vokal naik.

Situs ini mengikuti bentuk baku hasil musyawarah 1985 yang diajarkan di sekolah. Beberapa pilihannya adalah buatan situs ini: bunyi r yang ditulis gh/kh ditulis dengan huruf ra (huruf gra hanya di tabel), vokal tanpa konsonan memakai huruf a sebagai pembawa, f, v, z, q, x ditulis p, b, j, k, ks, dan spasi antarkata tetap dipakai.

Aksara Lampung **belum ada di Unicode** (usulan blok U+1E700, L2/25-247). Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Pesagi** buatan situs ini.

- **Alih aksara**: ubah tulisan Latin ke aksara Lampung dan sebaliknya.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Lampung, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Lampung**: semboyan, falsafah hidup, kain, dan mahkota dari tanah Lampung.

## Font Pesagi

| Kode | Isi |
|---|---|
| U+E200–U+E212 | 19 huruf induk, urutan usulan Unicode |
| U+E213–U+E21C | anak huruf i u e ng n ai r w h, nengen |
| U+E21D–U+E225 | tanda matahari, bulan, ulan é, bitan o, gra, koma, titik, seru, tanya |
| U+E228–U+E22A | ulan i, bicek, ulan é yang dinaikkan (di atas tanda konsonan atas) |
| U+E230–U+E234 | tanda vokal di antara dua huruf (suku tertutup) |

Huruf selebar sama dan anak huruf lebarnya nol, jadi penempatannya tidak memerlukan fitur OpenType. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E200 dipilih agar tidak bertabrakan dengan font aksara lain di situs ini (Tambo Alam, Adil Talino, Lut Tawar, Nunusaku, Batang Ai). Nama font diambil dari Gunung Pesagi, gunung tertinggi di Lampung.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraLampung.alihAksara(teks)`, `AksaraLampung.analisis(teks)`, `AksaraLampung.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-lampung.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Pesagi**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
