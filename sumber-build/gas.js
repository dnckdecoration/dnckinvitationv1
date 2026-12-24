
/* ===================================================================
 *  LAPISAN GOOGLE: Sheets sebagai basis data, Drive untuk berkas, CacheService, LockService.
 * =================================================================== */
var VERSI = '2.0.0';
var NAMA_APP = 'DNCK INVITATION';
var SEMUA_TABEL = ['Pesanan', 'Dokumen', 'Tamu', 'Rsvp', 'Pengaturan'];
var KOLOM_DOK = ['kode', 'rev', 'diubah', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6'];

function _prop(k, v) { var p = PropertiesService.getScriptProperties(); if (v === undefined) return p.getProperty(k); p.setProperty(k, String(v)); }
function _ss() { var id = _prop('SS_ID'); if (!id) throw new Error('Belum disiapkan. Jalankan setupAppEnvironment dulu.'); return SpreadsheetApp.openById(id); }
var _kunciDalam = 0;
function _kunci(fn) {
  if (_kunciDalam) return fn();
  var l = LockService.getScriptLock(); l.waitLock(25000); _kunciDalam++;
  try { return fn(); } finally { _kunciDalam--; l.releaseLock(); }
}
/** Cache besar: dipecah 90.000 huruf per kunci (batas CacheService 100 KB). */
var CX = {
  ambil: function (k) { var c = CacheService.getScriptCache(), n = c.get(k + '#n'); if (!n) return null; var ks = [], i; for (i = 0; i < +n; i++) ks.push(k + '#' + i); var m = c.getAll(ks), s = ''; for (i = 0; i < +n; i++) { if (m[k + '#' + i] == null) return null; s += m[k + '#' + i]; } return s; },
  simpan: function (k, s, ttl) { var c = CacheService.getScriptCache(), n = Math.max(1, Math.ceil(s.length / 90000)), o = {}, i; for (i = 0; i < n; i++) o[k + '#' + i] = s.substr(i * 90000, 90000); o[k + '#n'] = String(n); try { c.putAll(o, ttl || 600); } catch (e) { /* cache penuh: abaikan */ } },
  hapus: function (k) { var c = CacheService.getScriptCache(), n = c.get(k + '#n'), ks = [k + '#n'], i; for (i = 0; i < +(n || 0); i++) ks.push(k + '#' + i); c.removeAll(ks); }
};
function _tabelGas(nama, kolom) {
  var ck = 't:' + nama, sh = function () { return _ss().getSheetByName(nama); };
  function baca() {
    var c = CX.ambil(ck); if (c) return JSON.parse(c);
    var s = sh(), n = s.getLastRow(), rows = [];
    if (n > 1) rows = s.getRange(2, 1, n - 1, kolom.length).getValues().map(function (r) { var o = {}; kolom.forEach(function (k, i) { o[k] = r[i]; }); return o; });
    CX.simpan(ck, JSON.stringify(rows), 600); return rows;
  }
  function cari(s, kol, val) { var n = s.getLastRow(); if (n < 2) return []; var col = s.getRange(2, kolom.indexOf(kol) + 1, n - 1, 1).getValues(), h = []; for (var i = 0; i < col.length; i++) if (String(col[i][0]) === String(val)) h.push(i + 2); return h; }
  return {
    baris: baca,
    tambah: function (o) { _kunci(function () { sh().appendRow(kolom.map(function (k) { return o[k] == null ? '' : o[k]; })); CX.hapus(ck); }); },
    ubah: function (kol, val, patch) { return _kunci(function () { var s = sh(), h = cari(s, kol, val); if (!h.length) return false; var r = s.getRange(h[0], 1, 1, kolom.length), v = r.getValues()[0]; Object.keys(patch).forEach(function (k) { var i = kolom.indexOf(k); if (i >= 0) v[i] = patch[k]; }); r.setValues([v]); CX.hapus(ck); return true; }); },
    hapus: function (kol, val) { return _kunci(function () { var s = sh(), h = cari(s, kol, val); for (var i = h.length - 1; i >= 0; i--) s.deleteRow(h[i]); if (h.length) CX.hapus(ck); return h.length; }); }
  };
}
var _dokGas = {
  ambil: function (kode) {
    var c = CX.ambil('d:' + kode); if (c) return JSON.parse(c);
    var s = _ss().getSheetByName('Dokumen'), n = s.getLastRow(); if (n < 2) return null;
    var ks = s.getRange(2, 1, n - 1, 1).getValues(), i; for (i = 0; i < ks.length; i++) if (String(ks[i][0]) === kode) break; if (i === ks.length) return null;
    var v = s.getRange(i + 2, 1, 1, 9).getValues()[0], o = { rev: Number(v[1]), diubah: Number(v[2]), json: v.slice(3).join('') };
    CX.simpan('d:' + kode, JSON.stringify(o), 21600); return o;
  },
  simpan: function (kode, rev, diubah, json) {
    _kunci(function () {
      var s = _ss().getSheetByName('Dokumen'), n = s.getLastRow(), row = [kode, rev, diubah], i;
      for (i = 0; i < 6; i++) row.push(json.substr(i * 45000, 45000));
      var ks = n > 1 ? s.getRange(2, 1, n - 1, 1).getValues() : [], at = -1; for (i = 0; i < ks.length; i++) if (String(ks[i][0]) === kode) { at = i + 2; break; }
      if (at < 0) s.appendRow(row); else s.getRange(at, 1, 1, 9).setValues([row]);
      CX.hapus('d:' + kode);
    });
  },
  hapus: function (kode) { _kunci(function () { var s = _ss().getSheetByName('Dokumen'), n = s.getLastRow(); if (n < 2) return; var ks = s.getRange(2, 1, n - 1, 1).getValues(); for (var i = ks.length - 1; i >= 0; i--) if (String(ks[i][0]) === kode) s.deleteRow(i + 2); CX.hapus('d:' + kode); }); }
};
function _folderMedia() { var id = _prop('FOLDER_MEDIA'); if (!id) throw new Error('Folder media belum disiapkan.'); return DriveApp.getFolderById(id); }
var PLAT_GAS = {
  versi: VERSI,
  waktu: function () { return Date.now(); },
  acak: function () { return parseInt(Utilities.getUuid().replace(/-/g, '').substr(0, 8), 16) / 4294967296; },
  prop: _prop,
  kunci: _kunci,
  cache: { ambil: function (k) { return CacheService.getScriptCache().get(k); }, simpan: function (k, v, d) { CacheService.getScriptCache().put(k, v, d || 600); }, hapus: function (k) { CacheService.getScriptCache().remove(k); } },
  tabel: function (nama, kolom) { return _tabelGas(nama, kolom); },
  dok: _dokGas,
  simpanMedia: function (nama, tipe, b64) {
    var f = _folderMedia().createFile(Utilities.newBlob(Utilities.base64Decode(b64), tipe, nama)); f.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
    var id = f.getId(); return { id: id, url: tipe.indexOf('image/') === 0 ? 'https://lh3.googleusercontent.com/d/' + id : 'https://drive.google.com/uc?export=download&id=' + id };
  }
};
var _inti = null;
function inti() { return _inti || (_inti = buatInti(PLAT_GAS)); }
function _json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

/** Titik masuk. Semua permintaan dari tampilan berupa POST teks biasa (tanpa preflight CORS). */
function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.aksi && { publik: 1, tamuAmbil: 1, tamuUcapan: 1 }[p.aksi]) return _json(inti().tangani(p));
  return _json({ ok: true, data: { nama: NAMA_APP, versi: VERSI, pesan: 'API aktif' } });
}
function doPost(e) {
  var r; try { if (!e || !e.postData || e.postData.contents.length > 48000000) throw new Error('besar'); r = JSON.parse(e.postData.contents); } catch (x) { return _json({ ok: false, pesan: 'Permintaan tidak valid.', kode: 'format' }); }
  return _json(inti().tangani(r));
}

