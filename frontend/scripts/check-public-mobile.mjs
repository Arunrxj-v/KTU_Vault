import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.KTU_PLAYWRIGHT_MODULE || "playwright");
const base = process.env.KTU_TEST_FRONTEND ?? "http://127.0.0.1:3038";
const browser = await chromium.launch({ headless: true });
try {
  const page = await browser.newPage({ viewport: { width: 375, height: 812 }, isMobile: true, deviceScaleFactor: 2 });
  await page.addInitScript(() => {
    window.lab = { lcp: 0, cls: 0 };
    new PerformanceObserver((list) => {
      for (const entry of list.getEntries()) window.lab.lcp = entry.startTime;
    }).observe({ type: "largest-contentful-paint", buffered: true });
    new PerformanceObserver((list) => {
      for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.lab.cls += entry.value;
    }).observe({ type: "layout-shift", buffered: true });
  });
  const metrics = [];
  for (const route of ["/", "/ktu/2019/cst303-computer-networks-1", "/search?q=cst303"]) {
    const res = await page.goto(base + route);
    assert.equal(res.status(), 200);
    await page.locator("h1").waitFor();
    await page.waitForTimeout(300);
    const result = await page.evaluate(() => ({
      width: document.documentElement.scrollWidth, viewport: innerWidth, ...window.lab,
    }));
    assert.ok(result.width <= result.viewport, route);
    metrics.push({ route, ...result });
  }
  console.log(JSON.stringify(metrics));
} finally {
  await browser.close();
}
