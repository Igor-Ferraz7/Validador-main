# Retorno por banco: onde cada um foge da tabela G059

A tabela comum ([tabelas-codigos-de-retorno.md](tabelas-codigos-de-retorno.md))
é a da FEBRABAN. **Nem todo banco a segue.** O mesmo código de duas letras
pode significar coisas opostas em bancos diferentes. Por isso, antes de
interpretar uma ocorrência, confira nesta página como é o banco do arquivo.

**Fonte:** as configs do Analisador de Retorno
(`configs/retorno-<código>-<banco>.js`). Cada uma cita o manual e a página de
onde tirou a tabela. As referências abaixo repetem essas citações. Quem tiver
os PDFs em `docs/cnab/` pode conferir pela skill `auditar-cnab`.

---

## Resumo

| Banco | Tabela de ocorrências | O que muda na prática |
|---|---|---|
| 001 Banco do Brasil | **Não publicada no manual.** Usa a G059 | O manual remete a uma planilha à parte. Código exclusivo do BB pode aparecer sem descrição |
| 033 Santander | **Própria, substitui a G059** | `ZA` = transferência **devolvida**; família `Z0`-`Z9` = devoluções; `B1`-`B8` = bloqueios |
| 097 Credisis | Sem manual. Usa a G059 | Nada documentado |
| 104 Caixa | Publica a G059 no manual, com os mesmos sentidos da FEBRABAN | Códigos iguais ao padrão; **posições** do retorno a conferir |
| 237 Bradesco | G059 **mais** a família `5x` e `Z` | `5A` = agendado sob lista de débito; `5I` = OP paga; `ZA` = **informativo** |
| 341 Itaú | **Própria, substitui a G059** | Mesmas letras, outros significados. OP passa por `EM` → `CP` |
| 748 Sicredi | G059 com poucos acréscimos | `AA` também cobre **arquivo duplicado**; `ZA` = informativo |
| 756 Sicoob | G059 com **dois códigos redefinidos** | **`BF` = rejeitado** (na FEBRABAN é exclusão com sucesso); `PD` = pendente de assinatura |

### Os três conflitos que mais causam erro

1. **`BF` no Sicoob.** Na FEBRABAN, `BF` é *"Exclusão Efetuada com Sucesso"*.
   No Sicoob é *"Transação rejeitada por pendência de assinatura"*. Quem lê
   pela tabela padrão acha que a exclusão deu certo, quando na verdade o
   pagamento foi rejeitado porque ninguém assinou no Sicoobnet.
2. **`ZA` no Santander × Bradesco/Sicredi.** No Santander é *"Transferência
   Devolvida"*: o dinheiro voltou. No Bradesco e no Sicredi é *"Agência/Conta
   do Favorecido Substituída (informativo)"*: o pagamento seguiu.
3. **Itaú inteiro.** A tabela do SISPAG não é a G059. `BD` é *"Pagamento
   agendado"* e `BE` é *"Pagamento agendado com forma alterada para OP"*. Na
   FEBRABAN, `BE` é *"Alteração efetuada com sucesso"*. Códigos como `AE`,
   `AG`, `CD`, `CE` e `TI` também têm sentido próprio.

> **`00` continua sendo "pago" em todos os oito.** O que muda é o que cada
> banco devolve **além** do `00`, e há bancos em que outro código também
> significa dinheiro entregue (Itaú `CP`/`EM`, Bradesco `5I`, Santander `03`
> e `F1`).

---

## 001 — Banco do Brasil

- **Tabela:** o manual de particularidades (jun/2026) não traz a lista. Ele
  remete à planilha *"Código Ocorrências de Retorno"*, que não está em
  `docs/cnab/`.
- **Consequência:** o Analisador lê pela G059. Um código só do BB aparece sem
  descrição ou com a descrição do padrão, que pode não ser a do BB.
- **Para fechar:** obter a planilha com o gerente/suporte do BB e catalogar.

## 033 — Santander

Fonte: manual *Pagamento a Fornecedores* YLEC_2403 V11.7, item 5 (p. 61-64).

A tabela do Santander **substitui** a da FEBRABAN. Classificação usada:

