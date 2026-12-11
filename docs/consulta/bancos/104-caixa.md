# Caixa Econômica Federal — código 104

> ## ⚠️ Sem manual oficial no projeto
>
> **Não existe manual da Caixa em `docs/cnab/`.** Tudo nesta página vem de
> **fonte secundária**: o template real
> [`Placeholders/REMESSA-CAIXA.txt`](../../../Placeholders/REMESSA-CAIXA.txt)
> (arquivo estrutural fornecido pelo cliente, tokenizado) e a config
> [`configs/caixa.js`](../../../configs/caixa.js).
>
> O template é **evidência empírica forte** — é um arquivo que a Caixa
> processa — mas não substitui o layout publicado. Não há `catalogo.js`, não
> há verificação de versão nova, e a skill `auditar-cnab` **não consegue
> auditar a Caixa**.
>
> **Para fechar essa lacuna:** obter o *Layout de Arquivo – Pagamento a
> Fornecedores CNAB 240* da Caixa, colocar o PDF em `docs/cnab/104-caixa/` e
> cadastrar em [`docs/cnab/catalogo.js`](../../../docs/cnab/catalogo.js).

**No projeto:** não há validador para a Caixa — só template e config do
Preenchedor.

---

## A Caixa é a que mais foge do padrão FEBRABAN

O bloco de identificação (33-72) é praticamente outro layout:

| Posições | FEBRABAN | **Caixa (do template)** |
|---|---|---|
| 33-52 | Código do Convênio no Banco (20) | **33-38 código do contrato/convênio (6)** |
| | | **39-40 parâmetro de transmissão = `02`** |
| | | **41 ambiente = `P`** (produção) |
| | | **42-45 ambiente Caixa** (brancos) |
| | | **46-49 número da versão** |
| | | **50-52 filler** |
| 53-57 | Agência | 53-57 agência |
| 58 | DV da agência | 58 DV da agência |
| 59-70 | Número da Conta Corrente (12) | **59-62 operação da conta (4)** |
| | | **63-70 número da conta (8)** |
| 71 | DV da conta | 71 DV da conta |
| 72 | DV ag/conta | 72 branco |

### Os três campos que só a Caixa tem

- **Código do contrato (33-38)** — 6 posições, contra 20 da FEBRABAN.
- **Parâmetro de transmissão (39-40)** — fixo `02` no template.
- **Indicador de ambiente (41)** — `P` de produção. É o único banco do
  projeto que carrega produção/teste num campo próprio do header. (O
  Santander faz algo parecido via número sequencial, o BB via `TS` em 51-52.)

### Operação + conta: o jeito Caixa

Onde os outros bancos têm um número de conta de 12 posições, a Caixa tem
**operação (4) + conta (8)**. A operação é o código do tipo de conta — `001`
poupança, `003` conta corrente pessoa física, `013` poupança pessoa jurídica,
`022` conta corrente pessoa jurídica, entre outros.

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

| Posições | Campo | Valor no template |
|---|---|---|
| 73-102 | Nome da empresa | token |
| 103-132 | Nome do banco | `CAIXA` |
| 143 | Código remessa/retorno | `1` |
| 144-151 / 152-157 | Data / hora de geração | motor |
| 158-163 | Nº sequencial do arquivo | motor |
| **164-166** | **Versão do layout do arquivo** | **`080`** |
| 167-171 | Densidade de gravação | `01600` |
| 172-191 | Reservado banco | motor |
| **192-225** | Reservado empresa | motor — **34 posições** |
| **226-228** | Em branco | **`0000`** |
| 229-240 | Em branco | motor |

> A versão `080` difere da `103` da FEBRABAN. O bloco reservado à empresa vai
> até **225** em vez de 211, e o campo de ocorrências (231-240) não é separado.

---

## Três inconsistências no template, anotadas

Nenhuma foi corrigida — estão registradas para o time de desenvolvimento
decidir.

**1. Campo de 3 posições com valor de 4 caracteres**

```
|HA|S|226|228|E|0|0|0|EmBranco|S|0000|
```

O campo ocupa 226-228 (3 posições) mas o valor literal tem 4 caracteres.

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
