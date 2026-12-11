# Tabelas: tipo de serviço, tipo de operação e forma de lançamento

Os três códigos do **header de lote** que decidem o que o banco vai fazer com
o lote inteiro. Errar qualquer um deles rejeita o lote, não o título.

**Fonte:** *Padrão FEBRABAN 240 Posições* v10.11 de 31/07/2023, descrições de
campo G025, G028 e G029 (linhas 8233-8375 do `.txt`).

> **O que cada banco homologou é um subconjunto disto.** A tabela abaixo é o
> domínio completo da FEBRABAN. As combinações efetivamente aceitas por cada
> banco no ERP estão em [`../../../configs/servicos.js`](../../../configs/servicos.js)
> e no quadro "Tipos de serviço e finalidades" de cada validador.

---

## Tipo de Serviço — posições 10-11 do header de lote (G025)

| Código | Serviço |
|---|---|
| `01` | Cobrança |
| `03` | Boleto de Pagamento Eletrônico |
| `04` | Conciliação Bancária |
| `05` | Débitos |
| `06` | Custódia de Cheques |
| `07` | Gestão de Caixa |
| `08` | Consulta/Informação Margem |
| `09` | Averbação da Consignação/Retenção |
| `10` | Pagamento Dividendos |
| `11` | Manutenção da Consignação |
| `12` | Consignação de Parcelas |
| `13` | Glosa da Consignação (INSS) |
| `14` | Consulta de Tributos a pagar |
| **`20`** | **Pagamento Fornecedor** |
| **`22`** | **Pagamento de Contas, Tributos e Impostos** |
| `23` | Interoperabilidade entre Contas de Instituições de Pagamentos |
| `25` | Compror |
| `26` | Compror Rotativo |
| `29` | Alegação do Pagador |
| **`30`** | **Pagamento Salários** |
| `32` | Pagamento de honorários |
| `33` | Pagamento de bolsa auxílio |
| `34` | Pagamento de prebenda (remuneração a padres e sacerdotes) |
| `40` | Vendor |
| `41` | Vendor a Termo |
| `50` | Pagamento Sinistros Segurados |
| `60` | Pagamento Despesas Viajante em Trânsito |
| `70` | Pagamento Autorizado |
| `75` | Pagamento Credenciados |
| `77` | Pagamento de Remuneração |
| `80` | Pagamento Representantes / Vendedores Autorizados |
| `90` | Pagamento Benefícios |
| **`98`** | **Pagamentos Diversos** |

Em negrito, os que aparecem no dia a dia deste projeto.

> Com o código `23` (interoperabilidade entre instituições de pagamento) passa
> a ser **obrigatório** preencher o campo 18.3C – Número da Conta de Pagamento
> Creditada, no segmento C.

---

## Tipo de Operação — posição 9 do header de lote (G028)

| Código | Operação |
|---|---|
| `C` | Lançamento a Crédito |
| `D` | Lançamento a Débito |
| `E` | Extrato para Conciliação |
| `G` | Extrato para Gestão de Caixa |
| `I` | Informações de Títulos Capturados do Próprio Banco |
| `R` | Arquivo Remessa |
| `T` | Arquivo Retorno |

Em remessa de pagamentos é sempre **`C`**.

> **Atenção à numeração do manual.** Na diagramação do PDF, a marca lateral
> `G029` aparece ao lado do domínio `C/D/E/...`, que na verdade é o **G028
> (Tipo de Operação)**. A tabela de layout do header de lote confirma:
> 04.1 Tipo da Operação → `*G028`, 06.1 Forma de Lançamento → `*G029`.

---

## Forma de Lançamento — posições 12-13 do header de lote (G029)

| Código | Forma |
|---|---|
| **`01`** | **Crédito em Conta Corrente/Salário** |
| `02` | Cheque Pagamento / Administrativo |
| **`03`** | **DOC/TED** |
| `04` | Cartão Salário (só com tipo de serviço `30`) |
| `05` | Crédito em Conta Poupança |
| `10` | OP à Disposição |
| **`11`** | **Pagamento de Contas e Tributos com Código de Barras** |
| `16` | Tributo — DARF Normal |
| `17` | Tributo — GPS |
| `18` | Tributo — DARF Simples |
| `19` | Tributo — IPTU (prefeituras) |
| `20` | Pagamento com Autenticação |
| `21` | Tributo — DARJ |
| `22` | Tributo — GARE-SP ICMS |
| `23` | Tributo — GARE-SP DR |
| `24` | Tributo — GARE-SP ITCMD |
| `25` | Tributo — IPVA |
| `26` | Tributo — Licenciamento |
| `27` | Tributo — DPVAT |
| `30` | Liquidação de Títulos do Próprio Banco |
| `31` | Pagamento de Títulos de Outros Bancos |
| `40` | Extrato de Conta Corrente |
| **`41`** | **TED — Outra Titularidade** |
| **`43`** | **TED — Mesma Titularidade** |
| `44` | TED para Transferência de Conta Investimento |
| **`45`** | **PIX Transferência** |
| `47` | PIX QR-CODE |
| `50` | Débito em Conta Corrente |
| `70` | Extrato para Gestão de Caixa |
| `71` | Depósito Judicial em Conta Corrente |
| `72` | Depósito Judicial em Poupança |
| `73` | Extrato de Conta Investimento |
| `80` | Pagamento de tributos municipais ISS – LCP 157 – próprio banco |
| `81` | Pagamento de tributos municipais ISS – LCP 157 – outros bancos |

---

## Notas do manual que evitam rejeição

**Câmara centralizadora depende da forma de lançamento.** O manual fixa a
correspondência (nota 2 de G029):

| Forma de lançamento | Código da Câmara Centralizadora (seg. A, 18-20) |
|---|---|
| `03` — DOC/TED | `018` ou `700` |
| `41` / `43` — TED | `018` |

**Titularidade.** Para as formas `03`, `41` e `43`, a titularidade também pode
ser identificada pelo tipo de inscrição do favorecido no segmento B, a
critério de cada banco; nesse caso **prevalece o código `03` ou `41`**.

**FGTS em convênios específicos da Caixa.** Na forma `11` (contas e tributos
com código de barras), se o FGTS pertencer aos convênios `0181` (recolhimento
recursal/filantrópico) ou `0182` (parcelamento sem multa), é **obrigatório**
preencher as informações complementares de tributo no **segmento W**.

**O campo não é usado pela Cobrança** — forma de lançamento só vale para
pagamentos.

---

## A regra prática

Um lote = **um** tipo de serviço + **uma** forma de lançamento. Pagar
fornecedores por TED e boletos no mesmo arquivo são **dois lotes**. O ERP
monta isso sozinho quando o tipo de serviço e a finalidade de cada título
estão corretos — é exatamente o que o filtro *"Visualizar títulos na estrutura
selecionada"* separa entre prontos e em desacordo
(ver [`../erp/agrimanager-integracao-bancaria.md`](../erp/agrimanager-integracao-bancaria.md)).
