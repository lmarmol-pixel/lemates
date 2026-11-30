const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const k=+process.argv[2];const out=`ins${k}`;fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch({args:['--allow-file-access-from-files']});
  const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+__dirname+'/inserts.html');await p.waitForFunction('window.READY===true');
  const n=await p.evaluate(k=>NFR[k],k);
  for(let f=0;f<n;f++){await p.evaluate(([k,u])=>window.frameIns(k,u),[k,f/30]);await p.screenshot({path:`${out}/f_${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
  console.log('done',k,n);await b.close();})();
