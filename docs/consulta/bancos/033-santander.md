# Santander — código 033

**Manual:** *Pagamento a Fornecedores – Manual de Troca de Arquivos – Layout
CNAB 240 (YLEC_2403)*, **V11.7** (06/2026)
(`docs/cnab/033-santander/santander-pagamento-fornecedores-cnab240-v11.7.pdf`).
**No projeto:** [`Validador_CNAB240_Santander.html`](../../../Validador_CNAB240_Santander.html) ·
[`Placeholders/REMESSA-SANTANDER.TXT`](../../../Placeholders/REMESSA-SANTANDER.TXT) ·
[`configs/santander.js`](../../../configs/santander.js)

Números de linha referem o `.txt` extraído.

---

## O convênio (33-52) é composto — e embute a agência

Nota **G009** (linhas 2520-2527):

> Código adotado pelo Banco para identificar o Contrato entre este e a Empresa
> Cliente.
> `BBBBAAAACCCCCCCCCCCC`

| Pedaço | Posições | Conteúdo |
|---|---|---|
| `BBBB` | 33-36 | número do banco, `033` |
| `AAAA` | 37-40 | código da agência, **sem DV** |
| `CCCCCCCCCCCC` | 41-52 | número do convênio, 12 posições, **zeros à esquerda** |

**O Santander é o único banco deste projeto que embute a agência dentro do
convênio.** O BB usa 33-41 + `0126`; os demais tratam as 20 posições como
texto livre.

> **Incerteza honesta:** a G009 escreve `BBBB = Número do Banco "033"` — três
> dígitos para um campo de quatro. A leitura coerente com o resto do layout
> (tudo numérico com zeros à esquerda) é `0033`, mas o manual não soletra.
> Uma remessa Santander real já aceita resolve em um olhar.

Exemplo coerente com a regra: `0033` + `0001` + `000000001234` =
`00330001000000001234` (20 posições).

---

## Header de arquivo, campo a campo

Reconstruído da tabela do manual (linhas 404-440 — as colunas saem
dessincronizadas na extração, mas realinham pela sequência de posições):

| Campo | Posições | Formato | Conteúdo |
|---|---|---|---|
| Código do Banco | 1-3 | 9(003) | `033` |
| Lote de Serviço | 4-7 | 9(004) | `0000` |
| Tipo de Registro | 8 | 9(001) | `0` |
| Filler | 9-17 | X(009) | brancos |
| Tipo de Inscrição da Empresa | 18 | 9(001) | nota G023 |
| Número de Inscrição da Empresa | 19-32 | X(014) | CNPJ/CPF, nota G042 |
| **Código do Convênio no Banco** | 33-52 | X(020) | nota G009 |
| Agência Mantenedora da Conta | 53-57 | 9(005) | nota G003 |
| DV da Agência | 58 | X(001) | opcional |
| Número da Conta Corrente | 59-70 | 9(012) | nota G003 |
| DV da Conta | 71 | X(001) | nota G003 |
| DV Agência/Conta | 72 | 9(001) | branco |
| Nome da Empresa | 73-102 | X(030) | obrigatório |
| Nome do Banco | 103-132 | X(030) | `BANCO SANTANDER` |
| Filler | 133-142 | X(010) | brancos |
| Código Remessa/Retorno | 143 | 9(001) | `1` remessa / `2` retorno |
| Data da Geração | 144-151 | 9(008) | DDMMAAAA |
| Hora da Geração | 152-157 | 9(006) | HHMMSS |
| Número Sequencial do Arquivo | 158-163 | 9(006) | nota G010 |
| Nº da Versão do Layout | 164-166 | 9(003) | `060` |
| Densidade de Gravação | 167-171 | 9(005) | opcional |
| Uso Reservado do Banco | 172-191 | X(020) | brancos |
| Uso Reservado da Empresa | 192-211 | X(020) | opcional |
| Filler | 212-230 | X(019) | brancos |
| Ocorrências para o Retorno | 231-240 | X(010) | nota G007 |

> Diferença benigna no template: ele trata **212-240** como um bloco único em
> branco, sem separar as ocorrências (231-240). Em remessa esse campo vai
> vazio de qualquer forma, então não afeta o arquivo gerado.

---

## Tipo de inscrição aceita três valores

Nota **G023** (linhas 2729-2740):

| Código | Significado |
|---|---|
| `0` | **Isento / Não informado** |
| `1` | CPF |
| `2` | CNPJ |

O `0` é uma diferença em relação ao BB, que só aceita `1` e `2`.

Quando o preenchimento é **obrigatório**:

