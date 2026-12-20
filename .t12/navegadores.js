// Los dos navegadores que instaló Menairos abren una página propia, sin red.
const http = require('http');
const { chromium, firefox } = require('playwright-core');
const html = "<!doctype html><p id=p>sin JS</p><script>document.getElementById('p').textContent='JS '+(6*7)</script>";
(async () => {
  const server = http.createServer((_, r) => { r.setHeader('Content-Type', 'text/html'); r.end(html); });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  let bad = 0;
  for (const [name, type] of Object.entries({ chromium, firefox })) {
    try {
      const b = await type.launch();
      const page = await b.newPage();
      await page.goto(`http://127.0.0.1:${server.address().port}/`);
      const text = await page.innerText('#p');
      console.log(`R1 ${name} ${b.version()}: ${text}`);
      if (text !== 'JS 42') bad = 1;
      await b.close();
    } catch (e) { bad = 1; console.log(`R1 ${name} FALLA: ${e.message}`); }
  }
  let out = 'sin red';
  try { await fetch('https://registry.npmjs.org/', { signal: AbortSignal.timeout(5000) }); out = 'CON RED'; bad = 1; } catch {}
  console.log(`R1 red de la prueba: ${out}`);
  server.close();
  process.exit(bad);
})();
