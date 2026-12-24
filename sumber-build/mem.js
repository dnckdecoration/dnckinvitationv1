
/* ===================================================================
 *  LAPISAN MEMORI: dipakai mode demo di peramban dan uji otomatis. Data disimpan di localStorage bila ada.
 * =================================================================== */
function buatPlatMem(simpan) {
  var S = (simpan && simpan.muat()) || { t: { Pesanan: [], Tamu: [], Rsvp: [], Pengaturan: [] }, d: {}, p: {} }, cache = {}, kunci = 0;
  var ulang = function () { if (simpan) simpan.tulis(S); };
  return {
    versi: '2.0.0-demo', waktu: function () { return Date.now(); }, acak: function () { return Math.random(); },
    prop: function (k, v) { if (v === undefined) return S.p[k]; S.p[k] = String(v); ulang(); },
    kunci: function (f) { return f(); },
    cache: { ambil: function (k) { var c = cache[k]; return c && c.e > Date.now() ? c.v : null; }, simpan: function (k, v, d) { cache[k] = { v: v, e: Date.now() + (d || 600) * 1000 }; }, hapus: function (k) { delete cache[k]; } },
    tabel: function (nama) { var t = S.t[nama] = S.t[nama] || []; return {
      baris: function () { return t.map(function (x) { return Object.assign({}, x); }); },
      tambah: function (o) { t.push(Object.assign({}, o)); ulang(); },
      ubah: function (kol, val, patch) { for (var i = 0; i < t.length; i++) if (String(t[i][kol]) === String(val)) { Object.assign(t[i], patch); ulang(); return true; } return false; },
      hapus: function (kol, val) { var n = t.length; S.t[nama] = t = t.filter(function (x) { return String(x[kol]) !== String(val); }); ulang(); return n - t.length; } }; },
    dok: { ambil: function (k) { return S.d[k] ? Object.assign({}, S.d[k]) : null; }, simpan: function (k, rev, diubah, json) { S.d[k] = { rev: rev, diubah: diubah, json: json }; ulang(); }, hapus: function (k) { delete S.d[k]; ulang(); } },
    simpanMedia: function (nama, tipe, b64) { return { id: nama, url: 'data:' + tipe + ';base64,' + b64 }; },
    _S: S
  };
}
