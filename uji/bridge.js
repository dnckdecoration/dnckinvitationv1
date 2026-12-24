const fs=require('fs'),vm=require('vm'),http=require('http');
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
const G=emu();const ctx=vm.createContext(G);vm.runInContext(fs.readFileSync('/home/claude/kerja/app/backend/Kode.gs','utf8'),ctx);
vm.runInContext('setupAppEnvironment()',ctx);const sandi=(G._log.join('\n').match(/kata sandi: (\S+)/)||[])[1];fs.writeFileSync('/tmp/sandi.txt',sandi);
http.createServer((q,s)=>{const h={'Access-Control-Allow-Origin':'*','Content-Type':'application/json'};
 if(q.method==='OPTIONS'){s.writeHead(204,{...h,'Access-Control-Allow-Headers':'*'});return s.end()}
 let b='';q.on('data',d=>b+=d);q.on('end',()=>{try{ctx.__b=b;const o=q.method==='POST'?vm.runInContext('doPost({postData:{contents:__b}}).t',ctx):vm.runInContext('doGet({parameter:{}}).t',ctx);s.writeHead(200,h);s.end(o)}catch(e){s.writeHead(500,h);s.end(JSON.stringify({ok:false,pesan:String(e)}))}})}).listen(8131,()=>console.log('bridge siap'));
