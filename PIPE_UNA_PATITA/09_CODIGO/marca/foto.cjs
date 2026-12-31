// node foto.cjs <pagina.html> <salida.png> <ancho> <alto> [argumento de dibuja()]
const { chromium } = require('playwright'), path = require('path'), http = require('http'), fs = require('fs');
(async () => { const [, , pag, sal, w, h, arg = ''] = process.argv, T = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.ttf': 'font/ttf' }, raiz = path.resolve(__dirname, '../..');
  const s = http.createServer((q, r) => { const f = path.join(raiz, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(raiz) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1', async () => {
    const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 800, height: 600 } }); p.on('pageerror', e => console.log('ERROR', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text()));
    await p.goto(`http://127.0.0.1:${s.address().port}/09_CODIGO/marca/${pag}`); for (const a of arg.split(',')) { await p.evaluate(v => dibuja(v), a); const u = await p.evaluate(() => c.toDataURL('image/png')); const f = sal.replace('%', a); fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); console.log(f, fs.statSync(f).size); }
    await b.close(); s.close(); }); })();
