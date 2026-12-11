# Bradesco (Multipag) — código 237

**Manual:** *Pagamentos Multipag CNAB 240*, **versão 6 – julho/2023**
(`docs/cnab/237-bradesco/bradesco-multipag-cnab240-v6.pdf`).
**No projeto:** [`Validador_CNAB240_Bradesco_Multipag.html`](../../../Validador_CNAB240_Bradesco_Multipag.html) ·
[`Placeholders/REMESSA-BRADESCO.srb`](../../../Placeholders/REMESSA-BRADESCO.srb) ·
[`configs/bradesco.js`](../../../configs/bradesco.js)

---

## O convênio (33-52) é campo livre

A nota **G007** do Bradesco (linhas 3441-3442) traz só a definição genérica:

> Código adotado pelo Banco para identificar o Contrato entre este e a Empresa
> Cliente.

**Sem subdivisão.** As 20 posições são usadas como o banco combinar com a
empresa — ao contrário do BB (quatro pedaços) e do Santander (banco + agência
+ convênio).

No template o token `<Convenio_InsertIA>` aparece em **6 blocos**: header de
arquivo (normal e PIX) e os quatro headers de lote.

> O Bradesco numera as próprias notas: o convênio é **G007** aqui, enquanto na
> FEBRABAN é G009. Não confunda as referências entre manuais.

---

## Formas de lançamento

O domínio (nota G029, linhas 3583-3620) acompanha a FEBRABAN, com **duas
diferenças**:

| | |
|---|---|
| **Acrescenta** | **`99` = Cadastro de favorecidos** |
| **Não tem** | `80` e `81` (tributos municipais ISS – LCP 157) |

As demais são idênticas às da FEBRABAN — ver
[`../comum/tabelas-tipos-servico-e-formas.md`](../comum/tabelas-tipos-servico-e-formas.md).

O Bradesco **tem PIX**: `45` (PIX Transferência) e `47` (PIX QR-Code). É um
dos três bancos com PIX habilitado no ERP Agrimanager, junto com Itaú e
Sicredi.

---

## Blocos do template

O template separa PIX em blocos próprios, em vez de reaproveitar os normais:

| Bloco | Registro |
|---|---|
| `HEARQ` / `HEARQPIX` | header de arquivo — normal e PIX |
| `HELOA` / `HELOAPIX` | header de lote de transferências — normal e PIX |
| `LOTEA` / `LOTEAPIX` | segmento A — normal e PIX |
| `LOTEB` / `LOTEBPIX` | segmento B — normal e PIX |
| `HELOJ` / `LOTEJ` / `TRJ52` | boletos: header, segmento J, J-52 |
| `HELO` / `LOTEO` | tributos com código de barras: header e segmento O |
| `TRLOT` / `TRARQ` | trailers de lote e de arquivo |

---

## CEP de 8 posições no segmento B

O template usa:

```
|SB|S|33|117|E| |0|0|Branco|S| |
|SB|S|118|125|E|0|0|0|CEP|S|00000000|
```

Ou seja, **CEP ocupando 118-125 (8 posições)**, enquanto a FEBRABAN prevê CEP
em 118-122 (5) e complemento do CEP em 123-125 (3). É particularidade do
banco, não erro do template.

---

## Nome da empresa é preenchido pelo motor

Em **todos** os blocos do template, as posições 73-102 (Nome da Empresa) estão
com `FIXO=N` — quem preenche é o motor do Preenchedor, não um token. Por isso
não existe campo "Nome da empresa" no formulário do Bradesco, ao contrário de
Santander e Sicoob.

É decisão de desenvolvimento, mantida como está.

---

## Pendência anotada

No bloco PIX, o convênio vinha com o literal `999999` no arquivo original. Foi
**tokenizado** para `<Convenio_InsertIA>` junto com os demais. Se o `999999`
era proposital (convênio fixo do produto PIX, não dado de cliente), reverter é
uma linha por bloco.
