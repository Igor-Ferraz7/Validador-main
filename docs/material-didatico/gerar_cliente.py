"""Gera cliente.html: o rascunho da documentação para clientes.

Parte de index.html (a fonte única) e:
  - pega só os slides que servem ao cliente, na ordem do guia;
  - tira tudo que é interno: selos, notas .so-interno, avisos "a confirmar"
    e rodapés com caminhos do projeto;
  - troca a capa, os separadores e a numeração das partes;
  - aplica os ajustes de texto listados em AJUSTES.

O que ainda depende de decisão aparece em amarelo (classe .rev), para ser
visto na revisão e sair antes da versão final.

Uso: python3 docs/material-didatico/gerar_cliente.py
Depois: node docs/material-didatico/gerar-pdf.js saida.pdf cliente.html
"""
import re
from pathlib import Path

PASTA = Path(__file__).parent
ORIGEM = PASTA / "index.html"
DESTINO = PASTA / "cliente.html"

RODAPE_PADRAO = "AgriManager · Integração Bancária a Pagar · guia do cliente"

# Partes do guia: (número, título, descrição do separador, slides de index.html)
PARTES = [
    ("01", "Fundamentos",
     "O que é a integração bancária a pagar, o que cada banco oferece e como um pagamento sai do ERP e volta como baixa.",
     [5, 6, 7, 8, 9, 10]),
    ("02", "Como funciona o arquivo",
     "De onde vem e para onde vai a remessa, e como ela é organizada por dentro.",
     [12, 13]),
    ("03", "O retorno",
     "O que o banco devolve, como ler as ocorrências e o cuidado que evita pagar duas vezes.",
     [30, 31, 34]),
    ("04", "No AgriManager",
     "As rotinas do ERP, do cadastro dos dados de pagamento à baixa e aos comprovantes.",
     [43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54]),
    ("05", "Dúvidas frequentes",
     "As perguntas que mais aparecem na implantação e no dia a dia.",
     [56, 57, 58, 59, 60]),
]

# Nome da parte no topo de cada slide, pela parte de origem em index.html.
PARTE_TOPO = {
    "1 · Fundamentos": "1 · Fundamentos",
    "2 · O arquivo": "2 · Como funciona o arquivo",
    "3 · O retorno": "3 · O retorno",
    "5 · No AgriManager": "4 · No AgriManager",
    "6 · Dúvidas frequentes": "5 · Dúvidas frequentes",
}

# Rodapés que continuam citando fonte (data ou fonte externa importam ao cliente).
RODAPES = {
    6: "Fim do DOC: FEBRABAN, “Bancos deixarão de oferecer transferências via DOCs até fevereiro de 2024” (04/05/2023) e “Transações via DOC terminam em 15 de janeiro de 2024” (08/01/2024), portal.febraban.org.br.",
    7: "Situação em dezembro de 2026. A disponibilidade pode mudar: confirme com o suporte antes de contratar o serviço no banco.",
    58: "Consultado em dezembro de 2026. Itaú: “Horário de processamento — produção” (transfarq.itau.com.br). Bradesco: Cartilha Multipag 2024. Santander: manual Pagamento a Fornecedores V11.7 (06/2026). Sicredi: Manual de Pagamentos CNAB 240 (07/2024). Os bancos podem mudar os horários sem aviso.",
}

# Marcas de revisão no topo do slide (somem na versão final).
REVISAO = {
    10: "Layout em escolha: 4 modelos",
    13: "Ilustração em escolha: 4 modelos",
    48: "Trocar pelo print da tela",
    50: "Trocar pelo print da tela",
    52: "Trocar pelos prints das telas",
}

# Ajustes de texto: slide -> [(trecho atual, trecho novo)]. Cada trecho tem de existir.
AJUSTES = {
    6: [("O que este material não cobre", "O que este guia não cobre"),
        ("<b>Tarifas, horários de corte e prazos</b>", "<b>Tarifas e prazos</b>")],
    10: [("Nove termos bastam para acompanhar o resto do material e as telas do AgriManager.",
          "Nove termos bastam para acompanhar o resto do guia e as telas do AgriManager.")],
    31: [(re.compile(r'<div class="aviso"[^>]*>.*?</div>\s*</div>', re.S),
          '<div class="aviso" style="margin-top:20px"><span class="ic">!</span><div><b>Alguns bancos usam códigos próprios.</b> '
          'Se aparecer um código que não está aqui, consulte a tabela do seu banco ou o suporte antes de agir.</div></div>')],
    34: [("O próprio manual do ERP avisa: o banco pode devolver uma ocorrência de ajuste e mesmo assim ter debitado o valor.",
          "O banco pode devolver uma ocorrência de ajuste e, mesmo assim, ter debitado o valor.")],
    44: [("O manual do ERP manda combinar os dois com o banco antes de entrar em produção.",
          "Combine os dois com o banco antes de entrar em produção.")],
    47: [("Pelo manual do ERP (v3.0, 2024): <b>", "<b>")],
    57: [("Muitos bancos devolvem dois retornos", "Alguns bancos devolvem dois retornos"),
         # "rejeições já podem aparecer na prévia" não tem fonte: fica só no material interno.
         (re.compile(r'\s*<text[^>]*>rejeições de estrutura ou cadastro</text>\s*<text[^>]*>já podem aparecer aqui.*?</text>', re.S), ""),
         (re.compile(r'<div class="aviso"[^>]*>.*?</div>\s*</div>', re.S),
          '<div class="aviso" style="margin-top:6px;font-size:14px"><span class="ic">!</span><div><b>Cada banco tem o seu jeito.</b> '
          'Pergunte ao seu banco se ele envia prévia, como ela se chama e quando costuma chegar.</div></div>')],
    59: [(" O Sicredi, por exemplo, recusa movimento já processado.", "")],
    60: [('<span class="talvez-c">⚠ Se o campo aceita a linha digitável de 47 dígitos: a confirmar.</span>',
          '<span class="rev">Pendente: confirmar se o campo aceita a linha digitável de 47 dígitos.</span>')],
}

