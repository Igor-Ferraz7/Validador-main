# Itaú (SISPAG) — código 341

**Manual:** *SISPAG CNAB 240*, outubro/2020
(`docs/cnab/341-itau/itau-sispag-cnab240-2020-10.pdf`).
**No projeto:** [`Validador_CNAB240_Itau.html`](../../../Validador_CNAB240_Itau.html) ·
[`Placeholders/REMESSA-ITAU.srb`](../../../Placeholders/REMESSA-ITAU.srb) ·
[`configs/itau.js`](../../../configs/itau.js)

> **Lacuna conhecida.** O validador foi baseado na **v086 (02/2024)**, mas o
> único SISPAG em domínio oficial é o de **out/2020**. Tudo abaixo vem do
> manual de 2020. Se aparecer o PDF da v086 fornecido pelo banco, vale
> recadastrar no [`docs/cnab/catalogo.js`](../../../docs/cnab/catalogo.js) e
> reauditar.

---

## O Itaú não usa convênio

Procurar "convênio" no manual do SISPAG não retorna **nenhuma** ocorrência.
As posições 33-52 do header de arquivo — onde a FEBRABAN põe o Código do
Convênio no Banco — são simplesmente **brancos** no Itaú:

```
BRANCOS   COMPLEMENTO DE REGISTRO   033 052  X(20)
```

O template reflete isso: `|HA|S|33|52|D| |0|0|Convenio|S||` — token nenhum,
valor vazio.

Quem identifica a empresa é o trio **agência (053-057) + conta (059-070) +
DAC (072)**, que o manual chama de "agência debitada", "C/C debitada" e "DAC
da agência/conta debitada".

---

## Header de arquivo — quatro divergências do padrão FEBRABAN

| Posições | FEBRABAN | **Itaú** |
|---|---|---|
| 009-017 | brancos (9) | **009-014 brancos (6)** |
| 015-017 | *(parte dos brancos)* | **Nº da versão do layout do arquivo = `080`** |
| 033-052 | Código do Convênio no Banco | **brancos** |
| 071 / 072 | DV conta / DV ag-conta | **071 branco**; só o **DAC em 072** |
| 158-163 | NSA (6 posições) | **158-166 — NSA com 9 posições** |
| 164-166 | versão do layout = `103` | *(absorvido no NSA)* |
| 172-240 | reservado banco / empresa / CNAB | **tudo brancos** |

A versão do layout sai do fim do registro e vai para o **começo** (015-017), e
o valor é `080`, não `103`. É a divergência mais fácil de passar batida
quando se adapta um gerador de outro banco.

Layout completo (manual, linhas 363-390), conferido contra
[`REMESSA-ITAU.srb`](../../../Placeholders/REMESSA-ITAU.srb):

| Campo | Posições | Picture | Conteúdo |
|---|---|---|---|
| Código do banco | 001-003 | 9(03) | `341` |
| Lote de serviço | 004-007 | 9(04) | `0000` |
| Tipo de registro | 008 | 9(01) | `0` |
| Brancos | 009-014 | X(06) | |
| **Versão do layout do arquivo** | 015-017 | 9(03) | `080` |
| Tipo de inscrição da empresa | 018 | 9(01) | `1`=CPF, `2`=CNPJ |
| CNPJ da empresa debitada | 019-032 | 9(14) | |
| Brancos | 033-052 | X(20) | |
| Agência debitada | 053-057 | 9(05) | |
| Brancos | 058 | X(01) | |
| Conta corrente debitada | 059-070 | 9(12) | |
| Brancos | 071 | X(01) | |
| **DAC da agência/conta debitada** | 072 | 9(01) | |
| Nome da empresa | 073-102 | X(30) | |
| Nome do banco | 103-132 | X(30) | `BANCO ITAU S/A` |
| Brancos | 133-142 | X(10) | |
| Código remessa/retorno | 143 | 9(01) | `1`=remessa, `2`=retorno |
| Data de geração | 144-151 | 9(08) | DDMMAAAA |
| Hora de geração | 152-157 | 9(06) | HHMMSS |
| **Nº sequencial do arquivo** | 158-166 | 9(09) | |
| Densidade de gravação | 167-171 | 9(05) | |
| Brancos | 172-240 | X(69) | |

