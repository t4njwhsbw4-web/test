const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const url = 'file://' + process.cwd() + '/index.html';
  for (const [name, w, h] of [['desk', 1440, 900], ['phone', 390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    const errs = [];
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(url, { waitUntil: 'networkidle' });
    // alles einblenden lassen: langsam durchscrollen
    await p.evaluate(async () => {
      document.documentElement.style.scrollBehavior = 'auto';
      const H = document.body.scrollHeight;
      for (let y = 0; y <= H; y += 300) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 90)); }
      window.scrollTo(0, 0);
      await new Promise(r => setTimeout(r, 600));
    });
    await p.screenshot({ path: name + '.png', fullPage: true });
    if (errs.length) console.log(name, 'CONSOLE ERRORS:', errs.join(' | '));
    await p.close();
  }
  await b.close();
  console.log('fertig');
})();
