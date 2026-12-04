// Render dev/icon/out/*.html to 1024 px PNGs (transparent outside the rounded tile).
import { chromium } from '../../canvas/aras-showcase/src/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path';
const dir = path.resolve(path.dirname(new URL(import.meta.url).pathname), 'out');
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1024, height: 1024 } });
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.html'))) {
  await p.goto('file://' + path.join(dir, f)); await p.waitForTimeout(200);
  await p.screenshot({ path: path.join(dir, f.replace('.html', '.png')), omitBackground: true });
  console.log('rendered', f.replace('.html', '.png'));
}
await b.close();