- na forma de lançamento **`03` (TED)**;
- quando o convênio tem **crítica de titularidade com rejeição** para crédito
  em conta corrente e conta poupança.

---

## Formas de lançamento (nota G002, linhas 2423-2446)

| Código | Forma |
|---|---|
| `01` | Crédito em Conta Corrente |
| **`03`** | **Transferências para outros bancos (TED CIP e TED STR)** |
| `05` | Crédito em Conta Poupança |
| `10` | Ordem de Pagamento / Recibo |
| `11` | Pagamento de Contas e Tributos com Código de Barras |
| `16` | DARF Normal — sem código de barras |
| `17` | GPS — sem código de barras |
| `20` | Caixa "Autenticação" |
| `25` | IPVA SP, RS, PR e MG — pagamento com RENAVAM |
| `26` | Licenciamento SP, RS, PR e MG — pagamento com RENAVAM |
| `27` | DPVAT SP, RS, PR e MG — pagamento com RENAVAM |
| `30` | Liquidação de títulos em carteira de cobrança do próprio Santander |
| `31` | Liquidação de títulos de outros bancos |
| `35` | Ordem de Crédito por Teleprocessamento (OCT) |
| `45` | PIX Transferência / QR Code Estático |
| `47` | PIX QR Code — Estático e Dinâmico |

> **O Santander não usa `41` nem `43`.** Onde o BB separa TED por titularidade,
> o Santander manda tudo em `03`. Reaproveitar a configuração de um banco no
> outro quebra aqui.

### As duas formas de PIX exigem segmentos diferentes

| Forma | Segmentos **obrigatórios** | Segmentos **proibidos** |
|---|---|---|
| `45` — PIX Transferência / QR Estático | **A e B** (e **C** em caso de conta pagamento) | **J e J-52 (Pix)** |
| `47` — PIX QR Code Estático e Dinâmico | **J e J-52 (Pix)** | **B** |

Mandar o segmento errado rejeita o lote. É a regra mais fácil de errar no
Santander.

### IPVA, Licenciamento e DPVAT só em quatro estados

As formas `25`, `26` e `27` valem para **SP, RS, PR e MG**, e o pagamento é
feito **pelo RENAVAM**, não por código de barras.

---

## Tipos de serviço (nota G015, linhas 2612-2626)

`03` Bloqueto Eletrônico · `10` Pagamento Dividendos · `14` Consulta de
Tributos a Pagar DETRAN (SP, RS, PR, MG) com RENAVAM · **`20` Pagamento
Fornecedor** · `22` Pagamento de Contas, Tributos e Impostos · `23`
Interoperabilidade entre Contas de Instituições de Pagamentos · `29` Alegação
do Sacado · `50` Pagamento Sinistros Segurados · `60` Pagamento Despesas
Viajante em Trânsito · `70` Pagamento Autorizado · `75` Pagamento Credenciados
· `80` Pagamento Representantes/Vendedores Autorizados · `90` Pagamento
Benefícios · **`98` Pagamentos Diversos**

> **Não há `30` (Pagamento Salários)** nesta lista — o manual é o de *Pagamento
> a Fornecedores*. Folha tem manual próprio no Santander.

### Quando o tipo de serviço é ignorado

Depende de como o convênio está parametrizado quanto à **consolidação de
débito** (linhas 2628-2634):

| Parametrização do convênio | Efeito |
|---|---|
| Consolida por total / por seu número / por tipo de pagamento e tipo de serviço | O débito usa a **mesma literal do tipo de serviço** indicado no lote |
| Não consolida / consolida por tipo de pagamento | O tipo de serviço é **ignorado**; os débitos usam históricos fixos |

---

## Número sequencial do arquivo tem armadilha de teste

Nota **G010** (linhas 2531-2538): se a funcionalidade *"Sequencial para
Teste"* estiver contratada, é preciso **enviar numeração a partir de 11** —
**entre 1 e 10 a remessa é processada em teste**, não em produção.

---

## Pendências abertas neste projeto

1. **O Preenchedor está frouxo no convênio.** O
   [`configs/santander.js`](../../../configs/santander.js) define o campo como
   `charset alnum, min 1` com a observação *"Alfanumérico, 1 a 20
   caracteres"* — sem a composição. Quem digitar só o número do convênio gera
   arquivo errado nas **4 ocorrências** do token, porque o template completa
   com espaços à direita (`D| |`).
2. **O exemplo no validador está errado.** Em
   [`Validador_CNAB240_Santander.html:191`](../../../Validador_CNAB240_Santander.html)
   a dica mostra `0330001000000001234567` — **22 caracteres** num campo de 20,
   e começando por `0330` em vez de `0033`.
