# Material didático — Integração Bancária a Pagar

Slides em HTML (16:9, 1280×720) exportados para PDF. Rascunho interno que vai
virar a documentação para clientes.

- `index.html` — todos os slides, um `<section class="slide">` por página.
  Diagramas em SVG inline.
- `estilo.css` — tipografia, cores e componentes (selos, cartões, tabelas,
  trilhas de menu).
- `fontes/` — Inter e JetBrains Mono (OFL), para o PDF sair igual em qualquer
  máquina.
- `gerar-pdf.js` — `node docs/material-didatico/gerar-pdf.js [saida.pdf]`
  (precisa do Playwright). Sem ele: abrir `index.html` no Chrome e imprimir em
  PDF, sem margens e com “gráficos de plano de fundo”.

## Regras do conteúdo

- Toda afirmação aponta para a base em `docs/consulta` ou para o manual
  citado no rodapé do slide.
- Selos: **Cliente** (entra na documentação para clientes), **Interno**,
  **⚠ A confirmar** (sem fonte completa ou dependente de teste) e
  **Em revisão** (vem dos PRs ainda não incorporados).
- O último slide lista as pendências de verificação.
