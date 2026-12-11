# Sicoob — código 756

**Manuais (dois):**
- *Importação CNAB 240 – Pagamentos*, **v3.3**
  (`docs/cnab/756-sicoob/sicoob-importacao-cnab240-pagamentos-v3.3.pdf`) — é o
  usado pelo validador.
- *Importação CNAB 240 – Folha*
  (`docs/cnab/756-sicoob/sicoob-importacao-cnab240-folha.pdf`) — folha de
  pagamento, layout separado.

**No projeto:** [`Validador_CNAB240_Sicoob.html`](../../../Validador_CNAB240_Sicoob.html) ·
[`Placeholders/REMESSA-SICOOB.TXT`](../../../Placeholders/REMESSA-SICOOB.TXT) ·
[`configs/sicoob.js`](../../../configs/sicoob.js)

---

## De onde vem o convênio

O manual é específico (linha 464):

> O campo "Código do Convênio no Banco" deverá ser preenchido com o código
> **disponibilizado pelo Internet Banking após adesão ao convênio CNAB 240**.

É o banco com a instrução mais direta sobre onde achar o número: o próprio
internet banking, depois que a cooperativa adere ao convênio CNAB 240. Não é
um número que o gerente informa por telefone nem que esteja na conta.

Outras duas exigências do header de arquivo (linhas 460-466):

- O **Nº da Versão do Layout do Arquivo** deve ser igual ao valor do item
  20.0 da tabela do próprio manual.
- O **Número Sequencial do Arquivo** deve ser preenchido de forma
  **crescente**.

---

## Tipo de inscrição — o domínio mais largo

| Código | Significado |
|---|---|
| `0` | Isento / Não informado |
| `1` | CPF |
| `2` | CGC / CNPJ |
| **`3`** | **PIS / PASEP** |
| **`9`** | **Outros** |

Comparando: o BB aceita só `1` e `2`; o Santander aceita `0`, `1` e `2`; o
Sicoob vai até `3` e `9`.

Duas regras ligadas a esse campo (linhas 1640-1642):

- **Obrigatório para TED** (forma de lançamento `41` ou `43`).
- Em pagamento ao **SIAPE com crédito em conta**, o CPF deve ser o do
  **1º titular**.

---

## Formas de lançamento aceitas (G029)

O manual lista explicitamente o que o Sicoob aceita (linhas 1778-1792):

| Código | Forma |
|---|---|
| `01` | Crédito em Conta Corrente |
| `05` | Crédito em Conta Poupança |
| `11` | Pagamento de Contas e Tributos com Código de Barras |
| `16` | Tributo — DARF Normal |
| `17` | Tributo — GPS |
| `18` | Tributo — DARF Simples |
| `30` | Liquidação de Títulos do Próprio Banco |
| `31` | Pagamento de Títulos de Outros Bancos |
| `41` | TED — Outra Titularidade |
| `43` | TED — Mesma Titularidade |
| `45` | PIX Transferência |
| `47` | PIX QR Code |

**O que não tem:** `03` (DOC/TED), `10` (OP à Disposição), `02` (cheque),
`20` (pagamento com autenticação), e os tributos estaduais `19`, `21`, `25`,
`26`, `27`.

Na nota de titularidade o Sicoob simplifica: onde a FEBRABAN diz *"prevalecerá
o código 03 ou 41"*, o Sicoob diz apenas **"prevalecerá o código 41"** —
coerente com não aceitar o `03`.

---

## Divergência entre o banco e o ERP: PIX

**O layout do Sicoob aceita PIX** (`45` e `47`), mas o ERP Agrimanager
**não oferece PIX para o Sicoob** — só para Itaú, Bradesco e Sicredi
(ver [`../erp/agrimanager-integracao-bancaria.md`](../erp/agrimanager-integracao-bancaria.md)).

A limitação é do ERP, não do banco. Se surgir a demanda de pagar PIX pelo
Sicoob, o caminho é o ERP, não o layout.

---

## Segmentos

Do índice do manual (linhas 376-410), o Sicoob documenta:

- **Segmento O** — convênios, tributos e impostos **com** código de barras.
- **Segmento N** — convênios, tributos e impostos **sem** código de barras,
  limitado a **DARF, DARF Simples e GPS** (linha 410).

Essa lista de três tributos bate com as formas de lançamento `16`, `17` e `18`
e é mais enxuta que a do BB (que inclui GARE SP e DARJ) e muito mais que a do
Itaú.
