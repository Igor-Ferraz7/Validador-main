# Segmentos A e B — transferências e créditos em conta

Usados para crédito em conta, TED, DOC, transferência entre contas e PIX.
O **A** carrega o pagamento; o **B** é o complemento obrigatório que o
acompanha.

**Fonte:** *Padrão FEBRABAN 240 Posições* v10.11 de 31/07/2023, registros
detalhe Segmento A (linhas 1001-1079 do `.txt`) e Segmento B (linhas
1080-1124), mais as descrições de campo G100 e G101 (linhas 9436-9485).

---

## Segmento A (obrigatório — remessa e retorno)

| Nº | Campo | Posições | Tam. | Formato |
|---|---|---|---|---|
| 01.3A | Código do Banco na Compensação | 1-3 | 3 | Num |
| 02.3A | Lote de Serviço | 4-7 | 4 | Num |
| 03.3A | Tipo de Registro | 8 | 1 | Num (`3`) |
| 04.3A | Nº Sequencial do Registro no Lote | 9-13 | 5 | Num |
| 05.3A | Código de Segmento | 14 | 1 | Alfa (`A`) |
| 06.3A | Tipo de Movimento | 15 | 1 | Num |
| 07.3A | Código da Instrução p/ Movimento | 16-17 | 2 | Num |
| 08.3A | **Código da Câmara Centralizadora** | 18-20 | 3 | Num |
| 09.3A | Código do Banco do Favorecido | 21-23 | 3 | Num |
| 10.3A | Agência Mantenedora da Conta do Favorecido | 24-28 | 5 | Num |
| 11.3A | Dígito Verificador da Agência | 29 | 1 | Alfa |
| 12.3A | Número da Conta Corrente | 30-41 | 12 | Num |
| 13.3A | Dígito Verificador da Conta | 42 | 1 | Alfa |
| 14.3A | Dígito Verificador da Ag/Conta | 43 | 1 | Alfa |
| 15.3A | Nome do Favorecido | 44-73 | 30 | Alfa |
| 16.3A | Nº do Documento Atribuído pela Empresa (*seu número*) | 74-93 | 20 | Alfa |
| 17.3A | Data do Pagamento | 94-101 | 8 | Num (DDMMAAAA) |
| 18.3A | Tipo da Moeda | 102-104 | 3 | Alfa |
| 19.3A | Quantidade da Moeda | 105-119 | 15 | Num (10,5) |
| 20.3A | **Valor do Pagamento** | 120-134 | 15 | Num (13,2) |
| 21.3A | Nº do Documento Atribuído pelo Banco (*nosso número*) | 135-154 | 20 | Alfa |
| 22.3A | Data Real da Efetivação do Pagamento | 155-162 | 8 | Num |
| 23.3A | Valor Real da Efetivação do Pagamento | 163-177 | 15 | Num (13,2) |
| 24.3A | Outras Informações (*informação 2*) | 178-217 | 40 | Alfa |
| 25.3A | Complemento do Tipo de Serviço | 218-219 | 2 | Alfa |
| 26.3A | **Código de Finalidade da TED** | 220-224 | 5 | Alfa |
| 27.3A | Complemento de Finalidade do Pagamento | 225-226 | 2 | Alfa |
| 28.3A | Uso Exclusivo FEBRABAN/CNAB | 227-229 | 3 | Alfa (brancos) |
| 29.3A | Aviso ao Favorecido | 230 | 1 | Num |
| 29.3A | Códigos das Ocorrências p/ Retorno | 231-240 | 10 | Alfa |

> A numeração `29.3A` aparece **duas vezes** no manual (aviso ao favorecido e
> ocorrências). Não é erro de leitura: é assim no original.

### Campos que mais causam rejeição

- **18-20 Câmara Centralizadora** depende da forma de lançamento. Valores
  usuais: `018` (STR/CIP, para TED), `009` (SPI, para PIX), `000` (crédito em
  conta no próprio banco). Cada banco publica a sua tabela — confira em
  [`../bancos/`](../bancos/).
- **220-224 Finalidade da TED** só se aplica quando a forma de lançamento é
  TED. Ver [tabelas-tipos-servico-e-formas.md](tabelas-tipos-servico-e-formas.md).
