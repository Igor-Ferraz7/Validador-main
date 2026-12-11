# Credisis — código 097

> ## ⚠️ Sem manual oficial no projeto
>
> **Não existe manual da Credisis em `docs/cnab/`.** Tudo nesta página vem de
> **fonte secundária**: o template real
> [`Placeholders/REMESSA-CREDISIS.TXT`](../../../Placeholders/REMESSA-CREDISIS.TXT)
> (arquivo estrutural fornecido pelo cliente, tokenizado) e a config
> [`configs/credisis.js`](../../../configs/credisis.js).
>
> O template é evidência empírica — é um arquivo que a Credisis processa — mas
> não substitui o layout publicado. A skill `auditar-cnab` **não consegue
> auditar a Credisis**.
>
> **Para fechar a lacuna:** obter o layout CNAB 240 de pagamentos da Credisis,
> colocar o PDF em `docs/cnab/097-credisis/` e cadastrar em
> [`docs/cnab/catalogo.js`](../../../docs/cnab/catalogo.js).

**No projeto:** não há validador para a Credisis — só template e config do
Preenchedor.

---

## A Credisis segue o padrão FEBRABAN

Ao contrário da Caixa, o header da Credisis é FEBRABAN quase puro:

| Posições | Campo | Valor no template |
|---|---|---|
| 1-3 | Código do banco | `097` |
| 4-7 | Lote de serviço | `0000` |
| 8 | Tipo de registro | `0` |
| 9-17 | Uso exclusivo FEBRABAN/CNAB | motor |
| 18 | Tipo de inscrição | token |
| 19-32 | Número de inscrição | token |
| **33-52** | **Código do convênio no banco** | **token — 20 posições, campo livre** |
| 53-57 | Agência | token |
| 58 | DV da agência | token |
| **59-70** | **Número da conta corrente** | **token — 12 posições, sem separar operação** |
| 71 | DV da conta | token |
| 72 | DV agência/conta | branco |
| 73-102 | Nome da empresa | token |
| 103-132 | Nome do banco | `CREDISIS` |
| 133-142 | Em branco | motor |
| 143 | Código remessa/retorno | `1` |
| 144-151 | Data de geração | motor (DDMMAAAA) |
| 152-157 | Hora de geração | motor (HHMMSS) |
| 158-163 | Nº sequencial do arquivo | motor |
| **164-166** | **Versão do layout do arquivo** | **`082`** |
| 167-171 | Densidade de gravação | `01600` |
| 172-191 | Reservado banco | motor |

A única divergência clara em relação à FEBRABAN é a **versão do layout:
`082`** em vez de `103`.

> Compare com os outros: Itaú `080` (e em 015-017, não em 164-166), Caixa
> `080`, Santander `060`, Credisis `082`. **Nenhum** dos bancos do projeto usa
> o `103` da FEBRABAN nesse campo.

---

## Convênio: campo livre de 20 posições

Como Bradesco e ao contrário de BB, Santander, Sicredi e Caixa, a Credisis usa
as 20 posições sem subdividir. O token `<Convenio_InsertIA>` é preenchido com
o código que a cooperativa fornecer.

Sem manual, **não há como confirmar** se há regra de formatação (zeros à
esquerda, alinhamento, tamanho mínimo). A config atual não impõe nenhuma.

---

## Blocos do template

| Bloco | Registro |
|---|---|
| `HEARQ` | header de arquivo |
| `HELOT` | header de lote |
| `LOTEA` / `LOTEB` | segmentos A e B |
| `LOTEJ` / `TRJ52` | segmento J e J-52 |
| `LOTEO` | segmento O |
| `TRLOT` / `TRARQ` | trailers de lote e de arquivo |

**Não há bloco de segmento N** — a Credisis, neste template, não trata
tributos sem código de barras. Coerente com o ERP Agrimanager, que só oferece
segmento N para Itaú e Banco do Brasil.

Também **não há blocos de PIX**, coerente com o ERP, que habilita PIX apenas
para Itaú, Bradesco e Sicredi.

---

## O que não dá para responder sem o manual

Perguntas que esta base **não** consegue responder para a Credisis, e que
exigem o layout oficial:

- Quais formas de lançamento e tipos de serviço a Credisis aceita.
- Se há regra de formatação do convênio.
- Quais códigos de ocorrência de retorno ela usa além dos da FEBRABAN.
- Se há exigência de nomenclatura de arquivo (como no Sicredi).
- Horário de corte e tempo de retorno.

Até lá, a resposta honesta a qualquer uma delas é *"não sei, falta o manual"*.
