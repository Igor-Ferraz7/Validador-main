# Segmentos J e J-52 — pagamento de boletos

O **J** paga um título de cobrança a partir do código de barras. O **J-52** é o
registro opcional que identifica quem é quem na operação (pagador,
beneficiário e sacador avalista).

**Fonte:** *Padrão FEBRABAN 240 Posições* v10.11 de 31/07/2023 — Segmento J
(linhas 1295-1352 do `.txt`), Segmento J-52 (linhas 1353-1405), Segmento J-52
para PIX (linha 1406), Segmento J-53 (linha 1459).

---

## Segmento J (obrigatório — remessa e retorno)

| Nº | Campo | Posições | Tam. | Formato |
|---|---|---|---|---|
| 01.3J | Código do Banco na Compensação | 1-3 | 3 | Num |
| 02.3J | Lote de Serviço | 4-7 | 4 | Num |
| 03.3J | Tipo de Registro | 8 | 1 | Num (`3`) |
| 04.3J | Nº Sequencial do Registro no Lote | 9-13 | 5 | Num |
| 05.3J | Código de Segmento | 14 | 1 | Alfa (`J`) |
| 06.3J | Tipo de Movimento | 15 | 1 | Num |
| 07.3J | Código da Instrução p/ Movimento | 16-17 | 2 | Num |
| 08.3J | **Código de Barras** | 18-61 | 44 | Num |
| 09.3J | Nome do Beneficiário | 62-91 | 30 | Alfa |
| 10.3J | Data do Vencimento (nominal) | 92-99 | 8 | Num |
| 11.3J | Valor do Título (nominal) | 100-114 | 15 | Num (13,2) |
| 12.3J | Valor do Desconto + Abatimento | 115-129 | 15 | Num (13,2) |
| 13.3J | Valor da Mora + Multa | 130-144 | 15 | Num (13,2) |
| 14.3J | Data do Pagamento | 145-152 | 8 | Num |
| 15.3J | **Valor do Pagamento** | 153-167 | 15 | Num (13,2) |
| 16.3J | Quantidade da Moeda | 168-182 | 15 | Num (10,5) |
| 17.3J | Nº do Documento Atribuído pela Empresa | 183-202 | 20 | Alfa |
| 18.3J | Nº do Documento Atribuído pelo Banco (*nosso número*) | 203-222 | 20 | Alfa |
| 19.3J | Código de Moeda | 223-224 | 2 | Num |
| 20.3J | Uso Exclusivo FEBRABAN/CNAB | 225-230 | 6 | Alfa (brancos) |
| 21.3J | Códigos das Ocorrências p/ Retorno | 231-240 | 10 | Alfa |

### O código de barras (18-61) são 44 posições, não 47

A **linha digitável** que o usuário lê no boleto tem 47 dígitos e inclui
dígitos verificadores de cada bloco. O **código de barras** tem **44**: é a
linha digitável sem esses DVs e com os blocos reordenados.

O Santander documenta a conversão passo a passo na nota G008 do seu manual
(`docs/cnab/033-santander/...txt`, linhas 2498-2520), com exemplo numérico.
Vale como referência geral — a regra é da FEBRABAN, não do banco.

---

## Segmento J-52 (registro opcional de identificação)

Três blocos iguais, um para cada parte da operação. O que distingue o J-52 dos
demais registros `J` é o campo **18-19 = `52`**.

| Nº | Campo | Posições | Tam. | Formato |
|---|---|---|---|---|
| 01.4.J52 | Código do Banco na Compensação | 1-3 | 3 | Num |
| 02.4.J52 | Lote de Serviço | 4-7 | 4 | Num |
| 03.4.J52 | Tipo de Registro | 8 | 1 | Num (`3`) |
| 04.4.J52 | Nº Sequencial do Registro no Lote | 9-13 | 5 | Num |
| 05.4.J52 | Código de Segmento | 14 | 1 | Alfa (`J`) |
| 06.4.J52 | Uso Exclusivo FEBRABAN/CNAB | 15 | 1 | Alfa |
| 07.4.J52 | Código de Movimento Remessa | 16-17 | 2 | Num |
| 08.4.J52 | **Identificação do Registro Opcional** | 18-19 | 2 | Num (`52`) |
| 09.4.J52 | Tipo de Inscrição — **pagador** | 20 | 1 | Num |
| 10.4.J52 | Número de Inscrição — pagador | 21-35 | 15 | Num |
| 11.4.J52 | Nome — pagador | 36-75 | 40 | Alfa |
| 12.4.J52 | Tipo de Inscrição — **beneficiário** | 76 | 1 | Num |
| 13.4.J52 | Número de Inscrição — beneficiário | 77-91 | 15 | Num |
| 14.4.J52 | Nome — beneficiário | 92-131 | 40 | Alfa |
| 15.4.J52 | Tipo de Inscrição — **sacador avalista** | 132 | 1 | Num |
| 16.4.J52 | Número de Inscrição — sacador avalista | 133-147 | 15 | Num |
| 17.4.J52 | Nome — sacador avalista | 148-187 | 40 | Alfa |
| 18.4.J52 | Uso Exclusivo FEBRABAN/CNAB | 188-240 | 53 | Alfa (brancos) |

> O manual grafa o terceiro bloco como **"Pagadorr"** (com dois "r") e explica
> no rodapé da tabela: *"dados sobre o Beneficiário responsável pela emissão do
> título original"* — ou seja, o **sacador avalista**. A grafia errada é do
> original.

### Erro comum: repetir o titular no sacador avalista

O terceiro bloco (132-187) é para o **sacador avalista**, não para repetir
quem está pagando. Preenchê-lo com os dados do próprio titular é uma
inconsistência que alguns bancos aceitam em silêncio e outros rejeitam.

> Esta situação **existe hoje** no template da Caixa
> ([`Placeholders/REMESSA-CAIXA.txt`](../../../Placeholders/REMESSA-CAIXA.txt)),
> onde o bloco de sacador avalista do J-52 está preenchido com os dados do
> titular. Está registrado como pendência para o time de desenvolvimento.

---

## Variantes

- **J-52 para PIX** (linha 1406 do manual) — versão do J-52 usada quando o
  boleto é pago via QR Code PIX. Estrutura própria; consultar o manual
  diretamente quando o caso aparecer.
- **J-53** (linha 1459) — registro opcional de remessa, fora do escopo dos
  validadores deste projeto.

Nenhuma das duas está implementada nos validadores atuais. Se surgir demanda,
o caminho é o mesmo dos demais: layout no manual, regra no validador, campo no
template.
