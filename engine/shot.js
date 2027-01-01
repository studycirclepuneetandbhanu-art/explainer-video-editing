const {chromium}=require('playwright'),fs=require('fs');(async()=>{const path=require('path');const [,,dir,...a]=process.argv;const D=JSON.parse(fs.readFileSync('gfx.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:D.FH}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/ov.html');await p.evaluate(d=>init(d),D);await p.evaluate(async()=>{for(const w of [600,700,800,900])await document.fonts.load(w+' 40px P','aक');await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});
let fr=a[0]=='list'?a.slice(1).map(Number):[];if(a[0]=='part'){const k=+a[1],n=+a[2];for(let i=Math.floor(D.N*k/n);i<Math.floor(D.N*(k+1)/n);i++)fr.push(i)}
fs.mkdirSync(dir,{recursive:true});for(const i of fr){await p.evaluate(i=>draw(i),i);await p.screenshot({path:`${dir}/${String(i).padStart(5,'0')}.png`,omitBackground:true})}
await b.close();console.log('DONE')})()
