---
name: consultar-cnab
description: Responde perguntas sobre CNAB 240 lendo a base de consulta em docs/consulta — posições e layout de campos, headers, trailers e segmentos (A, B, J, J-52, N, O), tipos de serviço, formas de lançamento, finalidades, códigos de ocorrência de retorno, e as particularidades de cada banco (Banco do Brasil, Santander, Bradesco, Itaú, Caixa, Credisis, Sicredi, Sicoob) como convênio, agência, conta, PIX, TED e tributos. Use também para dúvidas sobre o ERP Agrimanager (gerar, excluir e importar remessa, informações de pagamento, comprovantes) e sobre o formato .srb e os templates deste projeto. Use sempre que a pergunta for "como é/onde fica/o que significa/o banco X aceita" — mesmo sem citar CNAB.
---

# Consultar CNAB 240

A base em `docs/consulta/` existe para responder sem reabrir manual em PDF.
Cada arquivo é autocontido — **leia só o que a pergunta pede**, normalmente
um, no máximo dois.

## Roteiro: pergunta → arquivo

| Se a pergunta é sobre | Leia |
|---|---|
| Um **banco específico** (convênio, conta, o que ele aceita, o que tem de diferente) | `docs/consulta/bancos/<código>-<nome>.md` |
| Hierarquia de registros, header/trailer de **arquivo** ou de **lote**, contagem de registros, arquivo rejeitado inteiro | `docs/consulta/comum/estrutura-do-arquivo.md` |
| TED, DOC, crédito em conta, **PIX transferência**, endereço do favorecido, chave PIX | `docs/consulta/comum/segmento-a-e-b.md` |
| **Boleto**, código de barras, linha digitável, sacador avalista, pagador/beneficiário | `docs/consulta/comum/segmento-j-e-j52.md` |
| **Tributos**, DARF, GPS, GARE, IPVA, DPVAT, FGTS, concessionárias, código de barras de tributo | `docs/consulta/comum/segmento-n-e-o.md` |
| **Tipo de serviço**, forma de lançamento, tipo de operação, finalidade de TED, câmara centralizadora | `docs/consulta/comum/tabelas-tipos-servico-e-formas.md` |
| Um **código de retorno** (`00`, `BD`, `AG`, `AF`, `TA`…), o que o banco respondeu, por que não baixou | `docs/consulta/comum/retorno-por-banco.md` **primeiro** (o banco pode usar tabela própria), depois `docs/consulta/comum/tabelas-codigos-de-retorno.md` |
| **ERP Agrimanager**: gerar/excluir/importar remessa, informações de pagamento, liberação, comprovantes, relatórios | `docs/consulta/erp/agrimanager-integracao-bancaria.md` |
| Formato **`.srb`**, tokens `<Campo_InsertIA>`, colunas do template, trava de dados de cliente, scripts | `docs/consulta/projeto/como-o-sistema-funciona.md` |
| Não está claro em qual cai | `docs/consulta/INDICE.md` |

Códigos dos bancos: `001` Banco do Brasil · `033` Santander · `097` Credisis ·
`104` Caixa · `237` Bradesco · `341` Itaú · `748` Sicredi · `756` Sicoob.

**Pergunta comparativa** ("e no Santander?", "qual a diferença entre X e Y")
→ leia os dois arquivos de banco. Não tente responder de memória a partir de
um só.

## Como responder

1. **Cite a fonte.** Cada página traz manual, versão e linha/item. Leve isso
   para a resposta — é o que distingue a base de um palpite.
2. **Respeite os avisos.** Onde a página marca ambiguidade, incerteza ou
   divergência entre manual e implementação, **repasse isso ao usuário** em
   vez de escolher um lado em silêncio.
3. **Credisis (097) não tem manual; o da Caixa (104) é de 2018.** Na
   Credisis, o que existe vem do template real: se a pergunta for além dele,
   a resposta é "não sei, falta o manual". Na Caixa, o manual não traz PIX
   nem os campos que o template usa em 80-92 e 189-202. Nunca complete com o
   padrão FEBRABAN como se fosse o do banco.
4. **Se a base não cobre, diga.** Não invente posição, código nem domínio. As
   saídas possíveis:
   - a resposta está no manual mas não na base → abrir o `.txt` em
     `docs/cnab/<pasta>/` e, depois de responder, **propor acrescentar à
     base**;
   - a pergunta é "o que implementamos está certo?" → é trabalho da skill
     **`auditar-cnab`**, não desta;
   - não há manual (Credisis) ou o manual não cobre (PIX na Caixa) → dizer
     que falta a fonte.

## Não faça

- Não leia os `.txt` dos manuais por padrão: têm de 100 a 600 KB e a base
  existe justamente para evitar isso. Só abra quando a base não cobrir.
- Não leia a pasta inteira. Um arquivo por pergunta resolve quase sempre.
- Não misture bancos. A tentação de responder "no Santander deve ser igual ao
  BB" é exatamente o erro que esta base evita: os oito tratam o campo de
  convênio de oito jeitos diferentes.

## Quando a base estiver errada ou incompleta

Se o usuário apontar um erro, ou se você encontrar divergência entre a base e
o manual, **corrija o `.md`** citando a fonte nova — e avise o que mudou. A
base só serve enquanto for confiável.
