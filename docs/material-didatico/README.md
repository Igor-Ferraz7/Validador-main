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
- `gerar_grades.py` — gera as páginas “casa por casa” da Parte 2 (segmento A,
  headers, B, boleto, J, J-52, O, N e trailers) e as grava em `index.html`
  entre os marcadores `<!-- GRADES:nome -->` e `<!-- /GRADES:nome -->`. Não
  edite à mão o que está entre esses marcadores: mude o script e rode
  `python3 docs/material-didatico/gerar_grades.py`.
- `arquivo_exemplo.py` — o arquivo de remessa fictício usado nessas páginas,
  montado campo a campo e conferido (240 posições por linha, totais dos
  trailers batendo, dígitos verificadores dos códigos de barras calculados).
- `gerar_cliente.py` — monta `cliente.html`, o rascunho do guia para clientes,
  a partir de `index.html`: pega só os slides do cliente, tira selos, notas
  internas (`.so-interno`) e rodapés com caminhos do projeto, renumera as
  partes e aplica os ajustes de texto listados no script. O que ainda depende
  de decisão aparece em amarelo. Não edite `cliente.html` à mão: rode
  `python3 docs/material-didatico/gerar_cliente.py` e depois
  `node docs/material-didatico/gerar-pdf.js guia.pdf cliente.html`.
- `prototipos/` — as ideias de ilustração apresentadas antes da escolha.
  `gerar_vocabulario_malote.py` gera os 4 modelos do vocabulário e os 4 do
  malote.

## Regras do conteúdo

- Toda afirmação aponta para a base em `docs/consulta` ou para o manual
  citado no rodapé do slide.
- Selos: **Cliente** (entra na documentação para clientes), **Interno**,
  **⚠ A confirmar** (sem fonte completa ou dependente de teste) e
  **Em revisão** (vem dos PRs ainda não incorporados).
- O último slide lista as pendências de verificação.
