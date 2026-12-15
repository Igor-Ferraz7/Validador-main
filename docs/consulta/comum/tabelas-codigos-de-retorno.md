# Tabela: códigos das ocorrências para retorno (G059)

O que o banco responde sobre cada pagamento. Ocupa as **posições 231-240** do
header de lote, do trailer de lote e de todos os segmentos de detalhe.

**Fonte:** *Padrão FEBRABAN 240 Posições* v10.11 de 31/07/2023, descrição de
campo G059 (linhas 8642-8875 do `.txt`).

> **⚠️ Esta é a tabela da FEBRABAN. Itaú e Santander usam tabela própria, e
> o Sicoob redefine `BF` (vira *rejeitado* por falta de assinatura).** Antes
> de interpretar um código, veja [retorno-por-banco.md](retorno-por-banco.md).

> **Cabem até 5 ocorrências simultâneas** no mesmo campo, cada uma com dois
> caracteres. Ler só os dois primeiros e parar é um erro clássico: um título
> pode voltar com `AGAP` — agência inválida **e** data inválida.

---

## As que decidem a baixa

| Código | Significado |
|---|---|
| **`00`** | **Crédito ou Débito Efetivado** — o manual anota: *"este código indica que o pagamento foi confirmado"* |
| **`BD`** | **Inclusão Efetuada com Sucesso** — aceito, mas **ainda não debitado** |
| `01` | Insuficiência de Fundos – Débito Não Efetuado |
| `02` | Crédito ou Débito Cancelado pelo Pagador/Credor |
| `03` | Débito Autorizado pela Agência – Efetuado |
| `BE` | Alteração Efetuada com Sucesso |
| `BF` | Exclusão Efetuada com Sucesso — **no Sicoob, é o contrário: rejeitado por pendência de assinatura** |

No ERP Agrimanager, só o `00` liquida o documento. O `BD` costuma vir na
prévia e não exige ação — detalhes em
[`../erp/agrimanager-integracao-bancaria.md`](../erp/agrimanager-integracao-bancaria.md).

---

## Erros de estrutura do arquivo e do lote (`A`, `H`, `T`)

| Código | Significado |
|---|---|
| `AA` | Controle Inválido |
| `AB` | Tipo de Operação Inválido |
| `AC` | Tipo de Serviço Inválido |
| `AD` | Forma de Lançamento Inválida |
| `AE` | Tipo/Número de Inscrição Inválido |
| **`AF`** | **Código de Convênio Inválido** |
| **`AG`** | **Agência/Conta Corrente/DV Inválido** |
| `AH` | Nº Sequencial do Registro no Lote Inválido |
| `AI` | Código de Segmento de Detalhe Inválido |
| `AJ` | Tipo de Movimento Inválido |
| `HA` | Lote Não Aceito |
| `HB` | Inscrição da Empresa Inválida para o Contrato |
| **`HC`** | **Convênio com a Empresa Inexistente/Inválido para o Contrato** |
| `HD` | Agência/Conta Corrente da Empresa Inexistente/Inválida para o Contrato |
| `HE` | Tipo de Serviço Inválido para o Contrato |
| `HF` | Conta Corrente da Empresa com Saldo Insuficiente |
| `HG` | Lote de Serviço Fora de Sequência |
| `HH` | Lote de Serviço Inválido |
| `HI` | Arquivo não aceito |
| `HJ` | Tipo de Registro Inválido |
| `HK` | Código Remessa/Retorno Inválido |
| `HL` | Versão de layout inválida |
| `H1` | Arquivo sem trailer |
| **`TA`** | **Lote Não Aceito — Totais do Lote com Diferença** |

> `TA` é o retorno de quem errou a contagem no trailer de lote. Ver os erros
> de contagem em [estrutura-do-arquivo.md](estrutura-do-arquivo.md).

---

## Erros nos dados do favorecido (`A`, `B`)

| Código | Significado |
|---|---|
| `AK` | Código da Câmara de Compensação do Banco Favorecido/Depositário Inválido |
| `AL` | Código do Banco Favorecido, Instituição de Pagamento ou Depositário Inválido |
| `AM` | Agência Mantenedora da Conta Corrente do Favorecido Inválida |
| `AN` | Conta Corrente/DV/Conta de Pagamento do Favorecido Inválido |
| `AO` | Nome do Favorecido Não Informado |
| **`AP`** | **Data de Lançamento Inválida** |
| `AQ` | Tipo/Quantidade da Moeda Inválido |
| `AR` | Valor do Lançamento Inválido |
| `AS` | Aviso ao Favorecido – Identificação Inválida |
| `AT` | Tipo/Número de Inscrição do Favorecido Inválido |
| `AU` | Logradouro do Favorecido Não Informado |
| `AV` | Nº do Local do Favorecido Não Informado |
| `AW` | Cidade do Favorecido Não Informada |
| `AX` | CEP/Complemento do Favorecido Inválido |
| `AY` | Sigla do Estado do Favorecido Inválida |
| **`AZ`** | **Código/Nome do Banco Depositário Inválido** |
| `BA` | Código/Nome da Agência Depositária Não Informado |
| `BB` | Seu Número Inválido |
| `BC` | Nosso Número Inválido |
| `BG` | Agência/Conta Impedida Legalmente/Bloqueada |

> `AU` a `AY` são os campos de **endereço do segmento B**. Se o lote voltar
> com eles, o problema está no B, não no A.

---

## Erros de boleto e de valores (`C`)

| Código | Significado |
|---|---|
| `CA` | Código de Barras — Código do Banco Inválido |
| `CB` | Código de Barras — Código da Moeda Inválido |
| `CC` | Código de Barras — Dígito Verificador Geral Inválido |
| `CD` | Código de Barras — Valor do Título Inválido |
| `CE` | Código de Barras — Campo Livre Inválido |
| `CF` | Valor do Documento Inválido |
| `CG` | Valor do Abatimento Inválido |
| `CH` | Valor do Desconto Inválido |
| `CI` | Valor de Mora Inválido |
| `CJ` | Valor da Multa Inválido |
| `CK` | Valor do IR Inválido |
| `CL` | Valor do ISS Inválido |
| `CM` | Valor do IOF Inválido |
| `CN` | Valor de Outras Deduções Inválido |
| `CO` | Valor de Outros Acréscimos Inválido |
| `CP` | Valor do INSS Inválido |

> A família `CA`-`CE` aponta **qual pedaço** do código de barras está errado.
> `CC` (DV geral) normalmente significa que a linha digitável foi convertida
> errado para as 44 posições — ver
> [segmento-j-e-j52.md](segmento-j-e-j52.md).

---

## Registro opcional (`Y`)

| Código | Significado |
|---|---|
| `YA` | Título Não Encontrado |
| `YB` | Identificador Registro Opcional Inválido |
| `YC` | Código Padrão Inválido |
| `YD` | Código de Ocorrência Inválido |

`YB` é o retorno de um **J-52** com as posições 18-19 diferentes de `52`.

---

## Fora do escopo deste projeto

Os códigos **`BH`-`BS`**, **`HM`-`HZ`**, **`H2`-`H9`** e **`IA`-`IR`** tratam de
**empréstimo com consignação em folha** (margem consignável, benefício
cessado, mutuário desligado, averbação de contrato). Não aparecem em remessa
de pagamento a fornecedores. Estão no manual a partir da linha 8700 caso
apareça a demanda.
