// Gera o PDF do material a partir de index.html.
// Uso: node docs/material-didatico/gerar-pdf.js [saida.pdf] [origem.html]
// Sem origem, usa index.html. Para o guia do cliente: ... saida.pdf cliente.html
// Requer Playwright (npm i -D playwright && npx playwright install chromium).
// Sem Playwright: abrir index.html no Chrome e imprimir em PDF
// (margens: nenhuma; marcar "gráficos de plano de fundo").
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const origem = path.resolve(__dirname, process.argv[3] || 'index.html');
  const saida = process.argv[2] || path.join(__dirname, 'integracao-bancaria-a-pagar.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + origem, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: saida, width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log('PDF gerado em', saida);
})();
