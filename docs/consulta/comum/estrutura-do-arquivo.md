# Estrutura do arquivo CNAB 240 (padrão FEBRABAN)

A espinha dorsal que todos os bancos compartilham: hierarquia dos registros e
o layout dos headers e trailers. O que cada banco faz de diferente está em
[`../bancos/`](../bancos/).

**Fonte:** *Padrão FEBRABAN 240 Posições*, versão **10.11 de 31/07/2023**
(`docs/cnab/febraban/febraban-cnab240-v10.11.pdf`). Números de linha abaixo
referem o `.txt` extraído.

> **Cuidado com a versão.** A capa do PDF diz "Versão 10.11 – 31/07/2023", mas
> **as 231 páginas trazem "V10.9" no rodapé** — a FEBRABAN não atualizou o
> template de rodapé. A versão correta é a da capa: **10.11**. Não use o
> rodapé para identificar a versão de um manual FEBRABAN.

---

## Hierarquia

Todo registro tem exatamente **240 posições**. O tipo de registro está sempre
na **posição 8**.

```
Header de Arquivo            (tipo 0)   ─ uma vez
  Header de Lote             (tipo 1)   ─┐
    Registros Detalhe        (tipo 3)    │ repete por lote
    Trailer de Lote          (tipo 5)   ─┘
  ... outros lotes ...
Trailer de Arquivo           (tipo 9)   ─ uma vez
```

(linhas 464-493)

Um **lote** agrupa pagamentos do mesmo **tipo de serviço** e da mesma **forma
de lançamento** — os dois ficam no header do lote (posições 10-11 e 12-13).
Pagar fornecedores por TED e boletos no mesmo arquivo significa **dois lotes**,
não um.

Dentro do lote, os registros detalhe são identificados pelo **código de
segmento** na **posição 14**:

| Segmento | Conteúdo | Detalhe em |
|---|---|---|
| `A` | Crédito em conta, TED, DOC, PIX transferência | [segmento-a-e-b.md](segmento-a-e-b.md) |
| `B` | Complemento do A: endereço do favorecido ou chave PIX | [segmento-a-e-b.md](segmento-a-e-b.md) |
| `C` | Complemento opcional do A | — |
| `J` | Pagamento de boleto (título de cobrança) | [segmento-j-e-j52.md](segmento-j-e-j52.md) |
| `J-52` | Complemento do J: sacado, beneficiário, sacador avalista | [segmento-j-e-j52.md](segmento-j-e-j52.md) |
| `N` | Tributos **sem** código de barras | [segmento-n-e-o.md](segmento-n-e-o.md) |
| `O` | Concessionárias e tributos **com** código de barras | [segmento-n-e-o.md](segmento-n-e-o.md) |
| `W` | Informações complementares | — |
| `Z` | Autenticação do pagamento (retorno) | — |

---

## Header de Arquivo (tipo 0)

(linhas 651-722)

