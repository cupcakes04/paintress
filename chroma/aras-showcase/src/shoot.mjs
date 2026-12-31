// Capture frames from the timeline, frame-exact (the page is driven by window.__setT).
//   node shoot.mjs keyframes [style]          key moments of every beat → out/keyframes/ + contact sheet
//   node shoot.mjs frames <dir> <style> t...  given times
//   node shoot.mjs video [style] [fps] [from] [to]   every frame (or a range) → out/video/frames/
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { chromium } from 'playwright';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..');
const [mode = 'keyframes', ...rest] = process.argv.slice(2);

const KEY = [0.8, 1.7, 5.5, 9.0, 11.6, 14.1, 15.8, 17.9, 18.6, 20.6, 22.0, 23.4, 24.6, 26.9, 28.6, 30.5];

const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.ttf': 'font/ttf', '.png': 'image/png', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(p).toLowerCase()] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
await new Promise((r) => server.listen(5173, r));
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
page.on('pageerror', (e) => console.error('[pageerror]', e.message));
page.on('console', (m) => { if (m.type() === 'error') console.error('[page]', m.text()); });

const SCN = process.env.SCENARIO || 'city';
async function open(style) {
  await page.goto(`http://localhost:5173/src/index.html?style=${style}&capture=1&scenario=${SCN}`);
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 90000 });
}
async function shoot(t, file) {
  await page.evaluate((x) => window.__setT(x), t);
  await page.screenshot({ path: file });
}

if (mode === 'keyframes' || mode === 'frames') {
  const dir = mode === 'keyframes' ? 'keyframes' : rest.shift();
  const style = rest.shift() || 'magi';
  const times = mode === 'keyframes' ? KEY : rest.map(Number);
  const out = path.join(root, 'out', dir); fs.mkdirSync(out, { recursive: true });
  await open(style);
  const files = [];
  for (const t of times) { const f = path.join(out, `t${t.toFixed(2).padStart(5, '0')}.png`); await shoot(t, f); files.push(f); console.log('wrote', path.relative(root, f)); }
  if (mode === 'keyframes') {   // contact sheet: 4 columns, labelled with time
    const cols = 4, inputs = files.flatMap((f) => ['-i', f]);
    const lab = files.map((f, i) => `[${i}]scale=480:-1,drawtext=text='${times[i].toFixed(1)} s':x=10:y=10:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6[v${i}]`).join(';');
    const pad = (cols - (files.length % cols)) % cols;
    const pads = Array.from({ length: pad }, (_, i) => `color=black:size=480x270:d=1[p${i}]`).join(';');
    const all = [...files.map((_, i) => `[v${i}]`), ...Array.from({ length: pad }, (_, i) => `[p${i}]`)].join('');
    const fc = `${lab}${pad ? ';' + pads : ''};${all}xstack=inputs=${files.length + pad}:layout=${Array.from({ length: files.length + pad }, (_, i) => `${(i % cols) * 480}_${Math.floor(i / cols) * 270}`).join('|')}`;
    execFileSync('ffmpeg', ['-v', 'error', '-y', ...inputs, ...(pad ? [] : []), '-filter_complex', fc, '-frames:v', '1', path.join(out, 'sheet.png')]);
    console.log('wrote', path.relative(root, path.join(out, 'sheet.png')));
  }
} else if (mode === 'video') {
  const style = rest[0] || 'magi', fps = +(rest[1] || 30);
  const from = rest[2] !== undefined ? +rest[2] : null, to = rest[3] !== undefined ? +rest[3] : null;   // optional frame range (re-render part)
  const out = path.join(root, 'out', 'video', 'frames');
  if (from === null) fs.rmSync(out, { recursive: true, force: true });
  fs.mkdirSync(out, { recursive: true });
  await open(style);
  const n = Math.round((await page.evaluate(() => window.__DUR)) * fps);
  for (let i = from ?? 0; i <= (to ?? n); i++) {
    await shoot(i / fps, path.join(out, `f${String(i).padStart(5, '0')}.png`));
    if (i % fps === 0) console.log(`frame ${i}/${n}`);
  }
}
await browser.close();
server.close();
