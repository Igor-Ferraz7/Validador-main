# Como este projeto funciona

As três peças do repositório e o formato `.srb`, que é o que amarra tudo.

---

## As três peças

| Peça | Arquivos | Para quê |
|---|---|---|
| **Validador** | `Validador_CNAB240.html` + `validadores/<código>-<banco>.js` | Recebe um arquivo pronto e aponta campo a campo o que está fora do layout do banco |
| **Preenchedor** | `Preenchedor_SRB.html` + `Placeholders/*` + `configs/<banco>.js` | Pega um template `.srb` e preenche os dados do cliente, gerando o arquivo estrutural |
| **Analisador de retorno** | `Retorno_CNAB240.html` + `configs/retorno-*.js` | Lê o arquivo de retorno do banco e traduz as ocorrências |

O validador é **um só**: ele lê o código do banco no header do arquivo e
carrega o módulo de regras correspondente em `validadores/`. Os antigos
`Validador_CNAB240_<Banco>.html` continuam no repositório apenas como
redirecionamentos, para não quebrar links salvos.

Há **6 módulos de regras** (BB, Santander, Bradesco, Itaú, Sicoob, Sicredi) e
**8 templates** no Preenchedor — Caixa e Credisis têm template mas não têm
regras de validação, porque [falta o manual](../bancos/104-caixa.md).

---

## O formato `.srb`

Cada linha descreve **um campo** de **um registro**, com 11 colunas separadas
por `|`. A legenda está no cabeçalho de cada template:

```
|REG|TIPO|POS_INI|POS_FIM|ALINHA|CHAR_PAD|CASA_DEC|MULT|CAMPO|FIXO|VALOR|
  1    2      3       4      5        6        7     8     9     10    11
```

| Col. | Nome | Conteúdo |
|---|---|---|
| 1 | Tipo de registro | `HA`, `HL`, `SA`, `SB`, `SJ`, `JJ`, `TL`, `TA`… |
| 2 | Tipo de campo | `S` = string, `N` = numérico, `T` = contador |
| 3-4 | Posição inicial e final | dentro das 240 posições |
| 5 | Completa à esquerda ou direita | `E` ou `D` |
| 6 | Caractere que completa | `0` ou espaço |
| 7 | Casas decimais | |
| 8 | Multiplicador | |
| 9 | Nome do campo | |
| 10 | **Valor fixo?** | `S` = a coluna 11 é o valor literal. `N` = **o motor preenche**; a coluna 11 é só descrição |
| 11 | Valor ou descrição | |

### Duas regras que não são óbvias

**A coluna 10 decide quem preenche.** `S` significa que a coluna 11 vai
literalmente para o arquivo. `N` significa que quem preenche é o motor do
Preenchedor em tempo de execução — data, hora, contadores, sequenciais — e a
coluna 11 é texto para humano ler.

> As decisões de `N` vêm do desenvolvimento e **não são alteradas** neste
> repositório, mesmo quando parecem inconsistentes (ver as pendências em
> [`../bancos/001-banco-do-brasil.md`](../bancos/001-banco-do-brasil.md)).

**Alinhamento + caractere de preenchimento dizem se o campo é numérico.**
Campo numérico usa `E` + `0` (zeros à esquerda); campo alfanumérico usa `D` +
espaço (espaços à direita). Dá para classificar um campo sem abrir o manual.

---

## Os tokens `<Campo_InsertIA>`

O Preenchedor substitui, por texto puro, cada ocorrência de um token pelo que
o usuário digitou.

- **O limite de tamanho é a menor largura entre todas as ocorrências** do
  token no template. Se `<Convenio_InsertIA>` aparece num campo de 9 e noutro
  de 20 posições, o limite é 9.
- A saída preserva os bytes: o arquivo é montado como string binária latin1,
  e o `.gitattributes` tem `Placeholders/** -text` para o CRLF não ser
  convertido. O arquivo gerado precisa ser **idêntico ao template**, byte a
  byte, fora os tokens.

> Consequência prática: **nunca edite um `.srb` com `sed -i`** — ele destrói o
> CRLF. Use PowerShell (`ReadAllText` / `Replace` / `WriteAllText`) ou leitura
> binária latin1.

---

## Nenhum dado de cliente nos templates

Os templates são **estruturais**: toda posição que identificaria uma empresa
real traz um token, nunca um valor. O repositório é público e publicado pelo
GitHub Pages.

Isso é **verificado automaticamente**. O
[`tools/gerar-templates.ps1`](../../../tools/gerar-templates.ps1) percorre cada
linha e falha a geração se encontrar um campo de identificação
(`Inscricao`, `TipoInscricao`, `NomeEmpresa`, `Agencia`, `DVAgencia`,
`CtaBanc`, `DVBanc`, `Convenio`, `NContBCO`, `OpConta`, `SacadorAvalista`,
`Cedente`, `CPFCNPJ`) com **`FIXO=S` e valor que não seja token nem
zeros/brancos**:

```
<banco>: campo de identificação com valor fixo em vez de token — dado de cliente?
  linha 55: |HL|S|33|41|E|0|0|0|Convenio|S|123456789|
Troque o valor por <Campo_InsertIA> antes de versionar.
```

Arquivos reais de cliente podem ser recebidos para tokenização, mas **não
entram no repositório sem passar por isso**.

---

## Ferramentas

| Script | Para quê |
|---|---|
| `tools/gerar-templates.ps1` | Gera `templates/templates.js` a partir de `Placeholders/`, conferindo reconstrução byte a byte e rodando a trava de dados de cliente |
| `tools/baixar-docs.ps1` | Baixa os manuais, confere SHA-256 contra `docs/cnab/catalogo.js` e extrai o `.txt` (requer `pdftotext`) |
| `tools/baixar-docs.ps1 -Verificar` | Só checa se algum banco publicou versão nova, sem baixar |

Rode da raiz:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File tools/gerar-templates.ps1
```

> **Armadilha do PowerShell 5.1:** ele lê `.ps1` sem BOM como ANSI, e caminhos
> com acento quebram. Se um script falhar com "arquivo não encontrado" num
> caminho acentuado, o problema é esse — o arquivo precisa de BOM UTF-8.

---

## Skills

| Skill | Para quê |
|---|---|
| `consultar-cnab` | Responder perguntas de layout e particularidades a partir desta base (`docs/consulta/`) |
| `auditar-cnab` | Comparar o **código** (validador, template, config) com o **manual** do banco e apontar divergências com evidência dos dois lados |

A diferença: `consultar-cnab` responde *"como é?"*; `auditar-cnab` responde
*"o que implementamos está certo?"*. A segunda abre o manual e o código; a
primeira só lê os `.md`.
