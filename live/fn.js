const { chromium } = require('/opt/node-tools/node_modules/playwright-core');
(async () => {
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs=[]; p.on('pageerror',e=>errs.push(e.message.slice(0,120)));
  await p.goto('https://www.novara-media.ch/', { waitUntil:'load', timeout:45000 });
  await p.waitForTimeout(3500);
  const read = async () => ({ sum: await p.textContent('#cSum'), n: await p.textContent('#cVal'), u: await p.textContent('#cUnit') });
  await p.click('#cPl'); await p.click('#cPl'); await p.waitForTimeout(900);
  console.log('3x Event ', JSON.stringify(await read()), '(erwartet 600)');
  await p.click('.c-opt[data-k="film"]'); await p.waitForTimeout(900);
  console.log('3x Film  ', JSON.stringify(await read()), '(erwartet 2670)');
  await p.click('.c-opt[data-k="agentur"]'); await p.waitForTimeout(900);
  console.log('3x Agentur', JSON.stringify(await read()), '(erwartet 660)');
  // Formular vorhanden und Felder benennbar
  const form = await p.evaluate(() => {
    const f = document.querySelector('#nv-host form, #nv-host .cta-form');
    if (!f) return null;
    return { tag:f.tagName, felder:[...f.querySelectorAll('input,textarea')].map(i=>i.name||i.type), knopf: !!f.querySelector('button,[type=submit]') };
  });
  console.log('Formular ', JSON.stringify(form));
  // Video abspielbar
  await p.click('#nv-host .pj .vid-cover');
  await p.waitForTimeout(1800);
  console.log('Video laeuft:', await p.evaluate(()=>{const v=document.querySelector('#nv-host .pj video');return v?!v.paused:null}));
  // Rechtstexte erreichbar
  console.log('Impressum oeffnet:', await p.evaluate(()=>!!document.querySelector('#nv-host a[href="#impressum"]')));
  console.log('Fehler:', errs.length?errs.join(' | '):'keine');
  await b.close();
})();