/** ===== PENYIAPAN OTOMATIS: jalankan sekali dari editor Apps Script. Aman diulang. ===== */
function setupAppEnvironment() {
  var ss, id = _prop('SS_ID');
  if (id) { try { ss = SpreadsheetApp.openById(id); } catch (e) { ss = null; } }
  if (!ss) { ss = SpreadsheetApp.create(NAMA_APP + ' DB'); _prop('SS_ID', ss.getId()); }
  var skema = buatInti({ waktu: Date.now, acak: Math.random, prop: function () {}, kunci: function (f) { return f(); }, cache: {}, tabel: function () {}, dok: {} }).SKEMA;
  var awal = ss.getSheets()[0]; // lembar bawaan (namanya bergantung bahasa akun: Sheet1 / Lembar1)
  SEMUA_TABEL.forEach(function (n) {
    var kol = n === 'Dokumen' ? KOLOM_DOK : skema[n], s = ss.getSheetByName(n) || ss.insertSheet(n);
    s.getRange(1, 1, 1, kol.length).setValues([kol]).setFontWeight('bold').setBackground('#111111').setFontColor('#FFFFFF');
    s.getRange(2, 1, Math.max(1, s.getMaxRows() - 1), kol.length).setNumberFormat('@');
    s.setFrozenRows(1);
  });
  if (awal && SEMUA_TABEL.indexOf(awal.getName()) < 0 && ss.getSheets().length > 1) { try { ss.deleteSheet(awal); } catch (e) { /* abaikan */ } }
  if (!_prop('FOLDER_MEDIA')) { var root = DriveApp.createFolder(NAMA_APP), media = root.createFolder('Media'); _prop('FOLDER_ROOT', root.getId()); _prop('FOLDER_MEDIA', media.getId()); }
  var baru = '';
  if (!_prop('ADMIN_USER')) { baru = inti().acak(10, 'abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789'); inti().sediakanAdmin('admin', baru); }
  inti().atur(); // memastikan RAHASIA ada
  ScriptApp.getProjectTriggers().forEach(function (t) { if (['perawatanHarian', 'hangatkan'].indexOf(t.getHandlerFunction()) >= 0) ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('perawatanHarian').timeBased().everyDays(1).atHour(2).create();
  ScriptApp.newTrigger('hangatkan').timeBased().everyMinutes(5).create();
  Logger.log('=== SIAP ===');
  Logger.log('Spreadsheet : ' + ss.getUrl());
  Logger.log('Folder Drive : https://drive.google.com/drive/folders/' + _prop('FOLDER_ROOT'));
  Logger.log(baru ? 'Admin  -> nama pengguna: admin | kata sandi: ' + baru + '   (catat sekarang, hanya muncul sekali)' : 'Akun admin sudah ada, tidak diubah.');
  Logger.log('Lanjut: Deploy > New deployment > Web app > Execute as Me, Who has access Anyone.');
}
/** Menjaga skrip tetap hangat supaya respons pertama tidak lambat. */
function hangatkan() { inti().tangani({ aksi: 'publik' }); }
/** Menandai pesanan yang masa aktifnya lewat menjadi selesai. */
function perawatanHarian() {
  var t = PLAT_GAS.tabel('Pesanan', buatInti(PLAT_GAS).SKEMA.Pesanan), now = Date.now();
  t.baris().forEach(function (p) { if (p.status === 'aktif' && Number(p.kedaluwarsa) && Number(p.kedaluwarsa) < now) t.ubah('kode', p.kode, { status: 'selesai' }); });
}
/** Mengatur ulang kata sandi admin lewat editor Apps Script: ubah baris di bawah lalu jalankan. Lihat Execution log. */
function resetSandiAdmin() { var baru = inti().acak(10, 'abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789'); inti().sediakanAdmin(_prop('ADMIN_USER') || 'admin', baru); Logger.log('Kata sandi admin baru: ' + baru); }