| Situação | Códigos |
|---|---|
| Pago | `00`, `03` (débito autorizado pela agência), `F1` (Confirming liquidado) |
| Não efetivado | `01` (insuficiência de fundos), `02` (cancelado) |
| **Devolvido** | `ZA`, `Z0` a `Z9` (conta bloqueada, encerrada, titularidade divergente…) |
| Agendado / aceito | `BD`, `BE`, `C6` (Compror aprovado), `F2` (Confirming em negociação) |
| Excluído | `BF` |
| **Bloqueado** | `B1` (pendente de autorização), `B3` (pelo cliente), `B4` (captura da cobrança), `B8` (validação de tributos) |

Códigos próprios que valem conhecer:

| Código | Significado |
|---|---|
| `AQ` | Tipo/quantidade da moeda inválido **ou layout divergente (Pix)** |
| `PA`-`PN` | Erros de Pix (PSP do recebedor, chave, QR Code) |
| `ZB` | Transferência de mesma titularidade não permitida |
| `ZG` | Contingência: título vencido **ou banco destino não recebe TED/Pix** |
| `ZV` | Autorização iniciada no Internet Banking |
| `ZW` / `ZX` | Banco destino não recebe / inoperante para a modalidade |
| `C1`-`C7` | Compror |
| `O1`-`O4` | OCT (forma `35`) |

O retorno do Santander pode trazer o **segmento I** (alegação do sacado,
manual V11.7, seção 3.6).

## 097 — Credisis

Sem manual. O Analisador usa a G059 e as posições padrão. Nada aqui foi
verificado contra a Credisis.

## 104 — Caixa

O *Manual Operacional CNAB240* da Caixa (v021, 18/09/2018) traz a sua
própria *"TABELA G059 – Código das Ocorrências para Retorno"*, com os mesmos
sentidos da FEBRABAN nos códigos que decidem a baixa: `00` *"Crédito ou
Débito Efetivado"*, `BD` inclusão, `BE` alteração e `BF` exclusão efetuadas
com sucesso. Também admite até cinco ocorrências no campo. O Analisador usa a
G059 da base, o que é coerente.

**Divergência de posição a conferir** (não de código). A config lê o
"seu número" e o "número no banco" em posições que o manual de 2018 dá como
filler ou como outros campos:

| Campo lido pela config | Config | Manual Caixa 2018 |
|---|---|---|
| Seg. A, documento do cliente | 80-92 | **74-79** (A.16, 6 posições); 80-92 é filler (A.17) |
| Seg. A, documento do banco | 135-154 | **135-143** (A.23, 9 posições) |
| Seg. J, documento do cliente | 189-202 | **183-188** (J.22); 189-202 é filler (J.23) |
| Seg. J, documento do banco | 203-222 | **203-211** (J.24); 212-222 é filler |

O template de remessa (`Placeholders/REMESSA-CAIXA.txt`) também grava dados
em 80-92 e 189-202 (este último rotulado `ANTIGO FILLER`). O mais provável é
que a Caixa tenha passado a usar esses fillers depois de 2018 e que a config
esteja certa para o retorno atual. Só um arquivo de retorno real ou um manual
mais novo fecha a questão.

## 237 — Bradesco

Fonte: manual *Pagamento a Fornecedores* v6, jul/2023, nota G059 (p. 89-96).

Adota a G059 e **acrescenta**:

| Código | Significado | Situação |
|---|---|---|
| `5A` | Agendado sob lista de débito | Agendado |
| `5B` | Pagamento não autorizado sob lista de débito | Não efetivado |
| `5C`-`5F`, `5M` | Erros de lista de débito | Rejeitado |
| `5I` | Ordem de pagamento emitida — pagamento realizado nesta data | **Pago** |
| `5J` | OP com data limite vencida | Rejeitado |
| `5T` | Pagamento realizado em contrato na condição de **TESTE** | Informativo |
| `ZA` | Agência/conta do favorecido substituída | Informativo |
| `ZB` | Nome do beneficiário diverge da Receita Federal | Informativo |
| `ZC` / `ZD` | Antecipação total / parcial de valor | Informativo |
| `ZE`-`ZK` | Boleto na CIP (bloqueado, contingência, divergente, já liquidado) | Rejeitado |

## 341 — Itaú

Fonte: manual *SISPAG*, out/2020, nota 8 (p. 47-49). **A tabela substitui a
G059.**

