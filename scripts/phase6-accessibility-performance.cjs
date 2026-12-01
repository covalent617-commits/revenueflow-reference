const { chromium } = require('playwright');
const path = require('path');

const routes = ['dashboard', 'cfo', 'leak-radar', 'analytics', 'migration', 'integrations', 'intelligence', 'settings'];

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  const runtimeErrors = [];
  page.on('pageerror', error => runtimeErrors.push(error.message));
  await page.goto('http://127.0.0.1:4173', { waitUntil: 'networkidle' });
  await page.addScriptTag({ path: require.resolve('axe-core/axe.min.js') });
  await page.locator('#content h1').first().waitFor();

  const results = [];
  for (const route of routes) {
    const nav = page.locator('.navbtn[data-page="' + route + '"]').first();
    if (!(await nav.count())) throw new Error('Phase 6 audit route is not registered: ' + route);
    await nav.click();
    await page.locator('#content h1').first().waitFor();
    const report = await page.evaluate(async () => window.axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] }
    }));
    results.push({
      route,
      heading: (await page.locator('#content h1').first().innerText()).trim(),
      violations: report.violations.map(v => ({
        id: v.id, impact: v.impact, help: v.help,
        nodes: v.nodes.slice(0, 8).map(n => ({ target: n.target, summary: n.failureSummary }))
      })),
      passes: report.passes.length,
      incomplete: report.incomplete.length
    });
  }

  const performance = await page.evaluate(() => {
    const nav = performance.getEntriesByType('navigation')[0];
    const paint = performance.getEntriesByType('paint');
    return {
      domContentLoadedMs: Math.round(nav.domContentLoadedEventEnd),
      loadEventMs: Math.round(nav.loadEventEnd),
      transferBytes: nav.transferSize || null,
      firstContentfulPaintMs: Math.round(paint.find(x => x.name === 'first-contentful-paint')?.startTime || 0)
    };
  });
  const violationCount = results.reduce((sum, r) => sum + r.violations.length, 0);
  const nodeCount = results.reduce((sum, r) => sum + r.violations.reduce((n, v) => n + v.nodes.length, 0), 0);
  const output = { result: violationCount ? 'FAIL' : 'PASS', routesAudited: results.length, violationCount, affectedNodes: nodeCount, performance, runtimeErrors, routes: results };
  console.log(JSON.stringify(output, null, 2));
  await browser.close();
  if (violationCount || runtimeErrors.length) process.exit(1);
})().catch(error => { console.error(error); process.exit(1); });