---

## Header de lote — nomes e valores próprios

O Itaú rebatiza os campos: **"tipo de pagamento"** no lugar de tipo de
serviço, **"forma de pagamento"** no lugar de forma de lançamento.

| Campo | Posições | Conteúdo |
|---|---|---|
| Código do banco | 001-003 | `341` |
| Lote | 004-007 | |
| Tipo de registro | 008 | `1` |
| Tipo da operação | 009 | `C` = crédito |
| **Tipo de pagamento** | 010-011 | `20` Fornecedores, `30` Salários |
| **Forma de pagamento** | 012-013 | ver abaixo |
| **Versão do layout do lote** | 014-016 | **`040`** — a FEBRABAN usa `046` |
| Brancos | 017 | |
| Tipo de inscrição | 018 | `1`=CPF, `2`=CNPJ |
| Número de inscrição | 019-032 | |
| **Identificação do lançamento no extrato do favorecido** | 033-036 | onde a FEBRABAN põe o convênio |

Formas de pagamento citadas no manual: `01` Crédito em Conta Corrente no
Itaú · `03` DOC C · `41` TED – Outro Titular · `60` Cartão Salário.

---

## O que aparece no extrato do favorecido

Com **tipo de pagamento `20` + forma `01`** (crédito em conta no Itaú), o
extrato do favorecido mostra a literal fixa `SISPAG ` seguida do complemento
informado nas **posições 178-192 do segmento A**. Se o complemento vier em
branco, o Itaú usa `SISPAG ` + o **nome da empresa pagadora**.

Para **histórico variável** em folha (tipo `30` + forma `01` ou `60`), o
manual manda informar `1707` nas **posições 33-36 do header de lote** e um
código de tabela nas **posições 178-181 do segmento A**.

---

## Finalidades de TED com regra própria

| Finalidade (seg. A, 220-224) | Regra |
|---|---|
| `00100` — Depósito Judicial | Com tipo `20` + forma `41`, o campo *Finalidade Detalhe / Histórico Variável* passa a ser obrigatório e deve trazer o **CIT** (Código Identificador da Transação) |
| `00016` — Conta Investimento | Usar para transferência destinada a conta investimento |

---

## FGTS: o Itaú é a exceção

Regra verificada em três pontos do manual (linhas 1452-1454, 1611-1612,
1618):

- **Não é possível pagar FGTS-GRF/GRRF/GRDE *sem* código de barras por
  arquivo.**
- Mesmo com código de barras, o FGTS **não vai no segmento O** — o manual diz
  que o O "não se aplica" e manda usar o **segmento N**.
- O segmento N do Itaú se chama *"Pagamento de Tributos sem código de barras
  **e FGTS-GRF/GRRF/GRDE com código de barras**"*, e existe um **segmento B
  opcional** com informações complementares para esse caso.

**No BB é o oposto:** FGTS vai pelo segmento **J / J-52 (FGTS Digital)**, com
forma de lançamento `47`. Ver [`001-banco-do-brasil.md`](001-banco-do-brasil.md).

---

## Tributos oferecidos pelo ERP

O Itaú é o banco com a lista mais larga de tributos sem código de barras no
ERP Agrimanager: **DARF Normal, DARF Simples, GPS, IPVA, DPVAT, GARE SP e
FGTS** — contra apenas quatro no BB.

É também o único banco em que o ERP aceita o tipo de serviço **`98` —
Pagamentos Diversos** na finalidade PIX Transferência; nos demais só o `20`
(ver [`../erp/agrimanager-integracao-bancaria.md`](../erp/agrimanager-integracao-bancaria.md)).