| Nº | Campo | Posições | Tam. | Formato | Conteúdo |
|---|---|---|---|---|---|
| 01.0 | Código do Banco na Compensação | 1-3 | 3 | Num | código do banco |
| 02.0 | Lote de Serviço | 4-7 | 4 | Num | `0000` |
| 03.0 | Tipo de Registro | 8 | 1 | Num | `0` |
| 04.0 | Uso Exclusivo FEBRABAN/CNAB | 9-17 | 9 | Alfa | brancos |
| 05.0 | Tipo de Inscrição da Empresa | 18 | 1 | Num | ver G005 |
| 06.0 | Número de Inscrição da Empresa | 19-32 | 14 | Num | CPF/CNPJ |
| 07.0 | **Código do Convênio no Banco** | 33-52 | 20 | Alfa | **cada banco subdivide este campo de um jeito** |
| 08.0 | Agência Mantenedora da Conta | 53-57 | 5 | Num | |
| 09.0 | Dígito Verificador da Agência | 58 | 1 | Alfa | |
| 10.0 | Número da Conta Corrente | 59-70 | 12 | Num | |
| 11.0 | Dígito Verificador da Conta | 71 | 1 | Alfa | |
| 12.0 | Dígito Verificador da Ag/Conta | 72 | 1 | Alfa | |
| 13.0 | Nome da Empresa | 73-102 | 30 | Alfa | |
| 14.0 | Nome do Banco | 103-132 | 30 | Alfa | |
| 15.0 | Uso Exclusivo FEBRABAN/CNAB | 133-142 | 10 | Alfa | brancos |
| 16.0 | Código Remessa / Retorno | 143 | 1 | Num | `1`=remessa, `2`=retorno |
| 17.0 | Data de Geração do Arquivo | 144-151 | 8 | Num | DDMMAAAA |
| 18.0 | Hora de Geração do Arquivo | 152-157 | 6 | Num | HHMMSS |
| 19.0 | Número Sequencial do Arquivo (NSA) | 158-163 | 6 | Num | |
| 20.0 | Nº da Versão do Layout do Arquivo | 164-166 | 3 | Num | `103` |
| 21.0 | Densidade de Gravação do Arquivo | 167-171 | 5 | Num | |
| 22.0 | Para Uso Reservado do Banco | 172-191 | 20 | Alfa | |
| 23.0 | Para Uso Reservado da Empresa | 192-211 | 20 | Alfa | |
| 24.0 | Uso Exclusivo FEBRABAN/CNAB | 212-240 | 29 | Alfa | brancos |

> **O campo 07.0 é a principal fonte de divergência entre bancos.** A FEBRABAN
> reserva 20 posições genéricas; cada banco decide o que colocar nelas. O BB
> divide em quatro pedaços, o Santander monta um código composto com a agência
> dentro, a Caixa nem usa a mesma faixa. Antes de preencher, consulte o arquivo
> do banco em [`../bancos/`](../bancos/).

---

## Header de Lote (tipo 1)

(linhas 926-1000)

| Nº | Campo | Posições | Tam. | Formato | Conteúdo |
|---|---|---|---|---|---|
| 01.1 | Código do Banco na Compensação | 1-3 | 3 | Num | |
| 02.1 | Lote de Serviço | 4-7 | 4 | Num | número do lote |
| 03.1 | Tipo de Registro | 8 | 1 | Num | `1` |
| 04.1 | Tipo da Operação | 9 | 1 | Alfa | `C` = crédito |
| 05.1 | **Tipo do Serviço** | 10-11 | 2 | Num | ver [tabelas-tipos-servico-e-formas.md](tabelas-tipos-servico-e-formas.md) |
| 06.1 | **Forma de Lançamento** | 12-13 | 2 | Num | idem |
| 07.1 | Nº da Versão do Layout do Lote | 14-16 | 3 | Num | `046` |
| 08.1 | Uso Exclusivo FEBRABAN/CNAB | 17 | 1 | Alfa | brancos |
| 09.1 | Tipo de Inscrição da Empresa | 18 | 1 | Num | |
| 10.1 | Número de Inscrição da Empresa | 19-32 | 14 | Num | |
| 11.1 | **Código do Convênio no Banco** | 33-52 | 20 | Alfa | mesma subdivisão do header de arquivo |
| 12.1 | Agência Mantenedora da Conta | 53-57 | 5 | Num | |
| 13.1 | Dígito Verificador da Agência | 58 | 1 | Alfa | |
| 14.1 | Número da Conta Corrente | 59-70 | 12 | Num | |
| 15.1 | Dígito Verificador da Conta | 71 | 1 | Alfa | |
| 16.1 | Dígito Verificador da Ag/Conta | 72 | 1 | Alfa | |
| 17.1 | Nome da Empresa | 73-102 | 30 | Alfa | |
| 18.1 | Mensagem (Informação 1) | 103-142 | 40 | Alfa | |
| 19.1 | Logradouro | 143-172 | 30 | Alfa | |
| 20.1 | Número do Local | 173-177 | 5 | Num | |
| 21.1 | Complemento (casa, apto, sala) | 178-192 | 15 | Alfa | |
| 22.1 | Nome da Cidade | 193-212 | 20 | Alfa | |
| 23.1 | CEP | 213-217 | 5 | Num | |
| 24.1 | Complemento do CEP | 218-220 | 3 | Alfa | |
| 25.1 | Sigla do Estado | 221-222 | 2 | Alfa | |
| 26.1 | Indicativo da Forma de Pagamento do Serviço | 223-224 | 2 | Num | |
| 27.1 | Uso Exclusivo FEBRABAN/CNAB | 225-230 | 6 | Alfa | brancos |
| 28.1 | Códigos das Ocorrências p/ Retorno | 231-240 | 10 | Alfa | ver [tabelas-codigos-de-retorno.md](tabelas-codigos-de-retorno.md) |