| Situação | Códigos |
|---|---|
| Pago | `00`, `CP` (OP cumprida), `EM` (OP emitida), `FC` / `FD` (pago via Compror/Descompror) |
| Não efetivado | `CE` (cancelado), `NA` (falta de autorização), `SS` (saldo insuficiente / limite diário), `LC` (lote cancelado) |
| Devolvido | `DV` (DOC/TED devolvido), `EX` (OP não sacada) |
| Agendado | `BD` (pagamento agendado), `BE` (agendado com forma alterada para OP) |
| Informativo | `AE` (data alterada), `IR` (pagamento alterado), `LA` (data do lote alterada), `RS`, `PD` (risco sacado) |

Diferenças de significado em relação à FEBRABAN, para os códigos que mais
aparecem:

| Código | FEBRABAN | **Itaú** |
|---|---|---|
| `AE` | Tipo/número de inscrição inválido | **Data de pagamento alterada** |
| `AG` | Agência/conta/DV inválido | **Número do lote inválido** |
| `AI` | Código de segmento inválido | Produto demonstrativo de pagamento não contratado |
| `BE` | Alteração efetuada com sucesso | **Pagamento agendado com forma alterada para OP** |
| `CE` | Código de barras — campo livre inválido | **Pagamento cancelado** |
| `PD` | não consta na G059 da base | Aquisição confirmada (risco sacado) |

Observações do manual (registradas na config):

- Uma OP aparece primeiro como `EM` e só vira `CP` quando o favorecido saca.
  Se não for sacada, volta como `EX`.
- DOC e TED devolvidos chegam com `DV`. A devolução de DOC só é informada se
  ocorrer em até 3 dias úteis; a de TED, no mesmo dia.
- O manual de referência é o de **out/2020**. O validador foi baseado na
  v086 (02/2024), que não está em domínio oficial. Códigos novos da v086 podem
  faltar aqui.

## 748 — Sicredi

Fonte: manual *Pagamento a Fornecedor — CNAB 240 FEBRABAN* V1.4, nota G099
(p. 31-35) e item 7 (p. 25).

Adota a G059. Diferenças:

| Código | Significado no Sicredi |
|---|---|
| `11` | Agência/conta corrente/DV inválido |
| `AA` | Controle inválido — **inclui movimento já processado (arquivo duplicado)** |
| `ZA` | Agência/conta do favorecido substituída (**informativo**) |
| `ZE`-`ZK` | Boleto bloqueado, contingência, beneficiário divergente, já liquidado |

## 756 — Sicoob

Fonte: guia *Importação de arquivos CNAB 240 — Pagamentos* v3.3, nota G059
(p. 43).

Parte da G059, mas **redefine**:

| Código | FEBRABAN | **Sicoob** | Situação |
|---|---|---|---|
| `BF` | Exclusão efetuada com sucesso | **Transação rejeitada por pendência de assinatura** | Rejeitado |
| `PD` | — | **Transação pendente de assinatura** | Bloqueado, **não pago** |
| `BD` | Inclusão efetuada com sucesso | Inclusão efetuada **e agendada** | Agendado |
| `AJ` | Tipo de movimento inválido | Rejeição CNAB — estrutura do registro/lote | Rejeitado |
| `AN` | Conta/DV do favorecido inválido | Tipo de conta do favorecido inválido | Rejeitado |

Um pagamento com `PD` depende de assinatura no Sicoobnet. Se ninguém assinar,
ele volta como `BF`.

Códigos de Pix próprios: `PA`, `PC`, `PE`, `PG`, `PH`, `PI`, `PJ` (chave não
cadastrada no DICT), `PK`.

---

## Efeito no ERP Agrimanager

O manual do ERP (v3.0) só fala de `00` (liquida) e `BD` (nada a fazer). As
diferenças acima importam assim:

- **Só o `00` é baixado automaticamente.** Um Itaú `CP`, um Bradesco `5I` ou um
  Santander `03` indicam pagamento feito e **não** são liquidados pelo ERP.
  Confirme no banco e liquide manualmente. *(Inferência a partir do manual do
  ERP, que cita só o `00`; não testado.)*
- **Sicoob `BF` e `PD`** aparecem como "não processados". Não exclua o
  documento achando que a exclusão já ocorreu: o pagamento está esperando
  assinatura ou foi rejeitado por falta dela.
- **Santander `ZA`/`Z0`-`Z9`** são devoluções: o valor voltou para a conta e o
  título continua em aberto.
