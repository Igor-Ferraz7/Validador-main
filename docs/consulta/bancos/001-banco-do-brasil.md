# Banco do Brasil — código 001

**Manual:** *Arquivo de Pagamentos – Particularidades BB CNAB240*, jun/2026
(`docs/cnab/001-banco-do-brasil/bb-pagamentos-particularidades-cnab240-2026-06.pdf`).
**No projeto:** [`Validador_CNAB240_BancoDoBrasil.html`](../../../Validador_CNAB240_BancoDoBrasil.html) ·
[`Placeholders/REMESSA-BB.srb`](../../../Placeholders/REMESSA-BB.srb) ·
[`configs/bb.js`](../../../configs/bb.js)

Números de linha referem o `.txt` extraído.

---

## O convênio (33-52) — dividido em quatro

Onde a FEBRABAN reserva 20 posições genéricas, o BB subdivide (linhas 199-204
e 263-266):

| Pedaço | Posições | Tam. | Formato | Conteúdo |
|---|---|---|---|---|
| **BB1** | 33-41 | 9 | Num | **Nº do Convênio** — convênio de pagamento, com zeros à esquerda |
| **BB2** | 42-45 | 4 | Num | `0126`, fixo |
| **BB3** | 46-50 | 5 | Alfa | brancos (uso reservado do banco) |
| **BB4** | 51-52 | 2 | Alfa | `TS` em arquivo de teste; **brancos em produção** |

### O convênio não é dado da conta

O BB1 é o **convênio de pagamento**: um número que o BB emite quando a empresa
contrata Pagamento a Fornecedores ou Salários. Não está no extrato nem na
ficha de abertura da conta — quem procurar junto de agência e conta não acha.
Vale igual para **PF e PJ**: o campo não tem condição de CPF/CNPJ.

É **obrigatório**: 9 posições numéricas, e zeros não servem de preenchimento.

### No projeto

O token `<Convenio_InsertIA>` aparece em **5 dos 6 headers** do template
(linhas 22, 55, 88, 121, 154), sempre seguido do `0126` fixo. No bloco de
tributos `HELOTN` (linha 188) o convênio está com `FIXO=N`, ou seja, quem
preenche é o motor — inconsistência já anotada para o desenvolvimento.

O validador exige **9 dígitos não zerados** e `0126` em 42-45.

---

## Tipo e número de inscrição

| Campo | Posições | Regra |
|---|---|---|
| Tipo de Inscrição | 18 | `1` = CPF, `2` = CNPJ |
| Número de Inscrição | 19-32 | **CPF:** à direita com **zeros** à esquerda. **CNPJ:** à direita com **brancos** à esquerda |

> **Pegadinha do retorno.** O manual avisa (linha 83): *"o arquivo retorno
> apresenta somente o Tipo de Inscrição da Empresa = 2, independentemente se
> informado '1' ou '2'"*. Uma remessa de PF (tipo `1`) volta com tipo `2`.
> Não é erro. Quem comparar remessa × retorno vai acusar divergência em toda
> remessa de pessoa física.

---

## Formas de lançamento aceitas

Lote de transferências (linhas 243-252):

| Código | Forma | Exige câmara? |
|---|---|---|
| `01` | Conta Corrente | — |
| `03` | DOC/TED | **sim** |
| `05` | Poupança | — |
| `41` | TED Outra Titularidade | **sim** |
| `43` | TED Mesma Titularidade | **sim** |
| `45` | PIX Transferência | — |
| `47` | PIX QR-Code | — |

Lote de boletos (linhas 384-391):

| Código | Forma |
|---|---|
| `30` | Boleto BB |
| `31` | Boleto Outros Bancos |
| `47` | FGTS Digital QR Code Dinâmico |

Tipos de serviço vistos nos headers de lote: `30` (Pagamento de Salário) e
`98` (Pagamentos Diversos).

> As formas marcadas com asterisco no manual (`03`, `41`, `43`) exigem
> **complementar o Código da Câmara de Compensação, posições 18-20 do
> segmento A**. Sem isso o lote volta com `AK`.

---

## Segmentos suportados

Do índice do manual (linhas 26-55):

| Segmento | Variantes |
|---|---|
| A | padrão, **Depósito Judicial**, **PIX Transferência** |
| B | padrão, **PIX Transferência** |
| C | — |
| J | padrão, **FGTS Digital** |
| J-52 | padrão, **FGTS Digital** |
| N | N1 GPS, N2 DARF, N3 DARF Simples, N4 GARE SP, **N8 DARJ** |
| O | — |
| W | W, W1 |
| Z | — |

### FGTS no BB é diferente do Itaú

O BB paga FGTS pelo **segmento J / J-52 (FGTS Digital)**, com forma de
lançamento `47` (QR Code dinâmico). O Itaú paga pelo **segmento N**, com o
código de barras dentro. Mesmo tributo, caminhos opostos — ver
[`341-itau.md`](341-itau.md).

### Segmento N: o BB não tem todos

O BB implementa **N1, N2, N3, N4 e N8**. Não tem N5 (IPVA), N6 (DPVAT) nem N7
(Licenciamento). Isso bate com o que o ERP Agrimanager oferece para o BB:
DARF Normal, DARF Simples, GPS e GARE SP. O **DARJ (N8)** existe no manual mas
não é oferecido pelo ERP.

---

## Detalhes que o BB não critica

- **Nº da versão do layout do lote (14-16):** *"Campo não criticado pelo
  sistema do Banco do Brasil. Informar número da versão do leiaute do arquivo
  que foi usado para formatação dos campos."* (linhas 189, 253)
- **Dígito da agência:** em caso de dígito `X`, informar **maiúsculo**
  (linha 109).

---

## Pendências anotadas neste projeto

- `HELOTN` (template, linhas 186-196): todos os campos de identificação estão
  com `FIXO=N` (motor), enquanto os outros cinco headers usam tokens.
- `HELOA` / `HELOJ`: agência e conta são preenchidas pelo motor, mas os DVs
  vêm de token.

Ambas são decisões de desenvolvimento, mantidas como estão a pedido.
