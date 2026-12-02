const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const errors = [];
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  page.on('pageerror', error => errors.push(error.message));
  await page.goto('http://127.0.0.1:4173', { waitUntil: 'networkidle' });
  await page.locator('#content').waitFor({ state: 'attached' });
  await page.waitForTimeout(500);
  if (!(await page.locator('#content h1').first().isVisible().catch(() => false))) {
    const diagnostic = await page.evaluate(() => ({ hash: location.hash, content: document.querySelector('#content')?.innerText?.slice(0, 1200), body: document.body.innerText.slice(0, 1600) }));
    throw new Error('Initial workspace did not render a visible H1. Runtime errors: ' + JSON.stringify(errors) + '; DOM: ' + JSON.stringify(diagnostic));
  }

  const assistant = page.locator('#assistant');
  const initialAssistantDisplay = await assistant.evaluate(node => getComputedStyle(node).display);
  if (initialAssistantDisplay !== 'none') {
    throw new Error('RevenueFlow Intelligence assistant should not obscure the workspace on initial load.');
  }
  await page.locator('#rfTopBrain').click();
  const assistantOpened = await page.evaluate(() => ({
    display: getComputedStyle(document.querySelector('#assistant')).display,
    focusedInput: document.activeElement?.id
  }));
  if (assistantOpened.display === 'none' || assistantOpened.focusedInput !== 'assistantInput') {
    throw new Error('Top-bar Intelligence control did not open and focus the assistant: ' + JSON.stringify(assistantOpened));
  }
  await page.locator('#assistant [data-action="assistant-close"]').click();
  const assistantClosed = await assistant.evaluate(node => getComputedStyle(node).display);
  if (assistantClosed !== 'none') throw new Error('Assistant close control did not dismiss the panel.');

  const routes = await page.locator('.navbtn[data-page]').evaluateAll(nodes =>
    [...new Set(nodes.map(node => node.dataset.page).filter(Boolean))]
  );
  const visited = [];
  for (const route of routes) {
    const link = page.locator('.navbtn[data-page="' + route + '"]').first();
    if (!(await link.count())) continue;
    await link.click();
    await page.locator('#content h1').first().waitFor();
    const heading = (await page.locator('#content h1').first().innerText()).trim();
    if (!heading) throw new Error('Workspace "' + route + '" rendered without a visible page heading.');
    if (['dashboard', 'cfo', 'pricing'].includes(route)) {
      const visualIdentity = await page.evaluate(() => {
        const heading = document.querySelector('#content .heading h1');
        const header = document.querySelector('#content .heading');
        const primaryGroup = document.querySelector('.sidebar #nav>.navgroup:first-child');
        const active = document.querySelector('.sidebar #nav .navbtn.active');
        return {
          headingSize: heading ? parseFloat(getComputedStyle(heading).fontSize) : 0,
          headerAccent: header ? getComputedStyle(header).borderLeftColor : '',
          headerTreatment: header ? getComputedStyle(header).backgroundImage : '',
          primaryGroupTreatment: primaryGroup ? getComputedStyle(primaryGroup).backgroundImage : '',
          activeNav: active ? getComputedStyle(active).backgroundColor : ''
        };
      });
      if (visualIdentity.headingSize < 28 ||
          !visualIdentity.headerTreatment.includes('gradient') ||
          !visualIdentity.primaryGroupTreatment.includes('gradient') ||
          !visualIdentity.headerAccent.includes('36, 94, 219')) {
        throw new Error('Primary workspace visual hierarchy regression on "' + route + '": ' + JSON.stringify(visualIdentity));
      }
    }
    const routeWidths = [];
    for (const width of [320, 390, 768, 1440]) {
      await page.setViewportSize({ width, height: 900 });
      await page.waitForTimeout(40);
      const dimensions = await page.evaluate(() => ({
        viewport: window.innerWidth,
        document: document.documentElement.scrollWidth
      }));
      routeWidths.push({ width, document: dimensions.document });
      if (dimensions.document > dimensions.viewport + 1) {
        throw new Error('Horizontal overflow in workspace "' + route + '" at ' + width + 'px: document=' + dimensions.document + 'px.');
      }
    }
    await page.setViewportSize({ width: 1440, height: 1000 });
    visited.push({ route, heading, responsiveWidths: routeWidths });
  }

  const viewportResults = [];
  for (const width of [320, 360, 375, 390, 430, 560, 760, 768, 900, 1024, 1280, 1440, 1920]) {
    await page.setViewportSize({ width, height: 900 });
    await page.waitForTimeout(60);
    const dimensions = await page.evaluate(() => ({
      viewport: window.innerWidth,
      document: document.documentElement.scrollWidth,
      body: document.body.scrollWidth
    }));
    viewportResults.push({ width, ...dimensions });
    if (dimensions.document > dimensions.viewport + 1) {
      throw new Error('Horizontal page overflow at ' + width + 'px: document=' + dimensions.document + 'px.');
    }
  }

  const keyboard = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await keyboard.goto('http://127.0.0.1:4173', { waitUntil: 'networkidle' });
  await keyboard.keyboard.press('Tab');
  const focus = await keyboard.evaluate(() => ({
    tag: document.activeElement?.tagName,
    name: document.activeElement?.getAttribute('aria-label') || document.activeElement?.innerText?.trim() || document.activeElement?.getAttribute('title') || ''
  }));
  if (!focus.tag || focus.tag === 'BODY') throw new Error('Keyboard navigation did not move focus to an interactive control.');

  const reduced = await browser.newPage({
    viewport: { width: 1280, height: 900 },
    reducedMotion: 'reduce'
  });
  await reduced.goto('http://127.0.0.1:4173', { waitUntil: 'networkidle' });
  const motion = await reduced.evaluate(() => {
    const brain = document.querySelector('.rf-top-brain .rf-brain-glyph');
    // The startup loader intentionally removes itself. Create a temporary
    // styled compass ring so the reduced-motion CSS can be tested independently.
    const ring = document.createElement('div');
    ring.className = 'rf-compass-ring';
    document.body.appendChild(ring);
    const result = {
      brainAnimation: brain ? getComputedStyle(brain).animationName : 'missing',
      compassAnimation: getComputedStyle(ring).animationName
    };
    ring.remove();
    return result;
  });
  if (motion.brainAnimation !== 'none' || motion.compassAnimation !== 'none') {
    throw new Error('Reduced-motion preference did not disable continuous brand animations: ' + JSON.stringify(motion));
  }
  if (errors.length) throw new Error('Browser runtime errors: ' + errors.join(' | '));

  console.log(JSON.stringify({
    result: 'PASS',
    routesVisited: visited.length,
    visited,
    viewportResults,
    firstKeyboardFocus: focus,
    reducedMotion: motion,
    runtimeErrors: errors.length
  }, null, 2));
  await browser.close();
})().catch(error => {
  console.error(error);
  process.exit(1);
});