CSS_EXTRA = """
<style>
  .rev { background: #fff3b0; color: #5a4300; border-radius: 4px; padding: 1px 6px; font-weight: 600; }
  .selo.neutro { color: var(--tinta-2); background: var(--papel-2); }
  .selo.rev { padding: 4px 10px; font-size: 12px; }
</style>
"""


def ajustar(n, s):
    for antes, depois in AJUSTES.get(n, []):
        if isinstance(antes, re.Pattern):
            s, k = antes.subn(depois, s, count=1)
        else:
            k = s.count(antes)
            s = s.replace(antes, depois, 1)
        if not k:
            raise SystemExit(f"slide {n}: trecho não encontrado: {antes!r}")
    return s


def limpar(n, s):
    s = ajustar(n, s)
    # "selo interno" também é usado como etiqueta neutra (ex.: Cenário 1).
    s = s.replace('class="selo interno"', 'class="selo neutro"')
    # Notas internas.
    s = re.sub(r'\s*<(span|p) class="so-interno"[^>]*>.*?</\1>', "", s, flags=re.S)
    # Topo: nome da parte renumerado e selos trocados pela marca de revisão.
    def topo(m):
        parte = PARTE_TOPO[m.group(1).strip()]
        rev = f'<span class="selo rev">{REVISAO[n]}</span>' if n in REVISAO else ""
        return f'<div class="topo"><span class="parte">{parte}</span><div class="selos">{rev}</div></div>'
    s, k = re.subn(r'<div class="topo"><span class="parte">(.*?)</span>.*?</div></div>', topo, s, count=1, flags=re.S)
    if not k:
        raise SystemExit(f"slide {n}: topo não encontrado")
    # Rodapé.
    fonte = RODAPES.get(n, RODAPE_PADRAO)
    s, k = re.subn(r'<span class="fonte">.*?</span>', f'<span class="fonte">{fonte}</span>', s, count=1, flags=re.S)
    if not k:
        raise SystemExit(f"slide {n}: rodapé não encontrado")
    return s


CAPA = """<section class="slide capa">
  <div>
    <div class="selos" style="display:flex;gap:8px;margin-bottom:28px">
      <span class="selo" style="background:#fff3b0;color:#5a4300">Rascunho para revisão · v0.1</span>
    </div>
    <h1>Integração Bancária a Pagar</h1>
    <p class="sub">Guia do AgriManager: o que é, como funciona e como usar no dia a dia, da remessa à baixa.</p>
  </div>
  <div class="meta">
    <b>Escopo:</b> pagamentos (contas a pagar). Cobrança, extrato e conciliação ficam de fora.<br>
    <b>Situação das informações:</b> dezembro de 2026
  </div>
</section>
"""


def sumario():
    cartoes = "\n".join(
        f'      <div class="cartao"><div style="font-size:30px;font-weight:800;color:var(--tinta-3)">{num}</div>'
        f'<h3>{titulo}</h3><p>{desc}</p></div>'
        for num, titulo, desc, _ in PARTES
    )
    return f"""<section class="slide">
  <div class="topo"><span class="parte">Neste guia</span><div class="selos"></div></div>
  <h1>Do conceito à rotina, em cinco partes</h1>
  <p class="sub">As partes 1 a 3 explicam o que acontece entre a empresa e o banco. A parte 4 mostra cada rotina no AgriManager. A parte 5 reúne as dúvidas mais comuns.</p>
  <div class="corpo">
    <div class="grade g3">
{cartoes}
    </div>
  </div>
  <div class="rodape"><span class="fonte">{RODAPE_PADRAO}</span><span class="num"></span></div>
</section>
"""


def separador(num, titulo, desc):
    return f"""<section class="slide separador">
  <div class="n">{num}</div>
  <h1>{titulo}</h1>
  <p class="sub">{desc}</p>
</section>
"""


def main():
    html = ORIGEM.read_text(encoding="utf-8")
    slides = re.findall(r'<section class="slide[^"]*".*?</section>\n?', html, re.S)
    inicio = html.index(slides[0])
    fim = html.rindex(slides[-1]) + len(slides[-1])
    cabeca = html[:inicio].replace(
        "<title>Integração Bancária a Pagar — material didático (rascunho)</title>",
        "<title>Integração Bancária a Pagar — guia do cliente (rascunho)</title>",
    ).replace("</head>", CSS_EXTRA + "</head>")

    partes = [CAPA, sumario()]
    for num, titulo, desc, nums in PARTES:
        partes.append(separador(num, titulo, desc))
        partes += [limpar(n, slides[n - 1]) for n in nums]
    saida = cabeca + "\n".join(partes) + html[fim:]

    # Nada interno pode sobrar.
    for proibido in ("docs/consulta", "so-interno", "selo interno", "selo confirmar",
                     "Interno:", "PR 3", "validador", "⚠"):
        if proibido in saida[len(cabeca):]:
            raise SystemExit(f"sobrou conteúdo interno: {proibido!r}")
    DESTINO.write_text(saida, encoding="utf-8")
    print(f"{DESTINO.name}: {saida.count('<section class=\"slide')} páginas")


if __name__ == "__main__":
    main()
