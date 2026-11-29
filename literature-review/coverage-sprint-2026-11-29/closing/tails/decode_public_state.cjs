// Decode the publicly embedded Nuxt metadata state without browser interaction.
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const root = 'C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/closing_tails';
for (const filename of fs.readdirSync(root).filter(x=>x.includes('vip') && x.endsWith('.html'))) {
  const source=fs.readFileSync(path.join(root,filename),'utf8');
  const match=source.match(/<script>\s*(window\.__NUXT__=[\s\S]*?)<\/script>/);
  if (!match) continue;
  const context={window:{}};
  vm.runInNewContext(match[1],context,{timeout:1000});
  const out=path.join(root,filename.replace('.html','.state.json'));
  fs.writeFileSync(out,JSON.stringify(context.window.__NUXT__));
  console.log(filename,JSON.stringify(Object.keys(context.window.__NUXT__)));
}
