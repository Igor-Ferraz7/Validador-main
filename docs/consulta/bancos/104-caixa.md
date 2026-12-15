# Caixa Econômica Federal — código 104

> ## Fonte: manual da Caixa de 2018, cópia de terceiro
>
> **Manual:** *Intercâmbio de Informações entre Bancos e Empresas — CNAB240 —
> Manual Operacional* (Pagamento de Salários, Fornecedores, Autopagamento e
> Débito Automático), **37.270 v021, 18/09/2018**, cadastrado em
> [`docs/cnab/catalogo.js`](../../cnab/catalogo.js).
>
> **Ressalvas:**
> - O documento é da Caixa, mas a cópia encontrada é hospedada pela TOTVS
>   ([tdn.totvs.com](https://tdn.totvs.com/download/attachments/560649302/Layout-Pagamento-Caixa.pdf?api=v2)),
>   não pelo site da Caixa. Confiança: **média-alta**.
> - É de **2018** e **não traz PIX**. Se a Caixa aceita PIX por CNAB 240 hoje,
>   isso está num documento mais novo que o projeto não tem.
> - O template real ([`Placeholders/REMESSA-CAIXA.txt`](../../../Placeholders/REMESSA-CAIXA.txt))
>   e a config [`configs/caixa.js`](../../../configs/caixa.js) continuam
>   sendo a evidência do que o cliente envia. Onde os dois divergem, a
>   divergência está anotada abaixo.

**No projeto:** não há validador para a Caixa — só template e config do
Preenchedor, e a config do Analisador de Retorno.

---

## A Caixa é a que mais foge do padrão FEBRABAN

O bloco de identificação (33-52) é outro layout, tanto no header de arquivo
quanto no de lote. Agência e conta (53-72) seguem a FEBRABAN, com a conta
dividida em operação + número.

### Header de arquivo, 33-72

| Posições | FEBRABAN | **Caixa (manual, campo)** | Template |
|---|---|---|---|
| 33-52 | Código do Convênio no Banco (20) | **33-38 código do convênio (6)** — 0.07 | token |
| | | **39-40 parâmetro de transmissão** — 0.08, fornecido pelo banco | `02` |
| | | **41 ambiente cliente**: `T` teste, `P` produção — 0.09 | `P` |
| | | **42 ambiente Caixa** — 0.10, branco | ⚠️ 42-45 num campo só |
| | | **43-45 origem do aplicativo** — 0.11, brancos | (dentro de 42-45) |
| | | **46-49 número da versão** — 0.12, **zeros** | vazio |
| | | **50-52 filler** — 0.13 | brancos |
| 53-57 | Agência | 53-57 agência, sem DV — 0.14 | token |
| 58 | DV da agência | 58 DV da agência — 0.15 | token |
| 59-70 | Número da Conta Corrente (12) | **com operação: 59-62 operação (4) + 63-70 conta (8)**; sem operação: conta em 12 — 0.16 | separado em dois tokens |
| 71 | DV da conta | 71 DV da conta — 0.17 | token |
| 72 | DV ag/conta | 72 branco — 0.18 | branco |

O template junta 42-45 num campo `AmbienteCaixa` vazio. O resultado em
brancos é o mesmo do manual, então **não causa rejeição** — só a
nomenclatura está errada.

### Header de lote, 33-52

| Posições | Campo (manual) | Template |
|---|---|---|
| 33-38 | Código do convênio no banco — 1.11 | token |
| **39-40** | **Tipo de compromisso** — 1.12: `01` fornecedor, `02` salários, `03` autopagamento, `06` salário ampliação de base, `11` débito em conta | `01` |
| **41-44** | **Código do compromisso** — 1.13, fornecido pelo banco | `0001` |
| **45-46** | **Parâmetro de transmissão** — 1.14, fornecido pelo banco | `02` |
| 47-52 | Filler — 1.15 | brancos |

O template grava 41-46 como um campo só (`InfBanco = 000102`), que é
**código do compromisso `0001` + parâmetro `02`**. O código do compromisso
é **fornecido pela Caixa por contrato**: o `0001` fixo do template só vale
para o cliente de onde o template veio. Outro cliente precisa trocar.

O header de lote usa a **versão `041`** (14-16), e o de arquivo a `080`
(164-166) — os dois valores conferem com o manual.

### Os campos que só a Caixa tem

- **Código do convênio (33-38)** — 6 posições, contra 20 da FEBRABAN.
- **Parâmetro de transmissão** — no header de arquivo (39-40) e de novo no
  de lote (45-46).
- **Ambiente (41)** — `T` ou `P`. É o único banco do projeto que carrega
  teste/produção num campo próprio do header. (O Santander faz algo parecido
  via número sequencial, o BB via `TS` em 51-52.)
- **Tipo e código de compromisso (lote, 39-44)** — o equivalente Caixa do
  convênio por tipo de serviço.

### Operação + conta: o jeito Caixa

Onde os outros bancos têm um número de conta de 12 posições, a Caixa tem
**operação (4) + conta (8)**. A operação é o código do tipo de conta. O manual só dá a regra (*"Para as
contas com Operação: de 059 a 062 — preencher com a operação da conta = 4
posições"*) e um exemplo, `0003 00000133`. A lista usual — `001` poupança,
`003` conta corrente PF, `013` poupança PJ, `022` conta corrente PJ — é
**conhecimento de mercado, não verificado no manual**.

> **Esta separação foi introduzida neste projeto.** O arquivo original trazia
> as duas coisas num campo só:
>
> ```
> antes:   |HL|S|59|70|E|0|0|0|CtaBanc|S|<um campo só, 12 posições>|
> depois:  |HL|S|59|62|E|0|0|0|OpConta|S|<OpConta_InsertIA>|
>          |HL|S|63|70|E|0|0|0|CtaBanc|S|<CtaBanc_InsertIA>|
> ```
>
> Foi a **única mudança estrutural** feita na tokenização. Ela permite pedir
> operação e conta como campos distintos no Preenchedor, em vez de exigir que
> o usuário concatene os dois.

---

## Header de arquivo, resto do registro

| Posições | Campo (manual) | Template |
|---|---|---|
| 73-102 | Nome da empresa | token |
| 103-132 | Nome do banco | `CAIXA` |
| 143 | Remessa `1` / retorno `2` | `1` |
| 144-151 / 152-157 | Data / hora de geração | motor |
| 158-163 | NSA — nº sequencial do arquivo | motor |
| **164-166** | **Versão do leiaute do arquivo = `080`** | `080` |
| 167-171 | Densidade de gravação = `01600` | `01600` |
| 172-191 | Reservado do banco (brancos) | motor |
| 192-211 | Reservado da empresa (devolvido como recebido) | ⚠️ template vai até **225** |
| 212-222 | Uso exclusivo FEBRABAN (brancos) | (dentro de 192-225) |
| 223-225 | Identificação cobrança (brancos) | (dentro de 192-225) |
| **226-228** | **Uso exclusivo das VAN = zeros (3)** | ⚠️ `0000` (4 caracteres) |
| 229-230 | Tipo de serviço (brancos) | (dentro de 229-240) |
| 231-240 | Ocorrência cobrança sem papel (brancos) | (dentro de 229-240) |

> **Correção.** Uma versão anterior desta página dizia que, na Caixa, *"o
> bloco reservado à empresa vai até 225 em vez de 211"* e que *"o campo de
> ocorrências não é separado"*. Isso descrevia o **template**, não a Caixa.
> O manual segue a divisão FEBRABAN: reservado da empresa em 192-211. O
> template agrupa 192-225 num campo só; como tudo sai em brancos, o arquivo
> passa, mas qualquer texto colocado ali além da posição 211 invadiria campos
> do banco.

### Header de lote, resto do registro

O manual segue a FEBRABAN: 73-102 nome da empresa, 103-142 mensagem, 143-222
endereço (logradouro, número, complemento, cidade, CEP, UF), 223-230 uso
FEBRABAN, 231-240 ocorrências.

---

## Segmentos

O manual da Caixa traz os segmentos **A, J e J-52**, e as formas de lançamento remetem também aos segmentos **N, O e K**.
Diferenças em relação à FEBRABAN que já apareceram:

| Segmento | Posições | Campo na Caixa |
|---|---|---|
| A | 74-79 | **Número do documento da empresa, 6 posições** (A.16). Na FEBRABAN o "seu número" tem 20 (74-93) |
| A | 80-92 | Filler (A.17) |
| A | 93 | Tipo de conta / finalidade TED (A.18) |
| A | 135-143 | Número do documento no banco, 9 posições (A.23) |
| A | 147-154 | Parcelamento: quantidade, bloqueio, forma, período, número da parcela (A.25-A.29) |
| J | 183-188 | Número do agendamento do cliente, 6 posições (J.22) |
| J | 203-211 | Número de agendamento no banco, 9 posições (J.24) |
| J-52 | 18-187 | Igual à FEBRABAN (pagador, beneficiário, sacador avalista) |

**Formas de lançamento do manual (G029):** `01` crédito em conta corrente,
`02` cheque, `03` DOC, `05` poupança, `10` OP à disposição, `11` contas e
tributos com código de barras (segmento O), `16` DARF sem barras e `17` GPS
sem barras (segmento N), `30` títulos da própria Caixa, `31` títulos de outros
bancos, `41` TED, `50` débito em conta, `99` concessionárias (segmento K).
**Sem `45`/`47` (PIX).**

> **Sinal de versão mais nova.** O template segue o manual em 74-79,
> 135-143, 183-188 e 203-211, mas **também grava em 80-92 (`Numero2`) e
> 189-202 (`Sequencial2`, valor `ANTIGO FILLER`)**, posições que no manual de
> 2018 são filler. O Analisador de Retorno lê o "seu número" exatamente
> nesses dois blocos. Tudo indica que a Caixa passou a usar esses fillers
> depois de 2018. Até aparecer o manual novo, trate 80-92 e 189-202 como
> **uso confirmado só pelo template**. Ver
> [retorno-por-banco.md](../comum/retorno-por-banco.md#104--caixa).

---

## Três inconsistências no template, anotadas

Nenhuma foi corrigida — estão registradas para o time de desenvolvimento
decidir.

**1. Campo de 3 posições com valor de 4 caracteres**

```
|HA|S|226|228|E|0|0|0|EmBranco|S|0000|
```

O campo ocupa 226-228 (3 posições) mas o valor literal tem 4 caracteres. O
manual confirma: *"Uso exclusivo das VAN"*, 3 posições, **zeros** — o certo
é `000`.

**2. Sacador avalista preenchido com o próprio titular**

```
linha 221: |JJ|S|148|187|D| | | |SacadorAvalista|S|<NomeEmpresa_InsertIA>|
```

O bloco 148-187 do J-52 é para o **sacador avalista**, não para repetir quem
paga. Ver [`../comum/segmento-j-e-j52.md`](../comum/segmento-j-e-j52.md).

**3. Duas linhas com colunas malformadas**

As linhas 197 e 221 trazem `| | | |` onde deveriam estar casas decimais e
multiplicador:

```
197: |SJ|S|203|211|D| | | |NumeroBoleto|S| |
221: |JJ|S|148|187|D| | | |SacadorAvalista|S|<NomeEmpresa_InsertIA>|
```

---

## Identidade visual

A Caixa é o único banco sem logo em `logos/` — a config usa `logo: ''` e a
cor `#0070AF`.
