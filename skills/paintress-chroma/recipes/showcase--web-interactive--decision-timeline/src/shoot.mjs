// node shoot.mjs keyframes | video [fps]   (serves this folder; frame-exact via window.__setT)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import { fileURLToPath } from 'node:url'; import { chromium } from 'playwright';
const root = path.dirname(fileURLToPath(import.meta.url)), [mode = 'keyframes', fps = '30'] = process.argv.slice(2);
const types = { '.html': 'text/html', '.js': 'text/javascript' };
const srv = http.createServer((q, r) => { const p = path.join(root, new URL(q.url, 'http://x').pathname);
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
await new Promise((r) => srv.listen(5174, r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
pg.on('pageerror', (e) => console.error('[pageerror]', e.message));
await pg.goto('http://localhost:5174/index.html?capture=1'); await pg.waitForFunction(() => window.__ready === true);
const out = path.join(root, 'out', mode); fs.mkdirSync(out, { recursive: true });
const dur = await pg.evaluate(() => window.__DUR);
const times = mode === 'video' ? Array.from({ length: Math.round(dur * +fps) + 1 }, (_, i) => i / +fps) : [0.8, 3, 6.5, 9.5, 12.5];
for (const [i, t] of times.entries()) { await pg.evaluate((x) => window.__setT(x), t);
  await pg.screenshot({ path: path.join(out, mode === 'video' ? `f${String(i).padStart(5, '0')}.png` : `t${t.toFixed(2)}.png`) }); }
console.log('wrote', times.length, 'frames to', out); await b.close(); srv.close();