- **178-217 Outras Informações** tem formatação definida em G031 e é onde se
  identifica depósito judicial, pagamento de salários de servidores pelo SIAPE
  ou PIX (linha 1034 do manual).

---

## Segmento B (obrigatório — remessa e retorno)

O B é o mesmo registro com **dois significados diferentes**, conforme a forma
de lançamento do lote.

| Nº | Campo | Posições | Tam. | Formato |
|---|---|---|---|---|
| 01.3B | Código do Banco na Compensação | 1-3 | 3 | Num |
| 02.3B | Lote de Serviço | 4-7 | 4 | Num |
| 03.3B | Tipo de Registro | 8 | 1 | Num (`3`) |
| 04.3B | Nº Sequencial do Registro no Lote | 9-13 | 5 | Num |
| 05.3B | Código de Segmento | 14 | 1 | Alfa (`B`) |
| 06.3B | **Forma de Iniciação** | 15-17 | 3 | Alfa |
| 07.3B | Tipo de Inscrição do Favorecido | 18 | 1 | Num |
| 08.3B | Nº de Inscrição do Favorecido | 19-32 | 14 | Num |
| 09.3B | **Informação 10** | 33-67 | 35 | Alfa |
| 10.3B | **Informação 11** | 68-127 | 60 | Alfa |
| 11.3B | **Informação 12** | 128-226 | 99 | Alfa |
| 12.3B | Uso Exclusivo para o SIAPE (Código UG Centralizadora) | 227-232 | 6 | Num |
| 13.3B | Código ISPB (identificação do banco no SPB) | 233-240 | 8 | Num |

### Forma de Iniciação (15-17) — domínio G100

Só se aplica quando a **forma de lançamento é PIX**:

| Código | Significado |
|---|---|
| `01` | Chave PIX — tipo Telefone |
| `02` | Chave PIX — tipo E-mail |
| `03` | Chave PIX — tipo CPF/CNPJ |
| `04` | Chave Aleatória |
| `05` | Dados bancários |

### As três "Informações", por forma de lançamento

| Campo | Posições | Quando é PIX | Nos demais casos |
|---|---|---|---|
| Informação 10 | 33-67 | **TX ID** (opcional) | Logradouro do favorecido |
| Informação 11 | 68-127 | — | Número (68-72), complemento (73-87), bairro (88-102), cidade (103-117), CEP (118-122) |
| Informação 12 | 128-226 | **A chave PIX** (iniciação `01`, `02` ou `04`); se iniciação `05`, o tipo de conta do recebedor conforme G031 | Valores: vencimento, valor do documento, abatimento, desconto, mora, multa |

> **Nuance do manual, verificada.** O texto de G101 coloca a explicação da
> chave PIX sob o título *"Informação 11"*, mas a **posição que o próprio
> manual informa ali é `(128 226)`** — que é a faixa da **Informação 12** na
> tabela de layout. A tabela é que vale; o deslocamento do título é artefato
> de diagramação. O layout clássico confirma a leitura: no template
> [`Placeholders/REMESSA-BRADESCO.srb:212-223`](../../../Placeholders/REMESSA-BRADESCO.srb)
> a faixa 128-226 é ocupada por data e valores, zona separada do endereço
> (68-127).

### O B clássico (sem PIX) na prática

Exemplo do template do Bradesco, que o banco aceita
([`REMESSA-BRADESCO.srb:204-223`](../../../Placeholders/REMESSA-BRADESCO.srb)):

```
|SB|S|33|117|E| |0|0|Branco|S| |        ← endereço em branco
|SB|S|118|125|E|0|0|0|CEP|S|00000000|   ← CEP de 8 posições
|SB|S|128|135|E|ddmmYYYY|0|0|Data|N|…|  ← vencimento
|SB|N|136|150|…|VALOR|…                 ← valor do documento
|SB|N|151|165| / |166|180| / 181-225    ← abatimento, desconto, mora, multa
```

Repare que o Bradesco usa **CEP de 8 posições em 118-125**, enquanto a
FEBRABAN prevê CEP em 118-122 e complemento em 123-125. É uma particularidade
do banco, não um erro do template.
