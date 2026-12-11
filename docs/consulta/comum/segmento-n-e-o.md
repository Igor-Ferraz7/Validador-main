# Segmentos N e O — tributos e concessionárias

A divisão é simples: **tem código de barras → segmento O. Não tem → segmento N.**

**Fonte:** *Padrão FEBRABAN 240 Posições* v10.11 de 31/07/2023 — Segmento O
(linhas 1619-1672 do `.txt`), Segmento N (linhas 1673-1719) e os sub-layouts
N1 a N8 (linhas 1720-2002). As notas do Itaú vêm de
`docs/cnab/341-itau/itau-sispag-cnab240-2020-10.txt`.

---

## Segmento O — contas e tributos **com** código de barras

Água, energia, telefonia, e qualquer tributo que venha com barras.

| Nº | Campo | Posições | Tam. | Formato |
|---|---|---|---|---|
| 01.3O | Código do Banco na Compensação | 1-3 | 3 | Num |
| 02.3O | Lote de Serviço | 4-7 | 4 | Num |
| 03.3O | Tipo de Registro | 8 | 1 | Num (`3`) |
| 04.3O | Nº Sequencial do Registro no Lote | 9-13 | 5 | Num |
| 05.3O | Código de Segmento | 14 | 1 | Alfa (`O`) |
| 06.3O | Tipo de Movimento | 15 | 1 | Num |
| 07.3O | Código da Instrução de Movimento | 16-17 | 2 | Num |
| 08.3O | **Código de Barras** | 18-61 | 44 | Num |
| 09.3O | Nome da Concessionária / Órgão Público | 62-91 | 30 | Alfa |
| 10.3O | Data do Vencimento (nominal) | 92-99 | 8 | Num |
| 11.3O | Data do Pagamento | 100-107 | 8 | Num |
| 12.3O | **Valor do Pagamento** | 108-122 | 15 | Num (13,2) |
| 13.3O | Nº do Documento Atribuído pela Empresa (*seu número*) | 123-142 | 20 | Alfa |
| 14.3O | Nº do Documento Atribuído pelo Banco (*nosso número*) | 143-162 | 20 | Alfa |
| 15.3O | Uso Exclusivo FEBRABAN/CNAB | 163-230 | 68 | Alfa (brancos) |
| 16.3O | Códigos das Ocorrências p/ Retorno | 231-240 | 10 | Alfa |

O código de barras ocupa as mesmas **44 posições** do segmento J, com a mesma
regra de conversão a partir da linha digitável.

---

## Segmento N — tributos **sem** código de barras

O N tem um tronco fixo (1-110 e 231-240) e uma área variável de 120 posições
(**111-230**) cujo conteúdo muda conforme o tributo.

### Tronco comum

| Nº | Campo | Posições | Tam. | Formato |
|---|---|---|---|---|
| 01.3N | Código do Banco na Compensação | 1-3 | 3 | Num |
| 02.3N | Lote de Serviço | 4-7 | 4 | Num |
| 03.3N | Tipo de Registro | 8 | 1 | Num (`3`) |
| 04.3N | Nº Sequencial do Registro no Lote | 9-13 | 5 | Num |
| 05.3N | Código de Segmento | 14 | 1 | Alfa (`N`) |
| 06.3N | Tipo de Movimento | 15 | 1 | Num |
| 07.3N | Código da Instrução de Movimento | 16-17 | 2 | Num |
| 08.3N | Nº do Documento Atribuído pela Empresa | 18-37 | 20 | Alfa |
| 09.3N | Nº do Documento Atribuído pelo Banco | 38-57 | 20 | Alfa |
| 10.3N | Nome do Contribuinte | 58-87 | 30 | Alfa |
| 11.3N | Data do Pagamento | 88-95 | 8 | Num |
| 12.3N | Valor Total do Pagamento | 96-110 | 15 | Num (13,2) |
| 13.3N | **Informações Complementares** | 111-230 | 120 | varia por tributo |
| 14.3N | Códigos das Ocorrências p/ Retorno | 231-240 | 10 | Alfa |

### Os oito sub-layouts da área 111-230

| Sub-layout | Tributo | Linha do manual |
|---|---|---|
| **N1** | GPS | 1720 |
| **N2** | DARF (normal) | 1758 |
| **N3** | DARF Simples | 1789 |
| **N4** | GARE-SP (ICMS / DR / ITCMD) | 1823 |
| **N5** | IPVA | 1853 |
| **N6** | DPVAT | 1882 |
| **N7** | Licenciamento | 1924 |
| **N8** | DARJ | 1973 |

Os quatro primeiros campos são **iguais em todos** os sub-layouts:

| Campo | Posições | Tam. |
|---|---|---|
| Código da Receita do Tributo | 111-116 | 6 |
| Tipo de Identificação do Contribuinte | 117-118 | 2 |
| Identificação do Contribuinte | 119-132 | 14 |
| Código de Identificação do Tributo | 133-134 | 2 |

A partir de **135** cada tributo segue o seu. Exemplos:

**N1 — GPS**

| Campo | Posições | Tam. |
|---|---|---|
| Mês e ano de competência | 135-140 | 6 |
| Valor previsto do pagamento do INSS | 141-155 | 15 (13,2) |
| Valor de Outras Entidades | 156-170 | 15 (13,2) |
| Atualização Monetária | 171-185 | 15 (13,2) |
| Uso Exclusivo FEBRABAN/CNAB | 186-230 | 45 |

> O manual registra que é vedado usar a GPS para recolher receita de valor
> total inferior ao estipulado pela Resolução INSS/PR vigente.

**N3 — DARF Simples:** o código da receita tem **default `6106`**.

**N4 — GARE-SP**

| Campo | Posições | Tam. |
|---|---|---|
| Data de Vencimento | 135-142 | 8 |
| Inscrição Estadual / Código do Município / Nº da Declaração | 143-154 | 12 |
| Dívida Ativa / Nº da Etiqueta | 155-167 | 13 |
| Período de Referência | 168-173 | 6 |
| Número da Parcela / Notificação | 174-186 | 13 |

---

## Quem aceita o quê

No ERP Agrimanager, o segmento N só está disponível para **Itaú** e **Banco do
Brasil** (ver [`../erp/agrimanager-integracao-bancaria.md`](../erp/agrimanager-integracao-bancaria.md)):

| Banco | Tributos oferecidos pelo ERP |
|---|---|
| Banco do Brasil | DARF Normal, DARF Simples, GPS, GARE SP |
| Itaú | DARF Normal, DARF Simples, GPS, IPVA, DPVAT, GARE SP, **FGTS** |

### O caso do FGTS — exceção do Itaú

O FGTS **não** está entre os sub-layouts N1-N8 da FEBRABAN. O Itaú o acomoda
por conta própria, e as regras são contraintuitivas:

- **Não é possível pagar FGTS-GRF/GRRF/GRDE *sem* código de barras por
  arquivo.** (manual Itaú, linhas 1611-1612)
- Mesmo tendo código de barras, o FGTS **não vai no segmento O** — o manual
  diz explicitamente que o O "não se aplica" a ele e manda usar o **segmento
  N**. (linhas 1452-1454)
- Por isso o segmento N do Itaú se chama *"Pagamento de Tributos sem código de
  barras **e FGTS-GRF/GRRF/GRDE com código de barras**"*, e existe um
  **segmento B opcional** com informações complementares para esse caso.
  (linhas 1521, 1581, 1618)

Resumindo: **FGTS = segmento N, com o código de barras dentro.** É a única
situação em que um pagamento com barras não usa o segmento O.
