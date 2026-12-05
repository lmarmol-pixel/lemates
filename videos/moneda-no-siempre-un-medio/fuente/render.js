const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
  const [from,to,out]=[+process.argv[2],+process.argv[3],process.argv[4]];
  fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+__dirname+'/scene.html');
  await p.waitForFunction('window.READY===true',null,{timeout:60000});
  for(let f=from;f<to;f++){await p.evaluate(t=>window.frame(t),f/30);
    await p.screenshot({path:`${out}/f_${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});
    if(f%100===0)console.log(out,f);}
  await b.close();
})();
