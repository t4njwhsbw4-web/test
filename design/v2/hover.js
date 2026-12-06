const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + process.cwd() + '/index.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => { document.documentElement.style.scrollBehavior='auto'; window.scrollTo(0, 560); });
  await p.waitForTimeout(400);
  await p.hover('.tiles > .tile:first-child');
  await p.waitForTimeout(1100);
  const el = await p.$('.tiles');
  await el.screenshot({ path: 'hover.png' });
  await b.close();
  console.log('ok');
})();
