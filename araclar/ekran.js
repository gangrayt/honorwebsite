// Görünüm denetimi: masaüstü (1380 px) ve telefon (390 px) ekran görüntüleri, sayfa hatası ve yatay taşma.
// Kullanım: önce kökte `python3 -m http.server 8765`, sonra `node araclar/ekran.js [çıktı_klasörü]`.
// Sorun bulursa 1 koduyla çıkar; bu durumda push edilmez.
const fs=require('fs'),path=require('path'),os=require('os');
const {chromium}=require(path.join(__dirname,'node_modules','playwright-core'));
function tarayici(){
 const kok=path.join(os.homedir(),'.cache','ms-playwright');
 for(const d of (fs.existsSync(kok)?fs.readdirSync(kok):[]).sort().reverse()){
  for(const alt of ['chrome-headless-shell-linux64/chrome-headless-shell','chrome-linux/chrome','chrome-linux64/chrome']){
   const y=path.join(kok,d,alt);if(/^chromium/.test(d)&&fs.existsSync(y))return y}}
 for(const y of ['/opt/pw-browsers/chromium','/usr/bin/chromium','/usr/bin/chromium-browser','/usr/bin/google-chrome'])if(fs.existsSync(y))return y;
 throw new Error('Chromium bulunamadı (~/.cache/ms-playwright).');
}
const U='http://127.0.0.1:8765/',CIKTI=process.argv[2]||'.';
const GORUNUM=['kahramanlar','esyalar','strateji','strateji/arli','sayac/kui','gelismeler','hakkinda'];
(async()=>{
 const b=await chromium.launch({executablePath:tarayici()});const sorun=[];
 for(const [w,h,n] of [[1380,900,'D'],[390,844,'M']]){
  const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>sorun.push(`${n} sayfa hatası: ${e.message}`));
  for(const v of GORUNUM){
   await p.goto(U+'?'+n+v.replace('/','-')+'#'+v);await p.waitForTimeout(900);
   await p.screenshot({path:path.join(CIKTI,`ekran-${n}-${v.replace('/','-')}.png`)});
   const r=await p.evaluate(()=>{const s=document.querySelector('.sekme');return{sw:document.documentElement.scrollWidth,iw:innerWidth,sek:s.scrollWidth-s.clientWidth}});
   if(r.sw>r.iw)sorun.push(`${n} ${v}: yatay taşma (${r.sw} > ${r.iw})`);
   if(r.sek>1)sorun.push(`${n} ${v}: sekmeler sığmıyor (${r.sek} px)`);
  }
  await p.goto(U+'?'+n+'dty#kahramanlar');await p.waitForTimeout(700);await p.click('.kart');await p.waitForTimeout(400);
  await p.screenshot({path:path.join(CIKTI,`ekran-${n}-dty.png`)});
  await p.close();
 }
 await b.close();
 console.log(sorun.length?'SORUN:\n'+sorun.join('\n'):'Denetim temiz: sayfa hatası ve taşma yok.');
 process.exit(sorun.length?1:0);
})().catch(e=>{console.error('Denetim çalışmadı:',e.message);process.exit(2)});
