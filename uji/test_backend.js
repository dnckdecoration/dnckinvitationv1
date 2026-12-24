const fs=require('fs'),vm=require('vm'),assert=require('assert');
let lulus=0,gagal=0;const ok=(n,c,x)=>{c?lulus++:gagal++;console.log((c?'OK   ':'GAGAL ')+n+(c?'':' '+(x||'')))};
// ===== Emulator Google Apps Script (secukupnya untuk Kode.gs) =====
function emu(){
  const props={},cache={},sheets={},files={};let sid=0,gid=0;
  const mkSheet=(nama)=>{const s={nama,rows:[[]],fmt:false,getName(){return nama},
    getLastRow(){return s.rows.length&&s.rows.some(r=>r.length)?s.rows.length:0},getMaxRows(){return 1000},setFrozenRows(){},
    getRange(r,c,nr=1,nc=1){const R={getValues(){const o=[];for(let i=0;i<nr;i++){const row=[];for(let j=0;j<nc;j++){const v=(s.rows[r-1+i]||[])[c-1+j];row.push(v===undefined?'':v)}o.push(row)}return o},
      setValues(v){for(let i=0;i<nr;i++){s.rows[r-1+i]=s.rows[r-1+i]||[];for(let j=0;j<nc;j++)s.rows[r-1+i][c-1+j]=v[i][j]}return R},setNumberFormat(){s.fmt=true;return R},setFontWeight(){return R},setBackground(){return R},setFontColor(){return R}};return R},
    appendRow(a){s.rows.push(a.map(x=>typeof x==='number'?String(x):x))},deleteRow(i){s.rows.splice(i-1,1)}};return s};
  const ss={getId:()=>'ss1',getUrl:()=>'https://sheets/ss1',getSheetByName:(n)=>sheets[n]||null,insertSheet:(n)=>sheets[n]=mkSheet(n),getSheets:()=>Object.values(sheets),deleteSheet(s){delete sheets[s.nama]}};
  const folder=(n)=>({getId:()=>'f'+(++gid),createFolder:(x)=>folder(x),createFile:(b)=>{const id='file'+(++gid);files[id]=b;return{getId:()=>id,setSharing(){}}}});
  const G={
    SpreadsheetApp:{create(){sheets.Sheet1=mkSheet('Sheet1');return ss},openById:()=>ss},
    DriveApp:{createFolder:folder,getFolderById:()=>folder('m'),Access:{ANYONE_WITH_LINK:1},Permission:{VIEW:1}},
    PropertiesService:{getScriptProperties:()=>({getProperty:k=>props[k]===undefined?null:props[k],setProperty:(k,v)=>props[k]=v})},
    CacheService:{getScriptCache:()=>({get:k=>{const c=cache[k];return c&&c.e>Date.now()?c.v:null},put:(k,v,d)=>cache[k]={v,e:Date.now()+(d||600)*1000},putAll:(o,d)=>Object.keys(o).forEach(k=>cache[k]={v:o[k],e:Date.now()+(d||600)*1000}),getAll:(ks)=>{const o={};ks.forEach(k=>{const c=cache[k];if(c&&c.e>Date.now())o[k]=c.v});return o},remove:k=>delete cache[k],removeAll:ks=>ks.forEach(k=>delete cache[k])})},
    LockService:{getScriptLock:()=>({waitLock(){},releaseLock(){}})},
    Utilities:{getUuid:()=>require('crypto').randomUUID(),base64Decode:b=>[...Buffer.from(b,'base64')],newBlob:(d,t,n)=>({d,t,n})},
    ContentService:{createTextOutput:t=>({t,setMimeType(){return this}}),MimeType:{JSON:'json'}},
    ScriptApp:{getProjectTriggers:()=>[],deleteTrigger(){},newTrigger:()=>({timeBased:()=>({everyDays:()=>({atHour:()=>({create(){}})}),everyMinutes:()=>({create(){}})})})},
    Logger:{log:(x)=>G._log.push(x)},_log:[],console,Date,JSON,Math,Number,String,Object,Array,Error,RegExp,isNaN,isFinite,parseInt,parseFloat,unescape,escape,encodeURIComponent,decodeURIComponent,setTimeout};
  G._cache=cache;G._files=files;G._sheets=sheets;return G;
}
// ===== Skenario bersama =====
async function skenario(nama,panggil,ekstra){
  const P=async(o)=>panggil(o);
  let r=await P({aksi:'publik'});ok(nama+': publik memuat paket',r.ok&&r.data.paket.length===2);
  r=await P({aksi:'pesan',nama:'Rina',wa:'123',tema:'melati'});ok(nama+': nomor WA salah ditolak',!r.ok&&/WhatsApp/.test(r.pesan));
  r=await P({aksi:'pesan',nama:'Rina Anggraini',wa:'0812-3456-7890',tema:'melati',nama_a:'Rina',nama_b:'Dimas',tanggal:'2027-06-12',paket:'premium',addon:['font','rsvp','tidakada']});
  ok(nama+': pesan berhasil',r.ok&&/^DNCK-[A-Z0-9]{5}$/.test(r.data.pesanan.kode)&&/^\d{6}$/.test(r.data.pin),JSON.stringify(r));
  const kode=r.data.pesanan.kode,pin=r.data.pin,slug=r.data.pesanan.slug;
  ok(nama+': harga = paket + 2 add-on',r.data.pesanan.harga===99000+50000+50000&&!('pin_hash' in r.data.pesanan));
  ok(nama+': slug dari nama pengantin',slug==='rina-dimas',slug);
  r=await P({aksi:'masukKlien',kode,pin:'000000'});ok(nama+': PIN salah ditolak',!r.ok&&r.kode==='masuk');
  r=await P({aksi:'masukKlien',kode:kode.toLowerCase(),pin});ok(nama+': masuk dengan PIN benar',r.ok&&!!r.data.token);const tk=r.data.token;
  r=await P({aksi:'klienDok',token:tk});ok(nama+': dokumen awal kosong',r.ok&&r.data.doc===null&&r.data.rev===0);
  const doc={v:2,tema:'melati',warna:0,huruf:{},inti:{a:{panggil:'Rina'},b:{panggil:'Dimas Pratama'},tanggal:'2027-07-01'},bagian:[{id:'b1',jenis:'sampul',isi:{atas:'Halo "<b>"'}}]};
  r=await P({aksi:'klienSimpan',token:tk,doc});ok(nama+': simpan dokumen rev 1',r.ok&&r.data.rev===1,JSON.stringify(r));
  doc.bagian[0].isi.atas='Ubah';r=await P({aksi:'klienSimpan',token:tk,doc});ok(nama+': simpan lagi rev 2',r.ok&&r.data.rev===2);
  r=await P({aksi:'klienDok',token:tk});ok(nama+': dokumen kembali utuh',r.ok&&r.data.doc.bagian[0].isi.atas==='Ubah'&&r.data.pesanan.nama_b==='Dimas Pratama'&&r.data.pesanan.tanggal==='2027-07-01',JSON.stringify(r.data&&r.data.pesanan));
  const besar={v:2,tema:'x',bagian:[{isi:'x'.repeat(280000)}]};r=await P({aksi:'klienSimpan',token:tk,doc:besar});ok(nama+': dokumen terlalu besar ditolak',!r.ok&&/besar/.test(r.pesan));
  r=await P({aksi:'klienSimpan',token:tk,doc:{v:1}});ok(nama+': dokumen tidak valid ditolak',!r.ok);
  r=await P({aksi:'klienTamu',token:tk,op:'tambah',daftar:['Budi Santoso','Siti',{nama:'Agus',wa:'081200000001'}]});ok(nama+': tambah 3 tamu',r.ok&&r.data.length===3,JSON.stringify(r));const tamuId=r.data[0].id;
  r=await P({aksi:'klienTamu',token:tk,op:'hapus',id:r.data[1].id});ok(nama+': hapus tamu',r.ok&&r.data.length===2);
  r=await P({aksi:'klienUnggah',token:tk,nama:'x.exe',tipe:'application/x-msdownload',data:'AAAA'});ok(nama+': jenis berkas berbahaya ditolak',!r.ok);
  r=await P({aksi:'klienUnggah',token:tk,nama:'foto saya!.jpg',tipe:'image/jpeg',data:Buffer.from('halo').toString('base64')});ok(nama+': unggah foto',r.ok&&r.data.jenis==='foto'&&!!r.data.url,JSON.stringify(r));
  r=await P({aksi:'klienUnggah',token:tk,nama:'v.mp4',tipe:'video/mp4',data:'A'.repeat(50*1024*1024)});ok(nama+': video terlalu besar ditolak',!r.ok);
  r=await P({aksi:'tamuAmbil',slug});ok(nama+': belum terbit sebelum disetujui',r.ok&&r.data.terbit===false);
  r=await P({aksi:'tamuRsvp',slug,nama:'Budi',hadir:'ya',jumlah:2,vid:'v1'});ok(nama+': RSVP ditolak sebelum terbit',!r.ok);
  r=await P({aksi:'klienPesanan',token:tk});ok(nama+': klien melihat pesanannya',r.ok&&r.data.pesanan.status==='menunggu'&&r.data.rekening.length>=1);
  r=await P({aksi:'adminPesanan',token:tk});ok(nama+': token klien tidak boleh pakai aksi admin',!r.ok&&r.kode==='izin');
  r=await P({aksi:'adminPesanan'});ok(nama+': tanpa token ditolak',!r.ok&&r.kode==='sesi');
  r=await P({aksi:'klienDok',token:tk.slice(0,-3)+'abc'});ok(nama+': token dipalsukan ditolak',!r.ok&&r.kode==='sesi');
  r=await P({aksi:'masukAdmin',user:'admin',sandi:'salah'});ok(nama+': sandi admin salah ditolak',!r.ok);
  r=await P({aksi:'masukAdmin',user:'admin',sandi:ekstra.sandi});ok(nama+': masuk admin',r.ok,JSON.stringify(r));const at=r.data.token;
  r=await P({aksi:'adminUbah',token:at,kode,status:'aktif'});ok(nama+': admin menyetujui pembayaran',r.ok&&r.data.status==='aktif'&&r.data.kedaluwarsa>Date.now(),JSON.stringify(r));
  r=await P({aksi:'tamuAmbil',slug,to:tamuId,vid:'v1'});ok(nama+': undangan terbit dan memuat dokumen',r.ok&&r.data.terbit&&r.data.doc.bagian[0].isi.atas==='Ubah'&&r.data.tamu==='Budi Santoso',JSON.stringify(r).slice(0,200));
  await P({aksi:'tamuAmbil',slug,to:tamuId,vid:'v1'});await P({aksi:'tamuAmbil',slug,vid:'v2'});
  r=await P({aksi:'adminPesanan',token:at});const row=r.data.find(x=>x.kode===kode);ok(nama+': hitung dibuka (kunjungan sama dihitung sekali)',row.dibuka===2,'dibuka='+row.dibuka);
  r=await P({aksi:'tamuRsvp',slug,nama:'Budi <script>',hadir:'ya',jumlah:2,ucapan:'Selamat ya',vid:'v1'});ok(nama+': RSVP diterima',r.ok,JSON.stringify(r));
  r=await P({aksi:'tamuRsvp',slug,nama:'Siti',hadir:'ragu',jumlah:1,ucapan:'',vid:'v3'});await P({aksi:'tamuRsvp',slug,nama:'Agus',hadir:'tidak',vid:'v4'});
  r=await P({aksi:'tamuRsvp',slug,nama:'Zed',hadir:'mungkin',vid:'v5'});ok(nama+': pilihan hadir salah ditolak',!r.ok);
  r=await P({aksi:'tamuUcapan',slug});ok(nama+': ucapan tampil',r.ok&&r.data.length===1&&r.data[0].ucapan==='Selamat ya');
  r=await P({aksi:'klienRsvp',token:tk});ok(nama+': rekap RSVP klien',r.ok&&r.data.ringkas.ya===1&&r.data.ringkas.ragu===1&&r.data.ringkas.tidak===1&&r.data.ringkas.orang===2,JSON.stringify(r.data&&r.data.ringkas));
  for(let i=0;i<5;i++)await P({aksi:'tamuRsvp',slug,nama:'Spam',hadir:'ya',vid:'spam'});r=await P({aksi:'tamuRsvp',slug,nama:'Spam',hadir:'ya',vid:'spam'});ok(nama+': spam RSVP dibatasi',!r.ok&&r.kode==='batas');
  r=await P({aksi:'adminBuat',token:at,nama:'Pak Joko',wa:'081300000000',tema:'klasik',nama_a:'Joko',nama_b:'Wati',paket:'custom',langsung:true});ok(nama+': admin membuatkan undangan (langsung aktif)',r.ok&&r.data.pesanan.status==='aktif'&&r.data.pesanan.sumber==='admin'&&!!r.data.pin);const kode2=r.data.pesanan.kode;
  r=await P({aksi:'adminRingkas',token:at});ok(nama+': ringkasan dasbor',r.ok&&r.data.kpi.pesanan===2&&r.data.kpi.aktif===2&&r.data.kpi.pendapatan===(99000+100000)+350000,JSON.stringify(r.data&&r.data.kpi));
  r=await P({aksi:'adminResetPin',token:at,kode});const pin2=r.data.pin;r=await P({aksi:'masukKlien',kode,pin});ok(nama+': PIN lama tidak berlaku setelah direset',!r.ok);r=await P({aksi:'masukKlien',kode,pin:pin2});ok(nama+': PIN baru berlaku',r.ok);
  r=await P({aksi:'adminPengaturan',token:at,nilai:{promo:'Promo baru',diskon:10000,paket:[{id:'premium',nama:'Premium',harga:120000,bulan:6}],tema_nonaktif:['setaman']}});ok(nama+': simpan pengaturan',r.ok&&r.data.promo==='Promo baru'&&r.data.paket[0].harga===120000);
  r=await P({aksi:'pesan',nama:'Tes',wa:'081311111111',tema:'setaman',paket:'premium'});ok(nama+': tema nonaktif ditolak',!r.ok&&/tidak tersedia/.test(r.pesan));
  r=await P({aksi:'pesan',nama:'Tes',wa:'081311111111',tema:'lembut',paket:'premium'});ok(nama+': diskon dan harga baru terpakai',r.ok&&r.data.pesanan.harga===110000,JSON.stringify(r.data&&r.data.pesanan.harga));
  r=await P({aksi:'adminHapus',token:at,kode});r=await P({aksi:'adminPesanan',token:at});ok(nama+': hapus pesanan',!r.data.some(x=>x.kode===kode));
  r=await P({aksi:'tamuAmbil',slug});ok(nama+': undangan terhapus tidak ada',!r.ok&&r.kode==='tidakada');
  r=await P({aksi:'adminGantiSandi',token:at,baru:'pendek'});ok(nama+': sandi baru terlalu pendek ditolak',!r.ok);
  r=await P({aksi:'adminGantiSandi',token:at,baru:'sandiBaru123'});r=await P({aksi:'masukAdmin',user:'admin',sandi:'sandiBaru123'});ok(nama+': sandi admin bisa diganti',r.ok);
  let b;for(let i=0;i<7;i++)b=await P({aksi:'masukKlien',kode:'DNCK-XXXXX',pin:'111111'});ok(nama+': percobaan masuk dibatasi',!b.ok&&b.kode==='batas');
  r=await P({aksi:'hapusSemua',token:at});ok(nama+': aksi tak dikenal ditolak',!r.ok&&r.kode==='aksi');
}
(async()=>{
  const dir='/home/claude/kerja/';
  // 1) Inti + memori
  const M=require(dir+'test_inti.js'),P=M.buatPlatMem(null),I=M.buatInti(P);I.sediakanAdmin('admin','adm1n-uji');
  await skenario('memori',async(r)=>I.tangani(JSON.parse(JSON.stringify(r))),{sandi:'adm1n-uji'});
  // 2) Kode.gs asli di emulator
  const G=emu();const ctx=vm.createContext(G);vm.runInContext(fs.readFileSync(dir+'app/backend/Kode.gs','utf8'),ctx);
  vm.runInContext('setupAppEnvironment()',ctx);const log=G._log.join('\n');const sandi=(log.match(/kata sandi: (\S+)/)||[])[1];
  ok('GAS: setup membuat 5 sheet + admin',['Pesanan','Dokumen','Tamu','Rsvp','Pengaturan'].every(n=>G._sheets[n])&&!!sandi&&!G._sheets.Sheet1,log.slice(0,300));
  vm.runInContext('setupAppEnvironment()',ctx);ok('GAS: setup aman diulang (admin tidak diganti)',/tidak diubah/.test(G._log.join('\n')));
  ok('GAS: doGet ping',JSON.parse(vm.runInContext('doGet({parameter:{}}).t',ctx)).data.pesan==='API aktif');
  ok('GAS: format teks diaktifkan',G._sheets.Pesanan.fmt);
  await skenario('GAS',async(r)=>{G.__r=JSON.stringify(r);return JSON.parse(vm.runInContext('doPost({postData:{contents:__r}}).t',ctx.__proto__?Object.assign(ctx,{__r:G.__r}):ctx))},{sandi});
  ok('GAS: doPost rusak ditolak',JSON.parse(vm.runInContext('doPost({postData:{contents:"{bukan json"}}).t',ctx)).ok===false);
  console.log(`\nLULUS ${lulus} GAGAL ${gagal}`);process.exit(gagal?1:0);
})();
