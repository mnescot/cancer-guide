// Print build/book.html to PDF with headless Chromium.
// Usage: node tools/print_pdf.js build/book.html out.pdf
// The last line of stdout is a JSON report: formulas rendered and blocks that
// are wider than the text column (long code lines, wide tables or formulas).
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [input, output] = process.argv.slice(2).map((p) => path.resolve(p));
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM_EXECUTABLE_PATH || undefined,
  });
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  page.on('requestfailed', (r) => errors.push('failed to load ' + r.url()));
  await page.goto('file://' + input, { waitUntil: 'load' });
  await page.waitForFunction('window.bookReady === true', null, { timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  const report = await page.evaluate(() => {
    const overflow = [];
    const column = document.querySelector('section.chapter, section.frontmatter');
    const limit = column ? column.clientWidth + 1 : 1e9;
    for (const el of document.querySelectorAll('pre, table, .katex-display, figure img')) {
      const width = el.tagName === 'PRE' ? el.scrollWidth : el.getBoundingClientRect().width;
      if (width > limit) {
        const where = el.closest('section');
        overflow.push((where ? where.className.replace(/.*pg-/, '') : '?') + ' ' + el.tagName.toLowerCase() +
          ': ' + el.textContent.trim().slice(0, 70).replace(/\s+/g, ' '));
      }
    }
    return { math: document.querySelectorAll('.katex').length, mathErrors: window.mathErrors, overflow };
  });
  if (errors.length || report.mathErrors.length) {
    console.error([...errors, ...report.mathErrors].join('\n'));
    process.exit(1);
  }
  await page.pdf({ path: output, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true });
  await browser.close();
  console.log(JSON.stringify(report));
})();
