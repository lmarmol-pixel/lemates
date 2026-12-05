const { chromium } = require('playwright');
(async()=>{
  const times=process.argv.slice(2).map(Number);
  const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  p.on('console',m=>console.log('console:',m.text())); p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+__dirname+'/scene.html');
  await p.waitForFunction('window.READY===true',null,{timeout:60000});
  for(const t of times){const t0=Date.now();await p.evaluate(t=>window.frame(t),t);
    await p.screenshot({path:`${process.env.OUT||"stills"}/s_${t.toFixed(2)}.jpg`,type:'jpeg',quality:80});console.log(t,Date.now()-t0,'ms');}
  await b.close();
})();
