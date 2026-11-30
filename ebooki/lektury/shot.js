const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1600 } });
  for (const n of process.argv.slice(2)) { await p.goto('file://' + process.cwd() + '/' + n + '.html'); await p.waitForTimeout(300); await p.screenshot({ path: n + '.png' }); }
  await b.close();
})();
