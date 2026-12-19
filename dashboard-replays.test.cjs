// Run from the manual root with Node.js, Playwright and Chromium available.
// Intercept every request so the test exercises the checkout without GitHub.
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const { chromium } = require('playwright');

for (const [version, expected] of [['v2', 6], ['v3', 3]]) {
  test(`Navigation ${version} replay gallery`, { timeout: 90000 },
    t => checkGallery(t, version, expected));
}

async function checkGallery(t, version, expected) {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage();
  page.setDefaultTimeout(10000);

  const dir = `robot_control/navigation-${version}/`;
  const report = dir + 'RESULTS.md';
  const files = [report, ...fs.readdirSync(dir + 'replays')
    .filter(name => name.endsWith('.mp4')).map(name => dir + 'replays/' + name)];
  const tree = files.map(path => ({ path, type: 'blob', size: fs.statSync(path).size }));
  tree.push({ path: 'large.txt', type: 'blob', size: 1500000 });
  const sha = 'a'.repeat(40);
  const raw = 'https://raw.githubusercontent.com/minesoil/Argus.vac-manual/' + sha + '/';
  const site = 'https://manual.test/';
  await page.route('**/*', route => {
    const url = route.request().url();
    if (url.includes('/branches/')) return route.fulfill({ json: { commit: { sha } } });
    if (url.includes('/git/trees/')) return route.fulfill({ json: { tree } });
    if (url.startsWith(raw) && files.includes(url.slice(raw.length))) {
      return route.fulfill({ path: url.slice(raw.length), headers: { 'Access-Control-Allow-Origin': '*' } });
    }
    if (url.startsWith(site)) return route.fulfill({ path: url.slice(site.length) || 'index.html' });
    return route.abort();
  });

  await page.goto(site + '#file=' + encodeURIComponent(report));
  const links = page.locator('#file-content a[href$=".mp4"]');
  const video = page.locator('video');
  await links.first().waitFor();
  assert.equal(await links.count(), expected);
  const played = new Set();
  for (const link of await links.all()) {
    const href = await link.getAttribute('href');
    await link.click();
    await video.waitFor();
    const src = raw + decodeURIComponent(href.slice('#file='.length));
    assert.equal(await video.getAttribute('src'), src);
    assert.equal(await page.locator('#download').getAttribute('href'), src);
    await video.evaluate(async v => {
      if (!v.controls) throw Error('Missing playback controls');
      await v.play();
      await new Promise(resolve => v.requestVideoFrameCallback(resolve));
      v.pause();
    });
    played.add(src);
    await page.goBack();
    await links.first().waitFor();
  }
  assert.equal(played.size, expected);

  await page.goto(site + await links.first().getAttribute('href'));
  await page.reload();
  await video.dispatchEvent('error');
  assert.match(await page.locator('#notice').innerText(), /Raw file/);
  await page.goto(site + '#file=large.txt');
  await page.getByText('Preview unavailable.').waitFor();
  assert.match(await page.locator('#notice').innerText(), /1 MB/);
}
