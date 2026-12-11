# Sicredi — código 748

**Manual:** *Pagamento a Fornecedor – CNAB 240 FEBRABAN*, Banco Cooperativo
Sicredi S.A., **v1.4** (`docs/cnab/748-sicredi/sicredi-pagamentos-cnab240-v1.4.pdf`).
**No projeto:** [`Validador_CNAB240_Sicredi - v2 1.html`](../../../Validador_CNAB240_Sicredi%20-%20v2%201.html) ·
[`Placeholders/REMESSA-SICREDI.TXT`](../../../Placeholders/REMESSA-SICREDI.TXT) ·
[`configs/sicredi.js`](../../../configs/sicredi.js)

---

## O convênio tem 4 posições, não 20

No header de arquivo e no header de lote (linhas 321 e 400):

```
Código do Convenio no Banco   033 036  X(004)   Nota G002
Filler                        037 052  X(016)   Branco
```

O Sicredi usa só **033-036** e deixa **037-052 em branco**. É o campo de
convênio mais curto entre os bancos deste projeto — o BB usa 33-52 em quatro
pedaços, o Santander as 20 inteiras, o Itaú nenhuma.

A nota G002 é genérica: *"Código adotado pelo banco para identificar o
contrato entre este Sicredi e Empresa."*

### Um convênio por tipo de serviço

O manual do ERP Agrimanager registra que o Sicredi é o caso típico de
**convênios diferentes por tipo de serviço** — um para Pagamento de
Fornecedores e outro para Pagamento de Salários. Por isso a tela de geração
da remessa tem o filtro **Convênio**
(ver [`../erp/agrimanager-integracao-bancaria.md`](../erp/agrimanager-integracao-bancaria.md)).

---

## O nome do arquivo faz parte do protocolo

O Sicredi define a nomenclatura do arquivo, e ela **muda conforme o convênio
tenha 3 ou 4 dígitos** (linhas 245-290):

**Convênio de 3 dígitos — `CCCDDMSS.REM`**

| Parte | Significado |
|---|---|
| `CCC` | código do convênio |
| `DD` | dia da geração |
| `M` | **mês em um caractere**: janeiro=`1` … setembro=`9`, outubro=`O`, novembro=`N`, dezembro=`D` |
| `SS` | sequência no dia: `00` no 1º arquivo, `01` no 2º, e assim por diante |

**Convênio de 4 dígitos — `CCCCDDSS.REM`** (sem o mês)

**Retorno — `CCCDDMMhhmm.RET`**: convênio, dia, mês em dois dígitos, hora e
minuto.

> **Atenção ao outubro.** O mês de um caractere usa **letras** para os três
> últimos meses: `O`, `N`, `D`. Um gerador que faça `mês % 10` produz nome
> errado de outubro a dezembro.

> O manual do ERP recomenda **não renomear** o arquivo gerado, porque o nome é
> o filtro usado para excluir a remessa depois. No Sicredi há um motivo a mais:
> o nome é parte do protocolo de entrega.

---

## Combinações aceitas (tipo de serviço × forma de lançamento)

Linhas 170-230 do manual:

| Tipo de serviço | Forma de lançamento | Segmento obrigatório |
|---|---|---|
| **`03`** Boleto Eletrônico | `30` Liquidação de Títulos do Próprio Banco | **J / J-52** |
| | `31` Pagamento de Títulos de Outros Bancos | **J / J-52** |
| **`20`** Pagamento Fornecedor | `01` Crédito em Conta-Corrente | **A / B** |
| | `10` Ordem de Pagamento (OP) | **A / B** |
| | `41` TED – Transferência entre Clientes | **A / B** |
| | `45` PIX – Transferência | **A / B** |
| **`22`** Pagamento de Contas, Tributos e Impostos | `11` Contas e Tributos com Código de Barras | **O** |
| | `16` Tributo DARF Normal | **N** |
| | `17` Tributo GPS | **N** |
| | `18` Tributo DARF Simples | **N** |
| **`03`** Pagamento PIX QR CODE | `47` PIX QR CODE | **J / J-52** |

> **Ressalva de leitura.** Na coluna de segmentos das formas `16`, `17` e `18`
> a extração do PDF mostra `N`, `N2` e `N3`, sem deixar claro qual sub-layout
> corresponde a qual tributo. O mapeamento canônico da FEBRABAN é **N1 = GPS,
> N2 = DARF, N3 = DARF Simples** — mas o PDF original precisa ser conferido
> antes de cravar essa associação para o Sicredi.

Repare que o Sicredi usa **`41` para TED entre clientes** e **não oferece
`43`** (mesma titularidade) nem `03` (DOC/TED). Cada banco recorta essa
tabela de um jeito.

---

## Duas armadilhas que o manual avisa

**1. O tipo de serviço volta diferente no retorno.**

> No arquivo de retorno o Tipo de Serviço `03` (Cobrança) retornará tipo de
> serviço `01`.

Quem conciliar remessa × retorno comparando o tipo de serviço vai acusar
divergência em todo lote de boleto. Não é erro.

**2. Crédito em conta corrente só aceita conta de 6 dígitos.**

> Na modalidade Crédito em Conta-Corrente (`20`+`01`), só é permitido conta do
> Sicredi, que é composta sempre por **6 dígitos**. Contas do Sicredi com mais
> de 6 dígitos, como **Conta Woop ou Plataforma**, devem ser pagas **via PIX**.

Ou seja: conta Woop em lote de crédito em conta é rejeição certa. O caminho é
forma `45` (PIX Transferência).

---

## PIX

O Sicredi é um dos três bancos com PIX habilitado no ERP Agrimanager, junto
com Itaú e Bradesco. Suporta as duas formas:

- **`45` PIX Transferência** → segmentos A / B
- **`47` PIX QR Code** → segmentos J / J-52
