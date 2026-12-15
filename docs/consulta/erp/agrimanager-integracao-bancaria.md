# ERP Agrimanager — Integração Bancária a Pagar

Como o ERP que gera estas remessas opera: onde se informa tipo de serviço e
finalidade, como a remessa é gerada, importada de volta e excluída.

**Fonte:** *Integração Bancária à Pagar – ERP Agrimanager*, Aliare, versão 3.0,
aprovado em 05/08/2024 (`docs/erp/agrimanager-integracao-bancaria-v3.0-2024-08-05.pdf`,
fora do git). As citações de página abaixo são desse PDF.

---

## O que o ERP cobre

O termo da FEBRABAN é *intercâmbio de informações entre Banco e Empresas*,
conhecido como pagamento por arquivo eletrônico; cada banco usa uma
nomenclatura diferente. O ciclo é: o ERP gera a **remessa**, o banco processa e
debita a conta, e devolve um arquivo de **retorno** que o ERP importa para dar
baixa automática. (p. 1)

## Segmentos disponíveis no ERP

| Segmento | Para quê | Restrição de banco |
|---|---|---|
| **A / B** | TED, DOC, transferência entre clientes, crédito em conta corrente e conta salário, PIX | PIX **só** Itaú, Bradesco e Sicredi |
| **J / J-52** | Boletos eletrônicos, do mesmo banco e de outros | — |
| **O** | Concessionárias e tributos **com** código de barras (água, energia, telefonia…) | — |
| **N** | Tributos **sem** código de barras | **só** Itaú e Banco do Brasil |

Tributos aceitos no segmento N (p. 1 e p. 8):

- **Banco do Brasil:** DARF Normal, DARF Simples, GPS, GARE SP.
- **Itaú:** DARF Normal, DARF Simples, GPS, IPVA, DPVAT, GARE SP, FGTS.

> A p. 1 lista para o BB "DARF Normal, DARF Simples, GPS e GARE SP"; a tela da
> p. 8 mostra a mesma lista. As duas batem.

---

## 1. Preparar o título para pagamento

Antes de entrar na remessa, cada título precisa das **Informações de
Pagamento**: Tipo de Serviço, Finalidade e Conta Corrente ou Código de Barras.
A combinação é o que o banco usa para identificar que tipo de pagamento está
sendo feito, e **varia de banco para banco**. (p. 2)

### Três caminhos até a mesma tela

1. Administrativo/Financeiro » Documentos » Movimento de Documentos »
   selecionar o documento » Editar » Parcelas » selecionar a parcela » botão
   direito na coluna **Saldo** » Informações de Pagamento. (p. 3)
2. Administrativo/Financeiro » Financeiro » Movimentação de Títulos »
   Documento » Pagamentos » selecionar o título » duplo clique (redireciona
   para Movimento de Documentos) » Parcelas » botão direito » Informações de
   Pagamento. (p. 4)
3. Administrativo/Financeiro » Financeiro » Bancos/Caixas » selecionar a conta
   configurada » Arquivo » Aviso » Avisos » Remessa/Retorno Bancário » Gerar
   Remessa por Arquivo de Configuração » botão direito no título »
   Informações de Pagamento. (p. 5)

### Três modalidades de pagamento

**1 — Código de Barras.** Informado manualmente ou por leitor óptico. Usado
para boletos (do mesmo banco ou de outros) e tributos **com** código de
barras. (p. 6)

**2 — Conta Corrente.** Carrega a lista de contas bancárias cadastradas para a
Pessoa do título. Usado para DOC, TED, transferências entre contas e PIX. (p. 6)

**3 — Tributo sem código de barras.** Só fica habilitado depois de marcar
**Forma de Pagamento = TRIBUTOS** na aba Parcelas. Abre o grid *Critério de
Seleção* com os campos **Banco** e **Convênio**; o campo Banco oferece apenas
Banco do Brasil e Itaú, e o Convênio lista os tributos de cada um (ver a tabela
acima). (p. 8)

---

## 2. PIX

Regras que o ERP aplica (p. 7):

- A finalidade **PIX Transferência** só é compatível com os tipos de serviço
  **20 – Pagamento Fornecedor** e **98 – Pagamentos Diversos**.
- O serviço **98 só é aceito para transações do Itaú**. Nos demais bancos,
  apenas o **20**.
- O campo **Chave PIX** só é habilitado quando a finalidade é PIX Transferência
  **e** o tipo de pagamento é por conta corrente. Ele exibe as chaves
  cadastradas na conta corrente selecionada, com a chave principal
  pré-selecionada.

