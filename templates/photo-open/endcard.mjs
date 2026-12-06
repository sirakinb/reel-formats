// End card: any image (the Automation Hour promo by default) full width over a blurred, darkened copy of itself,
// with soft top/bottom edges, as a 1080x1920 PNG. Usage: node endcard.mjs --img automation-hour.jpg --out endcard.png
import fs from 'fs'; import path from 'path'; import {createRequire} from 'module';
const require = createRequire(process.env.PLAYWRIGHT_NODE_MODULES || import.meta.url);
const {chromium} = require('playwright');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const img = path.resolve(arg('img')), out = path.resolve(arg('out', 'endcard.png'));
const html = `<!doctype html><html><head><style>html,body{margin:0;background:#000}
#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;display:flex;align-items:center}
.bg{position:absolute;inset:-60px;background:url('file://${img}') center/cover;filter:blur(40px) brightness(.55)}
.fg{position:relative;width:1080px;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 6%,#000 94%,transparent 100%)}
</style></head><body><div id="c"><div class="bg"></div><img class="fg" src="file://${img}"></div></body></html>`;
const tmp = path.join(path.dirname(out), '.endcard-tmp.html'); fs.writeFileSync(tmp, html);
const b = await chromium.launch({channel: 'chrome', headless: true});
const p = await b.newPage({viewport: {width: 1080, height: 1920}});
await p.goto('file://' + tmp); await p.waitForTimeout(400);
await p.screenshot({path: out}); await b.close(); fs.unlinkSync(tmp);
console.log('saved', out);
