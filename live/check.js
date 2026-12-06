const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  for (const [name, url, w, h] of [
    ['home', 'https://www.novara-media.ch/', 1440, 900],
    ['phone', 'https://www.novara-media.ch/', 390, 844],
    ['videos', 'https://www.novara-media.ch/videos', 1440, 900],
    ['agenturen', 'https://www.novara-media.ch/agenturen', 1440, 900]
  ]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const errs = [];
    p.on('pageerror', e => errs.push('PAGEERROR: ' + e.message));
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text().slice(0, 140)); });
    try {
      await p.goto(url, { waitUntil: 'load', timeout: 45000 });
      await p.waitForTimeout(3500);
      const info = await p.evaluate(() => {
        const host = document.getElementById('nv-host');
        const hid = document.getElementById('nv-hide');
        return {
          host: !!host,
          kinder: host ? host.children.length : 0,
          wixVersteckt: !!hid,
          tiles: document.querySelectorAll('#nv-host .tile').length,
          projekte: document.querySelectorAll('#nv-host .pj').length,
          rechner: !!document.getElementById('cOpts'),
          summe: (document.getElementById('cSum') || {}).textContent,
          formular: document.querySelectorAll('#nv-host .cta-form').length,
          impressum: !!document.querySelector('#nv-host #impressum'),
          agb: !!document.querySelector('#nv-host #agb'),
          datenschutz: !!document.querySelector('#nv-host #datenschutz'),
          faq: document.querySelectorAll('#nv-host .faq details').length,
          referenzen: document.querySelectorAll('#nv-host .q-card').length,
          prozessSchritte: document.querySelectorAll('#nv-host .process .step').length,
          team: document.querySelectorAll('#nv-host .tm .m').length,
          h1: (document.querySelector('#nv-host h1') || {}).textContent
        };
      });
      console.log(name, JSON.stringify(info));
      await p.evaluate(async () => { document.documentElement.style.scrollBehavior='auto';
        const H=document.body.scrollHeight;
        for(let y=0;y<=H;y+=300){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}
        window.scrollTo(0,0); await new Promise(r=>setTimeout(r,500)); });
      await p.screenshot({ path: name + '.png', fullPage: name === 'home' || name === 'phone' });
    } catch (e) { console.log(name, 'FEHLER:', e.message.slice(0, 160)); }
    if (errs.length) console.log(name, 'MELDUNGEN:', errs.slice(0, 4).join(' | '));
    await p.close();
  }
  await b.close();
})();