### Validação das chaves por tipo

| Tipo | Regra |
|---|---|
| Telefone | Inicia com `+`, seguido de código do país, DDD e celular de 9 dígitos |
| E-mail | Precisa conter `@`; máximo 77 caracteres |
| CPF | 11 números com dígitos verificadores, sem pontos nem traços |
| CNPJ | 14 números com dígitos verificadores, sem pontos nem traços |
| Aleatória | 32 posições hexadecimais em 5 blocos separados por `-`, **informada com os traços** (36 posições no total) |
| Outros | Não exibida para seleção nas Informações de Pagamento |

---

## 3. Liberação de pagamentos

Se a empresa usa a rotina de **Liberação de Pagamentos**, o título precisa
estar liberado para entrar na remessa — enquanto não estiver, ele **não é
apresentado**. (p. 9)

Caminho: Administrativo/Financeiro » Financeiro » Movimentação de Títulos »
Documento » Liberação de Pagamentos.

---

## 4. Geração da remessa

Caminho: Administrativo/Financeiro » Financeiro » Bancos/Caixas » Arquivo »
Aviso » Avisos » Remessa/Retorno Bancário » **Gerar Remessa por Arquivo de
Configuração**. (p. 10)

### Filtros da tela

| Filtro | O que faz |
|---|---|
| Data base | Emissão ou vencimento do documento |
| Período | Período do lançamento |
| Pessoa do documento | `0` = todos, ou o código específico |
| Títulos com informações de pagamento | **Todos** / **Sim** (só os que têm) / **Não** (só os que não têm) |
| Tipo de serviço | Padrão: todos |
| Finalidade | Padrão: todas |
| Grupo unidade de negócio / Unidade de negócio | Padrão: todos / todas |
| **Estrutura do arquivo** | A estrutura da conta a usar. Necessário quando há mais de um banco ou mais de uma conta configurada |
| Banco | Necessário quando há mais de uma conta configurada para o mesmo banco |
| **Convênio** | Para bancos que trabalham com **convênios diferentes por tipo de serviço**. O manual cita o **Sicredi**, onde há um convênio para Pagamento de Fornecedores e outro para Pagamento de Salários |
| Data | Agenda o pagamento em massa: a data informada vira a data de agendamento de todos os documentos |
| Tipos de documento / Forma de pagto. | Padrão: todos / todas |
| **Visualizar títulos na estrutura selecionada** | **Sim** = títulos cujo tipo de serviço e finalidade estão de acordo com o exigido pelo banco (prontos). **Não** = os em desacordo, que precisam ser ajustados antes de gerar |

Com o botão direito dá para marcar e desmarcar todos. Ao clicar em Gerar
Remessa o sistema pede confirmação. (p. 11)

### Salvar o arquivo

O manual recomenda **não alterar o nome do arquivo**: é esse nome que serve de
filtro para excluir a remessa ou um título depois. Recomenda também criar uma
pasta específica para as remessas geradas e outra para os retornos baixados no
Internet Banking. (p. 12)

---

## 5. Importação do retorno

Caminho: mesma trilha » **Importar Retorno de Remessa Bancária**. Selecionar a
conta bancária e o diretório do arquivo, Aplicar, depois **Buscar
Lançamentos** — carregam os títulos processados e os não processados. (p. 13-14)

### As duas ocorrências que importam

| Código | Significado | Efeito no ERP |
|---|---|---|
| **BD** | Inclusão efetuada com sucesso | Vem geralmente na **prévia**: o título foi processado mas **ainda não foi debitado** da conta. Ação: nada a fazer |
| **00** | Crédito ou débito efetuado | O pagamento deu certo e foi debitado. O ERP **liquida** o documento ao importar o retorno |

As demais são **ocorrências de atenção**: exigem ajustar o documento ou o
cadastro da pessoa. (p. 15)

> **O manual do ERP descreve a tabela FEBRABAN.** Em alguns bancos os códigos
> mudam: no Itaú, `BD` é *pagamento agendado* e um pagamento feito pode voltar
> como `CP` ou `EM`, não `00`; no Sicoob, `BF` é *rejeitado por pendência de
> assinatura* e `PD` é *pendente de assinatura*; no Santander, `ZA` e `Z0`-`Z9`
> são devoluções. Como o ERP só baixa o `00`, esses casos ficam em "não
> processados" e pedem conferência no banco. Detalhes em
> [`../comum/retorno-por-banco.md`](../comum/retorno-por-banco.md).

