// Desktop shots with banners/sticky bars removed. Usage: node tools/cap2.mjs <url> <jobs.json>
// jobs: [{"out","text"|null,"offset":160,"w":1200,"h":760,"sc":2,"full":false}]
import fs from 'fs';
import {createRequire} from 'module';
const require = createRequire(process.env.PLAYWRIGHT_NODE_MODULES || import.meta.url); // npm i -D playwright, or point PLAYWRIGHT_NODE_MODULES at a folder that has it
const {chromium} = require('playwright');
const [url, jobsFile] = process.argv.slice(2);
const jobs = JSON.parse(fs.readFileSync(jobsFile, 'utf8'));
const b = await chromium.launch({channel: 'chrome', headless: true, args: process.env.NOH2 ? ['--disable-http2'] : []});
const p = await b.newPage({viewport: {width: jobs[0].w ?? 1200, height: jobs[0].h ?? 760}, deviceScaleFactor: jobs[0].sc ?? 2});
await p.goto(url, {waitUntil: 'networkidle', timeout: 60000}).catch(() => {});
await p.waitForTimeout(2500);
const clean = () => p.evaluate(() => {
  for (const el of [...document.querySelectorAll('body *')]) {
    const cs = getComputedStyle(el);
    if ((cs.position === 'fixed' || cs.position === 'sticky') && /news alerts|TABLE OF CONTENTS|cookie|Jump to/i.test(el.textContent || '')) el.remove();
  }
  for (const el of [...document.querySelectorAll('body *')]) if (el.children.length < 4 && /To sign up for news alerts/.test(el.textContent || '')) { let x = el; while (x.parentElement && x.parentElement.children.length === 1) x = x.parentElement; x.remove(); }
});
for (const j of jobs) {
  await clean();
  if (j.text) await p.evaluate(([t, off]) => { const n = [...document.querySelectorAll('h1,h2,h3,h4,p,li,div,span,a')].find((x) => x.textContent.trim().startsWith(t)); if (n) window.scrollTo(0, n.getBoundingClientRect().top + window.scrollY - off); }, [j.text, j.offset ?? 160]);
  else await p.evaluate(() => window.scrollTo(0, 0));
  await p.waitForTimeout(1200); await clean();
  await p.screenshot({path: j.out, fullPage: !!j.full});
  console.log('saved', j.out);
}
await b.close();
