// Photo-title open (the Elon / Buffett look): a person or product photo in the top half over a blurred copy of itself,
// a Bebas Neue uppercase headline at the bottom of that half, accent words in Pentridge purple. Writes a 1080x960 PNG
// whose bottom 7% fades to transparent, ready to overlay on the top half of the reel (see README.md).
// Usage: node open.mjs --photo buffett.jpg --lines "23-HOUR TRADING|STARTS TODAY" --accent "23-HOUR" --out open.png [--size 176] [--top -30] [--h 1010]
import fs from 'fs'; import path from 'path'; import {createRequire} from 'module';
const require = createRequire(process.env.PLAYWRIGHT_NODE_MODULES || import.meta.url); // npm i -D playwright, or point PLAYWRIGHT_NODE_MODULES at a folder that has it
const {chromium} = require('playwright');
const here = path.dirname(new URL(import.meta.url).pathname);
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const photo = path.resolve(arg('photo')), out = path.resolve(arg('out', 'open.png'));
const lines = arg('lines', 'HEADLINE|GOES HERE').split('|'), accent = arg('accent', '').toUpperCase().split(',').filter(Boolean);
const size = +arg('size', 176), top = +arg('top', -30), h = +arg('h', 1010);
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const words = lines.map((ln) => '<div>' + ln.split(' ').map((w) => accent.includes(w.toUpperCase()) ? `<span class="v">${esc(w)}</span>` : esc(w)).join(' ') + '</div>').join('');
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Bebas;src:url(file://${here}/BebasNeue-Regular.ttf)}
html,body{margin:0;background:transparent}
#c{position:relative;width:1080px;height:960px;overflow:hidden;-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 93%,transparent 100%)}
.bg{position:absolute;inset:-60px;background:url('file://${photo}') center 30%/cover;filter:blur(30px) brightness(.55)}
.ph{position:absolute;left:50%;top:${top}px;height:${h}px;transform:translateX(-50%);-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 14%,#000 86%,transparent 100%)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.45) 100%)}
.t{position:absolute;left:20px;right:20px;bottom:96px;text-align:center;font-family:Bebas;color:#fff;text-transform:uppercase;text-shadow:0 4px 18px rgba(0,0,0,.55),0 2px 4px rgba(0,0,0,.4)}
.t div{font-size:${size}px;line-height:.92;letter-spacing:${size * 0.01}px}.v{color:#7c52ff}
</style></head><body><div id="c"><div class="bg"></div><img class="ph" src="file://${photo}"><div class="sh"></div><div class="t">${words}</div></div></body></html>`;
const tmp = path.join(path.dirname(out), '.open-tmp.html'); fs.writeFileSync(tmp, html);
const b = await chromium.launch({channel: 'chrome', headless: true});
const p = await b.newPage({viewport: {width: 1080, height: 960}});
await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({path: out, omitBackground: true}); await b.close(); fs.unlinkSync(tmp);
console.log('saved', out);
