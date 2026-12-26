/*!
 * Alih aksara Lampung: mesin alih aksara Latin ⇄ aksara Lampung (Had Lampung)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/lampung
 */
// Aksara Lampung (Had Lampung, Surat Lampung) adalah abugida turunan Kawi dari Lampung, Sumatra bagian selatan.
//  • 19 huruf induk (kelabai surat): a ka ga nga ca ja nya ta da na pa ba ma ya ra la wa sa ha, bervokal bawaan a.
//  • Anak huruf (benah surat): ulan i dan é, bicek e (pepet) di atas; bitan u dan o di bawah;
//    tanda akhir datas n, tekelubang ng, rejenjung r (atas), tekelungau w (bawah), tekelingai ai/y dan keleniah h (sejajar).
//  • Nengen mematikan vokal huruf. Tidak ada pasangan.
//  • Pada suku tertutup (huruf + huruf bernengen), tanda vokal pindah ke antara kedua huruf: tip = ta ·i· pa nengen.
//  • Bila tanda vokal atas bertemu tanda konsonan atas, tanda konsonan lebih dekat ke huruf dan vokal dinaikkan.
// Aksara ini BELUM ada di Unicode (usulan blok U+1E700). Di sini dipakai Area Penggunaan Pribadi U+E200–U+E234
// dengan urutan yang sama, dan hanya tampil dengan font Pesagi. Angka dan tanda baca Latin tetap.
(function (root) {
  const HURUF = ['a', 'ka', 'ga', 'nga', 'ca', 'ja', 'nya', 'ta', 'da', 'na', 'pa', 'ba', 'ma', 'ya', 'ra', 'la', 'wa', 'sa', 'ha'];
  const U = n => String.fromCharCode(n);
  const INDUK = {};
  HURUF.forEach((h, i) => { INDUK[h] = U(0xE200 + i); });
  const TANDA = {
    i: U(0xE213), u: U(0xE214), e: U(0xE215), ng: U(0xE216), n: U(0xE217), y: U(0xE218), r: U(0xE219), w: U(0xE21A), h: U(0xE21B),
    nengen: U(0xE21C), matahari: U(0xE21D), bulan: U(0xE21E), é: U(0xE21F), o: U(0xE220),
    gra: U(0xE221), koma: U(0xE222), titik: U(0xE223), seru: U(0xE224), tanya: U(0xE225)
  };
  const TINGGI = { i: U(0xE228), e: U(0xE229), é: U(0xE22A) };
  const ANTARA = { i: U(0xE230), u: U(0xE231), e: U(0xE232), é: U(0xE233), o: U(0xE234) };
  const NAMA = {
    i: 'ulan (i)', u: 'bitan (u)', e: 'bicek (e pepet)', é: 'ulan é', o: 'bitan o',
    ng: 'tekelubang (ng)', n: 'datas (n)', r: 'rejenjung (r)', w: 'tekelungau (w)', y: 'tekelingai (ai)', h: 'keleniah (h)'
  };
  // Huruf Latin → huruf induk
  const K = { k: 'ka', g: 'ga', ng: 'nga', c: 'ca', j: 'ja', ny: 'nya', t: 'ta', d: 'da', n: 'na', p: 'pa', b: 'ba', m: 'ma', y: 'ya', r: 'ra', l: 'la', w: 'wa', s: 'sa', h: 'ha' };
  const SERAPAN = { f: 'p', v: 'b', z: 'j', q: 'k', x: 'ks' };
  const VOKAL = ['a', 'i', 'u', 'e', 'é', 'o'];
  const ATAS_V = ['i', 'e', 'é'];          // tanda vokal di atas
  const ATAS_K = ['n', 'ng', 'r'];         // tanda konsonan di atas
  const AKHIR = ['n', 'ng', 'r', 'h'];     // konsonan akhir yang punya anak huruf

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[èêë]/g, 'é').replace(/[ÈÊË]/g, 'É')
      .replace(/[əƏ]/g, 'e').replace(/[ŋŊ]/g, 'ng').replace(/[ɲƝ]/g, 'ny')
      .replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Satuan bunyi: gh/kh (r Lampung), sy, ng, ny dihitung satu
  function satuan(kata) {
    return kata.toLowerCase().match(/gh|kh|sy|ng|ny|[\s\S]/g) || [];
  }
  const vokal = u => VOKAL.includes(u);
  const konsonan = u => !!u && !vokal(u) && /^[a-z]+$/.test(u);
  const bakuK = u => (u === 'gh' || u === 'kh') ? 'r' : u === 'sy' ? 's' : u;

  // Tulis satu suku: huruf induk + tanda vokal + tanda konsonan (vokal atas dinaikkan bila ada konsonan atas)
  function tandaVokal(v, akhir) {
    if (v === 'a') return '';
    if (ATAS_V.includes(v) && ATAS_K.includes(akhir)) return TINGGI[v];
    return TANDA[v];
  }

  function uraiKata(asli) {
    const asal = satuan(asli);
    const u = asal.map(bakuK);
    const seg = [];
    let pos = 0;
    // Ambil n satuan dari teks asli (huruf besar-kecil seperti yang diketik)
    const potong = (dari, n) => { const len = asal.slice(dari, dari + n).join('').length; const r = asli.substr(pos, len); pos += len; return r; };
    let i = 0;
    while (i < u.length) {
      let x = u[i];
      if (x === "'" || x === '-') { potong(i, 1); i++; continue; }
      if (SERAPAN[x] && SERAPAN[x].length === 1) x = SERAPAN[x];
      let induk, namaInduk, n = 1, v = null, awalan = '', ketAwal = '';
      if (x === 'x') { awalan = INDUK.ka + TANDA.nengen; ketAwal = 'ka + nengen, '; x = 's'; }
      if (konsonan(x)) {
        namaInduk = K[x];
        if (!namaInduk) { seg.push({ a: potong(i, 1), l: u[i], k: '' }); i++; continue; }
        induk = INDUK[namaInduk];
        if (vokal(u[i + 1])) { v = u[i + 1]; n = 2; }
      } else if (vokal(x)) {
        induk = INDUK.a; namaInduk = 'a'; v = x;
      } else { const l = potong(i, 1); seg.push({ a: l, l, k: '' }); i++; continue; }

      if (v === null) {   // konsonan tanpa vokal (gugus atau akhir kata): huruf + nengen
        const l = potong(i, n);
        seg.push({ a: awalan + induk + TANDA.nengen, l, k: `${ketAwal}${namaInduk} + nengen (huruf mati)` });
        i += n; continue;
      }
      // Penutup suku: konsonan yang tidak diikuti vokal, atau i/u di akhir suku (diftong)
      const j = i + n, c1 = u[j], c2 = u[j + 1], c3 = u[j + 2];
      let akhir = null, huruf2 = null, lebar = 0;
      if (konsonan(c1) && !vokal(c2)) {
        if (AKHIR.includes(c1) || c1 === 'y' || c1 === 'w') { akhir = c1; lebar = 1; }
        else {
          const kk = SERAPAN[c1] && SERAPAN[c1].length === 1 ? SERAPAN[c1] : c1;
          if (K[kk]) { huruf2 = kk; lebar = 1; }
        }
      } else if ((c1 === 'i' || c1 === 'u') && v !== c1 && (c2 === undefined || !/[a-zé]/.test(c2) || (konsonan(c2) && vokal(c3)))) {
        akhir = c1 === 'i' ? 'y' : 'w'; lebar = 1;
      }
      const l = potong(i, n + lebar);
      const kv = v === 'a' ? '' : ' + ' + NAMA[v];
      const kInduk = namaInduk === 'a' ? (v === 'a' ? 'a' : 'a (pembawa vokal)') : namaInduk;
      if (huruf2) {
        // Suku tertutup: tanda vokal pindah ke antara huruf pertama dan huruf kedua
        const tv = v === 'a' ? '' : ANTARA[v];
        seg.push({ a: awalan + induk + tv + INDUK[K[huruf2]] + TANDA.nengen, l,
                   k: `${ketAwal}${kInduk}${v === 'a' ? '' : kv + ' (pindah ke antara huruf)'} + ${K[huruf2]} + nengen` });
      } else {
        let a = awalan + induk + tandaVokal(v, akhir), k = ketAwal + kInduk + kv;
        if (akhir) { a += TANDA[akhir]; k += ' + ' + NAMA[akhir]; }
        if (akhir && ATAS_V.includes(v) && ATAS_K.includes(akhir)) k += ' (tanda vokal dinaikkan)';
        seg.push({ a, l, k });
      }
      i += n + lebar;
    }
    return seg;
  }

  function analisis(teks) {
    const t = siapkan(teks).replace(/\^/g, '');
    const seg = [];
    for (const bagian of t.match(/[A-Za-zÉé']+|[^A-Za-zÉé']+/g) || []) {
      if (/[A-Za-zÉé]/.test(bagian)) seg.push(...uraiKata(bagian));
      else seg.push({ a: bagian, l: bagian, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin
  const BALIK_INDUK = {};
  HURUF.forEach(h => { BALIK_INDUK[INDUK[h]] = h === 'a' ? '' : h.slice(0, -1); });
  const BALIK_V = {};
  for (const v of ['i', 'u', 'e', 'é', 'o']) { BALIK_V[TANDA[v]] = v; if (TINGGI[v]) BALIK_V[TINGGI[v]] = v; BALIK_V[ANTARA[v]] = v; }
  const BALIK_K = { [TANDA.ng]: 'ng', [TANDA.n]: 'n', [TANDA.r]: 'r', [TANDA.w]: 'w', [TANDA.y]: 'y', [TANDA.h]: 'h' };
  function balik(teks) {
    const cs = [...String(teks).normalize('NFC')];
    let out = '', kons = null, vok = 'a', akhir = '';
    const tutup = () => {
      if (kons === null) return;
      let v = vok, a = akhir;
      if (a === 'y') a = 'i'; else if (a === 'w') a = 'u';   // tekelingai/tekelungau dibaca ai, au, ui, oi
      out += kons + v + a; kons = null; vok = 'a'; akhir = '';
    };
    for (const c of cs) {
      if (c in BALIK_INDUK) { tutup(); kons = BALIK_INDUK[c]; }
      else if (c in BALIK_V && kons !== null) vok = BALIK_V[c];
      else if (c in BALIK_K && kons !== null) akhir = BALIK_K[c];
      else if (c === TANDA.nengen && kons !== null) { out += kons + akhir; kons = null; vok = 'a'; akhir = ''; }
      else if (c === TANDA.koma) { tutup(); out += ','; }
      else if (c === TANDA.titik) { tutup(); out += '.'; }
      else if (c === TANDA.seru) { tutup(); out += '!'; }
      else if (c === TANDA.tanya) { tutup(); out += '?'; }
      else if (c === TANDA.matahari || c === TANDA.bulan) { tutup(); }
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Lampung',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/lampung',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraLampung = { alihAksara, analisis, balik, siapkan, latinRapi, INDUK, TANDA, TINGGI, ANTARA, HURUF, NAMA, SERAPAN, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraLampung;
})(typeof window !== 'undefined' ? window : globalThis);