O bloco **convênio + agência + conta (33-72)** é **idêntico** ao do header de
arquivo. Quem errar lá erra aqui também.

---

## Trailer de Lote (tipo 5)

(linhas 1184-1210)

| Nº | Campo | Posições | Tam. | Formato | Conteúdo |
|---|---|---|---|---|---|
| 01.5 | Código do Banco na Compensação | 1-3 | 3 | Num | |
| 02.5 | Lote de Serviço | 4-7 | 4 | Num | |
| 03.5 | Tipo de Registro | 8 | 1 | Num | `5` |
| 04.5 | Uso Exclusivo FEBRABAN/CNAB | 9-17 | 9 | Alfa | brancos |
| 05.5 | Quantidade de Registros do Lote | 18-23 | 6 | Num | **inclui** header e trailer do lote |
| 06.5 | Somatória dos Valores | 24-41 | 18 | Num (16,2) | |
| 07.5 | Somatória de Quantidade de Moedas | 42-59 | 18 | Num (13,5) | |
| 08.5 | Número Aviso de Débito | 60-65 | 6 | Num | |
| 09.5 | Uso Exclusivo FEBRABAN/CNAB | 66-230 | 165 | Alfa | brancos |
| 10.5 | Códigos das Ocorrências para Retorno | 231-240 | 10 | Alfa | |

---

## Trailer de Arquivo (tipo 9)

(linhas 723-745)

| Nº | Campo | Posições | Tam. | Formato | Conteúdo |
|---|---|---|---|---|---|
| 01.9 | Código do Banco na Compensação | 1-3 | 3 | Num | |
| 02.9 | Lote de Serviço | 4-7 | 4 | Num | `9999` |
| 03.9 | Tipo de Registro | 8 | 1 | Num | `9` |
| 04.9 | Uso Exclusivo FEBRABAN/CNAB | 9-17 | 9 | Alfa | brancos |
| 05.9 | Quantidade de Lotes do Arquivo | 18-23 | 6 | Num | |
| 06.9 | Quantidade de Registros do Arquivo | 24-29 | 6 | Num | **todos** os registros, headers e trailers inclusive |
| 07.9 | Qtde de Contas p/ Conciliação (Lotes) | 30-35 | 6 | Num | |
| 08.9 | Uso Exclusivo FEBRABAN/CNAB | 36-240 | 205 | Alfa | brancos |

---

## Erros clássicos de contagem

Os dois campos de totalização são a causa mais comum de rejeição do arquivo
inteiro:

- **05.5 Quantidade de Registros do Lote** conta o header de lote e o trailer
  de lote, não só os detalhes.
- **06.9 Quantidade de Registros do Arquivo** conta **tudo**, inclusive o
  header e o trailer do arquivo.
- **06.5 Somatória dos Valores** soma os valores de pagamento daquele lote, com
  2 casas decimais implícitas e sem separador.