> **Armadilha que o próprio manual aponta:** o banco pode devolver uma
> ocorrência de ajuste **e mesmo assim ter debitado o valor**. Antes de
> reenviar, confira no gerenciador financeiro do banco se o valor saiu. Se
> saiu, exclua o documento da remessa e faça a liquidação manual no ERP. (p. 15)

Ao clicar em **Realizar Baixa**, o sistema liquida os documentos com ocorrência
`00`. A tela *Status do Processamento* mostra em cima os **registros
processados** e embaixo os **não processados**, com a observação e a ação
sugerida. (p. 16)

Exemplos de ação vistos na tela (p. 16):

| Ocorrência | Ação |
|---|---|
| `BD` – Inclusão efetuada com sucesso | Nada a fazer |
| `AG` – Agência/conta corrente/DV inválido | Ajuste manual |
| `AP` – Data de lançamento inválida | Ajuste manual |
| `AZ` – Código/nome do banco depositário | Ajuste manual |
| `BL` – Valor da parcela inválido | Ajuste manual |

---

## 6. Exclusão da remessa

Caminho: mesma trilha » **Excluir Remessa de Pagamento**. (p. 17)

Dois cenários (p. 2 e p. 17):

1. A remessa foi gerada e faltou um título — exclui-se a remessa inteira para
   poder incluir o que faltou.
2. O retorno chegou e um título não foi pago — exclui-se aquele título da
   remessa para corrigir conforme a orientação do banco e incluir em outra
   remessa, ou para dar baixa manual.

Observações do manual:

- A conta em que a remessa foi gerada precisa estar selecionada.
- O filtro é o **nome do arquivo gerado**.
- Botão direito marca e desmarca todos.

> **Excluir a remessa no ERP não apaga o arquivo `.TXT`/`.REM` do computador** —
> apaga só os registros dentro do ERP. O arquivo precisa ser excluído à mão,
> para não ser enviado ao banco por engano. (p. 2)

---

## 7. Relatórios e comprovantes

**Relação de Remessa e Retorno** — Administrativo/Financeiro » Financeiro »
Consultas/Relatórios » Relação de Remessa e Retorno. Mostra as remessas geradas
por banco/conta e os títulos dentro delas. Serve para **descobrir o nome do
arquivo** quando ele não está mais no disco e é preciso excluir a remessa. (p. 18)

No botão Imprimir há duas saídas (p. 19):

- **Relação de Remessa/Retorno** — lista as remessas com a situação.
- **Impressão da Remessa Bancária** ("Análise da Remessa") — lista os títulos
  de uma remessa selecionada, com ocorrência, autenticação bancária e a ação
  executada pelo ERP.

**Comprovantes**, por dois caminhos:

1. No ato da importação do retorno, pelo botão **Imprimir** da tela Status do
   Processamento: traz o comprovante individual de cada título processado, com
   a autenticação, quando o banco disponibiliza. (p. 20)
2. Bancos/Caixas » Arquivo » Aviso » Imprimir » **Comprovante de Pagamento -
   Remessa Bancária**. Só imprime comprovantes de títulos liquidados via
   remessa bancária, e os títulos já precisam ter sido baixados pelo retorno.
   Exige preencher os filtros corretamente, principalmente a Unidade de
   Negócio. (p. 21)

---

## 8. Homologação com o banco

O manual recomenda esclarecer com o banco, antes de entrar em produção (p. 9):

- Se há **horário limite** para envio da remessa no dia, e se aceita envio à
  tarde ou só pela manhã.
- Qual o **tempo de retorno**: no mesmo dia ou só no dia seguinte.

Os dois variam de banco para banco.

---

## Onde isto encosta no projeto

- As tabelas completas de **tipo de serviço e finalidade homologados por
  banco** estão em [`configs/servicos.js`](../../../configs/servicos.js) e
  aparecem no quadro de cada validador e do Preenchedor.
- O filtro **Convênio** da tela de geração explica por que o Sicredi precisa de
  convênios distintos por tipo de serviço — ver
  [`bancos/748-sicredi.md`](../bancos/748-sicredi.md).
- As ocorrências de retorno que o ERP exibe são as do próprio layout CNAB;
  a tabela está em
  [`comum/tabelas-codigos-de-retorno.md`](../comum/tabelas-codigos-de-retorno.md).
