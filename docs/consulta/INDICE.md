# Base de consulta CNAB 240

Documentação de referência para responder perguntas sobre layout CNAB 240, as
particularidades de cada banco e a operação no ERP — sem precisar reabrir os
manuais em PDF a cada pergunta.

A skill [`consultar-cnab`](../../.claude/skills/consultar-cnab/SKILL.md) lê
desta pasta, carregando **só o arquivo necessário** para cada pergunta.

---

## A regra desta base

**Nada entra sem fonte.** Cada afirmação aponta para o manual (com item ou
linha do `.txt` extraído) ou para a linha do template de onde veio. O que não
for rastreável até uma fonte primária fica **marcado como não verificado** ou
não entra.

Onde o manual é ambíguo ou se contradiz, a ambiguidade é **registrada**, não
resolvida por palpite. Veja, por exemplo, a posição da chave PIX no segmento
B ou o `BBBB` do convênio Santander.

### Qualidade da fonte por banco

| Banco | Fonte | Confiança |
|---|---|---|
| Banco do Brasil, Santander, Bradesco, Itaú, Sicredi, Sicoob | Manual oficial em `docs/cnab/` | **Alta** — citação direta |
| Caixa | Manual da Caixa de 2018 (v021), cópia hospedada pela TOTVS; sem PIX | **Média-alta** — ver aviso no topo da página |
| FEBRABAN | Manual oficial v10.11 | **Alta** |
| ERP Agrimanager | PDF do fornecedor, v3.0 de 05/08/2024 | **Alta** |
| **Credisis** | **Só o template real** — não há manual | **Parcial** — ver aviso no topo da página |

> O Itaú tem uma ressalva: o validador foi baseado na v086 (02/2024), mas o
> único manual em domínio oficial é o de out/2020.

---

## Arquivos

### Camada comum — o que todos os bancos compartilham

| Arquivo | Responde |
|---|---|
| [comum/estrutura-do-arquivo.md](comum/estrutura-do-arquivo.md) | Hierarquia dos registros; layout do header e trailer de arquivo e de lote; erros de contagem |
| [comum/segmento-a-e-b.md](comum/segmento-a-e-b.md) | TED, DOC, crédito em conta, PIX; o segmento B e seus dois significados |
| [comum/segmento-j-e-j52.md](comum/segmento-j-e-j52.md) | Boletos; código de barras de 44 posições; pagador, beneficiário e sacador avalista |
| [comum/segmento-n-e-o.md](comum/segmento-n-e-o.md) | Tributos com e sem código de barras; os oito sub-layouts N1–N8 |
| [comum/tabelas-tipos-servico-e-formas.md](comum/tabelas-tipos-servico-e-formas.md) | Tipo de serviço, tipo de operação, forma de lançamento; câmara centralizadora |
| [comum/tabelas-codigos-de-retorno.md](comum/tabelas-codigos-de-retorno.md) | Os códigos de ocorrência (G059) que o banco devolve |
| [comum/retorno-por-banco.md](comum/retorno-por-banco.md) | Onde cada banco foge da G059 — Itaú e Santander com tabela própria, `BF` invertido no Sicoob, `ZA` com dois sentidos |

### Por banco — onde cada um foge do padrão

| Arquivo | Particularidade que mais importa |
|---|---|
| [bancos/001-banco-do-brasil.md](bancos/001-banco-do-brasil.md) | Convênio dividido em BB1/BB2/BB3/BB4; FGTS pelo segmento J |
| [bancos/033-santander.md](bancos/033-santander.md) | Convênio composto com a agência dentro; PIX `45` × `47` exige segmentos diferentes |
| [bancos/097-credisis.md](bancos/097-credisis.md) | ⚠️ sem manual; FEBRABAN quase puro, versão `082` |
| [bancos/104-caixa.md](bancos/104-caixa.md) | Manual de 2018, sem PIX; convênio de 6 posições; compromisso no lote; operação + conta |
| [bancos/237-bradesco.md](bancos/237-bradesco.md) | Convênio livre; forma `99` cadastro de favorecidos; CEP de 8 posições |
| [bancos/341-itau.md](bancos/341-itau.md) | Não usa convênio; versão do layout em 015-017; FGTS pelo segmento N |
| [bancos/748-sicredi.md](bancos/748-sicredi.md) | Convênio de 4 posições; nome do arquivo é protocolo; conta Woop só por PIX |
| [bancos/756-sicoob.md](bancos/756-sicoob.md) | Convênio vem do internet banking; tipo de inscrição aceita `3` e `9` |

### ERP e projeto

| Arquivo | Responde |
|---|---|
| [erp/agrimanager-integracao-bancaria.md](erp/agrimanager-integracao-bancaria.md) | Onde se informa tipo de serviço e finalidade; gerar, excluir e importar remessa; regras do PIX; comprovantes |
| [projeto/como-o-sistema-funciona.md](projeto/como-o-sistema-funciona.md) | Formato `.srb`, tokens, trava de dados de cliente, ferramentas |

---

## Perguntas que esta base responde rápido

- "Tem código de convênio no banco X?" → o arquivo do banco
- "Em que posição fica o campo Y?" → a camada comum, depois o banco
- "Que formas de lançamento o banco X aceita?" → o arquivo do banco
- "O que significa a ocorrência AG no retorno?" → retorno por banco, depois
  tabelas de códigos
- "Por que o arquivo foi rejeitado inteiro?" → erros de contagem em
  estrutura-do-arquivo
- "Como gero a remessa no ERP?" → o arquivo do ERP

## O que ela não responde

- Taxas, tarifas e condições comerciais.
- Horário de corte e tempo de retorno de cada banco — o próprio manual do ERP
  manda **combinar isso com o banco** na homologação.
- Qualquer particularidade da **Credisis** que não esteja visível no template.
- PIX na **Caixa**: o manual disponível (2018) não traz.
- Cobrança, extrato, conciliação, débito automático e consignado: esta base
  cobre **pagamentos**.

---

## Como manter

Ao adotar um manual novo, atualizar [`docs/cnab/catalogo.js`](../cnab/catalogo.js)
e revisar o arquivo do banco aqui. A skill `auditar-cnab` compara o **código**
com o **manual**; esta base é o que se consulta para **entender** o manual.
