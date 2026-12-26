# Alih Aksara Lampung

Kode sumber situs **[aksara.terus.in/lampung](https://aksara.terus.in/lampung/)**: alat gratis untuk menulis aksara Lampung (Had Lampung, Surat Lampung).

Aksara Lampung adalah abugida turunan aksara Kawi dari Lampung, Sumatra bagian selatan:

- 19 huruf induk (kelabai surat): a ka ga nga ca ja nya ta da na pa ba ma ya ra la wa sa ha, masing-masing berbunyi a;
- anak huruf (benah surat): ulan i dan é, bicek e (pepet) di atas; bitan u dan o di bawah; datas n, tekelubang ng, rejenjung r di atas; tekelungau w di bawah; tekelingai ai dan keleniah h di samping;
- nengen mematikan huruf;
- pada suku tertutup, tanda vokal pindah ke antara kedua huruf: TIP = ta ·ulan· pa nengen;
- tanda vokal atas ditulis di kiri dan tanda konsonan atas di kanan huruf, jadi keduanya tidak bertumpuk.

Situs ini mengikuti bentuk baku hasil musyawarah 1985 yang diajarkan di sekolah. Beberapa pilihannya adalah buatan situs ini: bunyi r yang ditulis gh/kh ditulis dengan huruf ra (huruf gra hanya di tabel), vokal tanpa konsonan memakai huruf a sebagai pembawa, f, v, z, q, x ditulis p, b, j, k, ks, dan spasi antarkata tetap dipakai.

Aksara Lampung **belum ada di Unicode** (usulan blok U+1E700, L2/25-247). Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Pesagi**, turunan font Lampung karya Ridwan Maulana.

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
| U+E228–U+E22A | salinan ulan i, bicek, ulan é (kode cadangan untuk tanda yang bertumpuk; bentuknya sama) |
| U+E230–U+E234 | tanda vokal di antara dua huruf (suku tertutup) |

Glifnya berasal dari font **Lampung** karya Ridwan Maulana ([Writing Tradition Project](https://bit.ly/Font_MenulisTradisi), SIL Open Font License 1.1), yang aslinya menaruh aksara di slot huruf Latin. Berkas asli beserta OFL.txt dan FONTLOG.txt-nya disimpan di `_alat/sumber/`. `_alat/buat-font.py` (FontForge: `fontforge -lang=py -script _alat/buat-font.py`) memindahkan glifnya ke Area Penggunaan Pribadi, membuang slot Latin, dan menambah tanda vokal di antara dua huruf. Anak huruf berlebar nol, jadi penempatannya tidak memerlukan fitur OpenType. Karena "Lampung" adalah Reserved Font Name milik font asli, versi turunan ini bernama **Pesagi**, dari Gunung Pesagi, gunung tertinggi di Lampung. Rentang U+E200 dipilih agar tidak bertabrakan dengan font aksara lain di situs ini (Tambo Alam, Adil Talino, Lut Tawar, Nunusaku, Batang Ai).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraLampung.alihAksara(teks)`, `AksaraLampung.analisis(teks)`, `AksaraLampung.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-lampung.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Pesagi** (turunan font Lampung karya Ridwan Maulana): SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
