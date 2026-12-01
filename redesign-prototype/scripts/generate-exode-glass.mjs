import { build } from 'esbuild';
import { writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const painter = fileURLToPath(new URL('exode-glass-painter.js', import.meta.url));
const { outputFiles } = await build({
  entryPoints: [painter],
  bundle: true,
  minify: true,
  write: false,
  format: 'iife',
  globalName: 'PortfolioGlassPainter',
});
const executablePath = process.env.EXODE_CHROME;
const browser = await chromium.launch({ executablePath });
try {
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  await page.addScriptTag({ content: outputFiles[0].text });
  const dimensions = {
    wide: { width: 1200, height: 61, radius: 24, bezel: 14 },
    compact: { width: 420, height: 52, radius: 23, bezel: 12 },
    pill: { width: 122, height: 40, radius: 20, bezel: 11 },
    locale: { width: 34, height: 34, radius: 17, bezel: 8 },
  };
  const lenses = await page.evaluate(async shapes => {
    const entries = [];
    for (const [name, shape] of Object.entries(shapes)) {
      entries.push([name, await window.PortfolioGlassPainter.makeLens(shape)]);
    }
    return Object.fromEntries(entries);
  }, dimensions);
  await writeFile(new URL('../motion/exode-glass.generated.json', import.meta.url), JSON.stringify(lenses, null, 2) + '\n');
} finally {
  await browser.close();
}
