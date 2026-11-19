const fs = require('fs');
const path = require('path');
const {chromium} = require('/Users/davisousa/homebrew/lib/node_modules/rea-agents/node_modules/playwright-core');
const dir = __dirname;
const media = path.join(process.env.HOME, 'Library/Application Support/Anki2/User 1/collection.media');

(async () => {
 const nomeLote = process.argv[2] || 'io';
 const snapshots = JSON.parse(fs.readFileSync(path.join(dir, nomeLote+'-render-entrada.json')));
 const assets = path.join(dir, 'img');
 const nomes = new Set(fs.readdirSync(media));
 const browser = await chromium.launch({headless: true, executablePath:
  '/Users/davisousa/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'});
 const resultados = [];
 for (const width of [390, 1280]) {
  const page = await browser.newPage({viewport: {width, height: width === 390 ? 844 : 900}});
  await page.route('https://anki-local.invalid/**', async route => {
   const name = decodeURIComponent(new URL(route.request().url()).pathname.slice(1));
   if (nomeLote === 'comentarios' && path.basename(name) === name && fs.existsSync(path.join(assets,name)))
    await route.fulfill({path:path.join(assets,name)});
   else if (nomes.has(name)) await route.fulfill({path:path.join(media, name)});
   else await route.abort();
  });
  for (const {id, question, answer, css} of snapshots) {
   for (const [side, html] of Object.entries({question,answer})) {
    await page.setContent(`<!doctype html><html class="${width === 390 ? 'mobile' : ''}"><meta charset="utf-8"><base href="https://anki-local.invalid/"><style>${css}</style><body class="card">${html}</body></html>`);
    await page.evaluate(() => Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))));
    const result = await page.evaluate(() => ({
      largura: document.documentElement.scrollWidth,
      imagens: [...document.images].filter(i=>i.getBoundingClientRect().width).map(i=>{
        const b = i.getBoundingClientRect();
        return {file: i.getAttribute('src'), w: b.width, h: b.height, carregada: !!i.naturalWidth};
      }),
      mascara: (() => {
       const mask = document.querySelector('.kh-over img');
       const base = document.querySelector('#kh-img img');
       if (!mask || !base) return null;
       const a=mask.getBoundingClientRect(), b=base.getBoundingClientRect();
       return Math.abs(a.width-b.width)<1 && Math.abs(a.height-b.height)<1 && Math.abs(a.x-b.x)<1 && Math.abs(a.y-b.y)<1;
      })()
    }));
    resultados.push({id, width, side, ...result});
    if (width === 390 && nomeLote !== 'antes-comentarios') await page.screenshot({path:path.join(dir, 'renders-io', id+'-'+side+'.png')});
   }
  }
  await page.close();
 }
 await browser.close();
 fs.writeFileSync(path.join(dir, nomeLote+'-render-metricas.json'), JSON.stringify(resultados,null,2));
 if (resultados.some(r=>r.largura>r.width+1 || (nomeLote==='io' && !r.imagens.length) || r.imagens.some(i=>!i.carregada) || r.mascara===false))
  process.exitCode=1;
 console.log(resultados.length, 'renders');
})().catch(error => {console.error(error);process.exitCode=1});
