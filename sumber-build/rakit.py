import re
inti=open('/home/claude/kerja/buat/inti.js').read(); gas=open('/home/claude/kerja/buat/gas.js').read(); mem=open('/home/claude/kerja/buat/mem.js').read()
kepala='''/**
 * DNCK INVITATION — Backend REST API (Google Apps Script)
 * Satu berkas: tempel seluruh isinya ke Kode.gs. Dibuat otomatis dari buat/inti.js + buat/gas.js.
 *  - Tampilan (GitHub Pages) mengirim POST teks biasa ke URL /exec berisi JSON {aksi, token, ...}.
 *  - Data: Google Sheets (Pesanan, Dokumen, Tamu, Rsvp, Pengaturan). Berkas: Google Drive.
 *  - Kecepatan: CacheService berlapis, baca/tulis massal, LockService, pemanasan tiap 5 menit.
 *  - Keamanan: PIN di-hash + garam, token HMAC, pembatasan percobaan, tidak ada rahasia di kode.
 */
'''
open('/home/claude/kerja/app/backend/Kode.gs','w').write(kepala+inti+gas)
js='/* Mode demo: backend tiruan di peramban. Dibuat otomatis dari buat/inti.js. Data disimpan di localStorage. */\n(function(G){\n'+inti+mem+'''
var LS={muat:function(){try{return JSON.parse(localStorage.getItem('dnck.demo.v2'))}catch(e){return null}},tulis:function(s){try{localStorage.setItem('dnck.demo.v2',JSON.stringify(s))}catch(e){}}};
var P=buatPlatMem(LS),I=buatInti(P);
if(!P.prop('ADMIN_USER')){I.sediakanAdmin('admin','admin1234')}
G.DNCK_DEMO={tangani:function(r){return new Promise(function(ok){setTimeout(function(){ok(I.tangani(JSON.parse(JSON.stringify(r))))},60)})},reset:function(){localStorage.removeItem('dnck.demo.v2');location.reload()}};
})(window);
'''
open('/home/claude/kerja/app/js/mock.js','w').write(js)
# modul uji node
open('/home/claude/kerja/test_inti.js','w').write(inti+mem+'\nmodule.exports={buatInti,buatPlatMem};\n')
print(len(inti),len(gas))
