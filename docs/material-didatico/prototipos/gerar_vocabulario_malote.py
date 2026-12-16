"""Protótipos: 4 modelos para "As palavras que vão aparecer" e 4 para "Arquivo, lotes e detalhes".
Uso: python3 docs/material-didatico/prototipos/gerar_vocabulario_malote.py
"""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, '..')
TINTA, CINZA = '#1b1a17', '#7a756a'
VERDE, AZUL, AMBAR, ROXO, VERM = '#1d6b4f', '#0b5cad', '#8f5b00', '#5b3fa0', '#b3202c'
VERDE_BG, AZUL_BG, AMBAR_BG, ROXO_BG = '#e3f1ea', '#e4eef9', '#fcf1d8', '#ece7f8'


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;')


# ------------------------------------------------------------------ os 9 termos
T = {
    'homologacao': ('Homologação', 'Fase de testes com o banco antes de valer. É quando se combinam horários e prazos.'),
    'convenio': ('Convênio', 'Código do contrato do serviço com o banco. Não é a conta. O Itaú não usa.'),
    'servico': ('Tipo de serviço e finalidade', 'Dois códigos que dizem ao banco que pagamento é: por exemplo, fornecedor por TED.'),
    'remessa': ('Remessa', 'Arquivo que o AgriManager gera com os pagamentos a fazer. Vai da empresa para o banco.'),
    'lote': ('Lote', 'Grupo de pagamentos do mesmo tipo dentro da remessa. TED e boletos ficam em lotes separados.'),
    'favorecido': ('Favorecido', 'Quem recebe: fornecedor, funcionário, órgão público ou concessionária.'),
    'previa': ('Prévia (pré-retorno)', 'Retorno que pode chegar antes do débito, dizendo o que o banco aceitou ou agendou.'),
    'retorno': ('Retorno', 'Arquivo que o banco devolve com o resultado de cada pagamento. O AgriManager importa e dá baixa.'),
    'ocorrencia': ('Ocorrência', 'Código de dois caracteres no retorno, um por título. 00 é pago; os outros explicam o que houve.'),
}
GRUPOS = [
    ('Antes de começar', 'o contrato com o banco', AMBAR, AMBAR_BG, ['homologacao', 'convenio', 'servico']),
    ('Na ida', 'o arquivo que a empresa envia', VERDE, VERDE_BG, ['remessa', 'lote', 'favorecido']),
    ('Na volta', 'a resposta do banco', AZUL, AZUL_BG, ['previa', 'retorno', 'ocorrencia']),
]


def quebra(txt, n):
    linhas, atual = [], ''
    for p in txt.split():
        if len(atual) + len(p) + 1 > n:
            linhas.append(atual)
            atual = p
        else:
            atual = (atual + ' ' + p).strip()
    linhas.append(atual)
    return linhas


def textos(x, y, linhas, fs=13, cor='#4a4740', passo=17, anchor='start', peso=400):
    return ''.join(f'<text x="{x}" y="{y+i*passo}" font-size="{fs}" fill="{cor}" text-anchor="{anchor}" font-weight="{peso}">{esc(l)}</text>' for i, l in enumerate(linhas))


# ------------------------------------------------------------------ vocabulário
def v1():
    cols = []
    for i, (g, sub, cor, bg, ks) in enumerate(GRUPOS):
        itens = ''.join(f'<div style="background:#fff;border-radius:10px;padding:12px 14px;border:1px solid {cor}33"><h3 style="color:{cor};font-size:16px">{T[k][0]}</h3><p style="font-size:14px;line-height:1.42;margin-top:4px">{T[k][1]}</p></div>' for k in ks)
        seta = '' if i == 2 else f'<div style="position:absolute;right:-21px;top:50%;width:0;height:0;border-left:14px solid {cor};border-top:12px solid transparent;border-bottom:12px solid transparent;transform:translateY(-50%)"></div>'
        cols.append(f'<div style="position:relative;background:{bg};border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:10px"><div><div style="font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:{cor}">{i+1} · {g}</div><div style="font-size:13px;color:#4a4740">{sub}</div></div>{itens}{seta}</div>')
    return f'<div class="grade g3" style="gap:28px">{"".join(cols)}</div>', 'Agrupado pelo momento do ciclo', 'Os nove termos em três colunas, na ordem em que aparecem: antes de começar, na ida do arquivo e na volta. A seta reforça a sequência.'


def v2():
    o = [f'<svg viewBox="0 0 1136 450" width="1136" height="450">']
    cx, cy = 568, 205
    pos = {  # posição de cada folha (x, y) do canto superior esquerdo, caixa 250 x 74
        'homologacao': (0, 10), 'convenio': (0, 104), 'servico': (0, 198),
        'remessa': (213, 350), 'lote': (453, 350), 'favorecido': (693, 350),
        'previa': (886, 10), 'retorno': (886, 104), 'ocorrencia': (886, 198),
    }
    ramos = {'Antes de começar': (330, 120), 'Na ida': (568, 300), 'Na volta': (806, 120)}
    for g, sub, cor, bg, ks in GRUPOS:
        rx, ry = ramos[g]
        o.append(f'<path d="M{cx} {cy} L{rx} {ry}" stroke="{cor}" stroke-width="4" stroke-linecap="round"/>')
        for k in ks:
            x, y = pos[k]
            w = 250 if g != 'Na ida' else 230
            ax = x + w if g == 'Antes de começar' else (x if g == 'Na volta' else x + w / 2)
            ay = y + 37 if g != 'Na ida' else y
            o.append(f'<path d="M{rx} {ry} C {(rx+ax)/2} {ry}, {(rx+ax)/2} {ay}, {ax} {ay}" fill="none" stroke="{cor}" stroke-width="2" stroke-opacity=".7"/>')
    for g, sub, cor, bg, ks in GRUPOS:
        rx, ry = ramos[g]
        o.append(f'<rect x="{rx-80}" y="{ry-20}" width="160" height="40" rx="20" fill="{cor}"/><text x="{rx}" y="{ry+5}" text-anchor="middle" fill="#fff" font-size="14" font-weight="800">{g}</text>')
        for k in ks:
            x, y = pos[k]
            nome, d = T[k]
            if g == 'Na ida':
                o.append(f'<rect x="{x}" y="{y}" width="230" height="88" rx="10" fill="{bg}" stroke="{cor}"/>')
                o.append(f'<text x="{x+12}" y="{y+22}" font-size="14" font-weight="800" fill="{cor}">{esc(nome)}</text>')
                o.append(textos(x + 12, y + 40, quebra(d, 35), fs=11.5, passo=14.5))
            else:
                o.append(f'<rect x="{x}" y="{y}" width="250" height="74" rx="10" fill="{bg}" stroke="{cor}"/>')
                o.append(f'<text x="{x+12}" y="{y+22}" font-size="14" font-weight="800" fill="{cor}">{esc(nome)}</text>')
                o.append(textos(x + 12, y + 40, quebra(d, 38), fs=11.5, passo=14.5))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="{TINTA}"/><text x="{cx}" y="{cy-4}" text-anchor="middle" fill="#fff" font-size="16" font-weight="800">Integração</text><text x="{cx}" y="{cy+16}" text-anchor="middle" fill="#fff" font-size="16" font-weight="800">bancária</text>')
    o.append('</svg>')
    return ''.join(o), 'Mapa mental', 'O assunto no centro e três ramos: contrato, ida e volta. Cada termo fica pendurado no seu ramo, com a definição curta.'


def v3():
    ordem = ['homologacao', 'convenio', 'servico', 'favorecido', 'remessa', 'lote', 'previa', 'retorno', 'ocorrencia']
    cor_de = {k: c for g, s, c, b, ks in GRUPOS for k in ks}
    o = ['<svg viewBox="0 0 1136 420" width="1136" height="420">']
    passo, bw, bh = 108, 210, 150
    x0 = (1136 - 8 * passo) / 2
    y0 = 200
    o.append(f'<path d="M{x0-120} {y0} H{x0+8*passo+120}" stroke="{TINTA}" stroke-width="3" marker-end="url(#seta)"/>')
    for nome, cor, a, b in [('Antes de começar', AMBAR, 0, 2), ('Na ida', VERDE, 3, 5), ('Na volta', AZUL, 6, 8)]:
        xa, xb = x0 + a * passo - 30, x0 + b * passo + 30
        o.append(f'<rect x="{xa}" y="{y0-10}" width="{xb-xa}" height="20" rx="10" fill="{cor}" fill-opacity=".14"/>')
        o.append(f'<text x="{(xa+xb)/2}" y="{y0-17}" text-anchor="middle" font-size="11" font-weight="800" fill="{cor}" letter-spacing=".06em">{nome.upper()}</text>')
    for i, k in enumerate(ordem):
        x = x0 + i * passo
        cor = cor_de[k]
        cima = i % 2 == 0
        yb = y0 - 34 - bh if cima else y0 + 34
        o.append(f'<path d="M{x} {y0 + (-8 if cima else 8)} V{yb + (bh if cima else 0)}" stroke="{cor}" stroke-width="1.5" stroke-dasharray="3 3"/>')
        o.append(f'<circle cx="{x}" cy="{y0}" r="7" fill="#fff" stroke="{cor}" stroke-width="3"/>')
        o.append(f'<rect x="{x-bw/2}" y="{yb}" width="{bw}" height="{bh}" rx="10" fill="#fff" stroke="{cor}"/>')
        o.append(f'<text x="{x-bw/2+12}" y="{yb+24}" font-size="13" font-weight="800" fill="{cor}">{esc(T[k][0])}</text>')
        o.append(textos(x - bw / 2 + 12, yb + 46, quebra(T[k][1], 27), fs=12.5, passo=17))
    o.append('</svg>')
    return ''.join(o), 'Linha do tempo', 'Os termos na ordem em que a pessoa encontra cada um, da homologação até a ocorrência. Cima e baixo alternam só para caber.'


def v4():
    ex = {
        'homologacao': 'As primeiras remessas são de teste, antes de valer.',
        'convenio': 'O número que o banco entrega na contratação do serviço.',
        'servico': '20 (fornecedor) + TED.',
        'remessa': 'O arquivo com os 12 boletos da semana.',
        'lote': 'As TEDs num lote, os boletos em outro.',
        'favorecido': 'O fornecedor de adubo que vai receber.',
        'previa': 'Chega com BD: aceito, ainda não pago.',
        'retorno': 'O arquivo baixado do internet banking à tarde.',
        'ocorrencia': '00 = pago · AG = conta inválida.',
    }
    linhas = []
    for g, sub, cor, bg, ks in GRUPOS:
        for j, k in enumerate(ks):
            grupo = f'<td rowspan="3" style="background:{bg};color:{cor};font-weight:800;font-size:12px;letter-spacing:.06em;text-transform:uppercase;vertical-align:middle;width:120px">{g}</td>' if j == 0 else ''
            linhas.append(f'<tr>{grupo}<td style="width:220px"><b style="color:{cor};font-size:15px">{T[k][0]}</b></td><td>{T[k][1]}</td><td style="width:300px;color:{TINTA}">{ex[k]}</td></tr>')
    tab = f'<table class="tabela compacta" style="font-size:13px"><tr><th></th><th>Termo</th><th>O que é</th><th>Exemplo</th></tr>{"".join(linhas)}</table>'
    return tab, 'Dicionário com exemplo', 'Uma tabela de consulta: termo, definição e um exemplo do dia a dia. Ocupa a página inteira e é a mais fácil de achar um termo depois.'


# ------------------------------------------------------------------ malote (arquivo, lotes e detalhes)
LINHAS = [  # (texto, papel, lote)
    ('00100000         212345678000190 …', 'header do arquivo', 0),
    ('00100011C2041046 212345678000190 …', 'header do lote', 1),
    ('0010001300001A000018237012345000 …', 'pagamento 1 (A)', 1),
    ('0010001300002B   298765432000110 …', 'complemento (B)', 1),
    ('0010001300003A000018341045670000 …', 'pagamento 2 (A)', 1),
    ('0010001300004B   245678912000134 …', 'complemento (B)', 1),
    ('00100015         000006000000000 …', 'trailer do lote', 1),
    ('00100021C2030040 212345678000190 …', 'header do lote', 2),
    ('0010002300001J000001921661000015 …', 'boleto (J)', 2),
    ('0010002300002J 00522012345678000 …', 'quem é quem (J-52)', 2),
    ('00100025         000004000000000 …', 'trailer do lote', 2),
    ('00199999         000002000012000 …', 'trailer do arquivo', 0),
]
COR_LOTE = {0: AZUL, 1: VERDE, 2: ROXO}


def m1():
    o = ['<svg viewBox="0 0 1136 440" width="1136" height="440">']
    w = 560
    o.append(f'<rect x="0" y="0" width="{w}" height="436" rx="12" fill="#1b1a17"/>')
    o.append('<circle cx="18" cy="16" r="5" fill="#e0a39f"/><circle cx="34" cy="16" r="5" fill="#e6cf8f"/><circle cx="50" cy="16" r="5" fill="#a9d3bf"/>')
    o.append(f'<text x="{w/2}" y="21" text-anchor="middle" font-size="12" fill="#9c968a">remessa.rem · 12 linhas de 240 caracteres</text>')
    y0, passo = 52, 32
    for i, (t, papel, lote) in enumerate(LINHAS):
        y = y0 + i * passo
        cor = COR_LOTE[lote]
        o.append(f'<text x="16" y="{y}" class="mono" font-size="11" fill="#6f6a60">{i+1:>2}</text>')
        tipo = t[7]
        o.append(f'<text x="40" y="{y}" class="mono" font-size="15" fill="#cfcac0" style="white-space:pre">{esc(t[:7])}<tspan fill="#fff" font-weight="700">{tipo}</tspan>{esc(t[8:])}</text>')
        o.append(f'<rect x="{w+10}" y="{y-13}" width="8" height="18" rx="2" fill="{cor}"/>')
        o.append(f'<text x="{w+26}" y="{y}" font-size="13.5" fill="{TINTA}">{esc(papel)}</text>')
    # chaves dos lotes
    for lote, nome in [(1, 'Lote 1 · TED a fornecedores'), (2, 'Lote 2 · Boletos')]:
        idx = [i for i, l in enumerate(LINHAS) if l[2] == lote]
        ya, yb = y0 + idx[0] * passo - 16, y0 + idx[-1] * passo + 8
        cor = COR_LOTE[lote]
        o.append(f'<path d="M{w+190} {ya} h12 v{yb-ya} h-12" fill="none" stroke="{cor}" stroke-width="2.5"/>')
        o.append(f'<text x="{w+214}" y="{(ya+yb)/2-4}" font-size="15" font-weight="800" fill="{cor}">{nome}</text>')
        o.append(f'<text x="{w+214}" y="{(ya+yb)/2+15}" font-size="12.5" fill="#4a4740">um tipo de pagamento só</text>')
    o.append(f'<path d="M{w+250} {y0-16} h12 v{11*passo+24} h-12" fill="none" stroke="{AZUL}" stroke-width="2.5" opacity=".0"/>')
    o.append(f'<text x="{w+214}" y="{y0+4}" font-size="15" font-weight="800" fill="{AZUL}">← abre o arquivo</text>')
    o.append(f'<text x="{w+214}" y="{y0+11*passo+4}" font-size="15" font-weight="800" fill="{AZUL}">← fecha e confere tudo</text>')
    o.append(f'<text x="40" y="430" font-size="11.5" fill="#9c968a">o 8º caractere de cada linha diz o tipo: 0 · 1 · 3 · 5 · 9</text>')
    o.append('</svg>')
    return ''.join(o), 'O arquivo de verdade, anotado', 'O começo de cada linha de uma remessa real (dados fictícios), com chaves mostrando onde abre e fecha cada lote. Nenhuma metáfora: é o que a pessoa vê se abrir o arquivo.'


def m2():
    o = ['<svg viewBox="0 0 1136 430" width="1136" height="430" font-size="13">']
    # nível 1: arquivo
    o.append(f'<text x="0" y="14" font-size="12" font-weight="800" fill="{CINZA}" letter-spacing=".06em">1 · O ARQUIVO</text>')
    o.append(f'<rect x="0" y="26" width="300" height="400" rx="14" fill="#fff" stroke="{AZUL}" stroke-width="2"/>')
    o.append(f'<rect x="14" y="40" width="272" height="30" rx="7" fill="{AZUL}"/><text x="26" y="60" fill="#fff" font-weight="700">header do arquivo</text>')
    o.append(f'<rect x="14" y="84" width="272" height="140" rx="10" fill="{VERDE_BG}" stroke="{VERDE}" stroke-width="2.5"/><text x="28" y="108" font-weight="800" fill="{VERDE}">Lote 1 · TED</text><text x="28" y="128" fill="#4a4740">2 pagamentos, 4 linhas</text>')
    o.append(f'<rect x="14" y="236" width="272" height="128" rx="10" fill="{ROXO_BG}" stroke="{ROXO}"/><text x="28" y="260" font-weight="800" fill="{ROXO}">Lote 2 · Boletos</text><text x="28" y="280" fill="#4a4740">2 linhas por boleto</text>')
    o.append(f'<rect x="14" y="380" width="272" height="30" rx="7" fill="{AZUL}"/><text x="26" y="400" fill="#fff" font-weight="700">trailer do arquivo</text>')
    # zoom 1→2
    o.append(f'<path d="M286 84 L420 26 M286 224 L420 426" stroke="{VERDE}" stroke-dasharray="4 4"/>')
    o.append(f'<text x="418" y="14" font-size="12" font-weight="800" fill="{CINZA}" letter-spacing=".06em">2 · UM LOTE</text>')
    o.append(f'<rect x="420" y="26" width="320" height="400" rx="14" fill="{VERDE_BG}" stroke="{VERDE}" stroke-width="2"/>')
    o.append(f'<rect x="434" y="40" width="292" height="44" rx="7" fill="{VERDE}"/><text x="446" y="59" fill="#fff" font-weight="700">header do lote</text><text x="446" y="76" fill="#d6ebe0" font-size="12">tipo de serviço e forma: fornecedor, TED</text>')
    ys = [98, 160, 222, 284]
    for j, y in enumerate(ys):
        a = j % 2 == 0
        dest = j == 0
        o.append(f'<rect x="434" y="{y}" width="292" height="{54}" rx="8" fill="#fff" stroke="{VERDE if dest else "#bfdccd"}" stroke-width="{2.5 if dest else 1}"/>')
        o.append(f'<text x="446" y="{y+22}" font-weight="800">{"A" if a else "B"} · {"pagamento " + str(j//2+1) if a else "complemento"}</text>')
        o.append(f'<text x="446" y="{y+41}" fill="#4a4740" font-size="12">{"favorecido, conta, data e valor" if a else "endereço ou chave PIX"}</text>')
    o.append(f'<rect x="434" y="350" width="292" height="62" rx="7" fill="{VERDE}" fill-opacity=".18"/><text x="446" y="372" font-weight="800" fill="{VERDE}">trailer do lote</text><text x="446" y="392" fill="#4a4740" font-size="12">conta 6 linhas e soma R$ 3.000,00</text>')
    # zoom 2→3
    o.append(f'<path d="M726 98 L860 26 M726 152 L860 426" stroke="{VERDE}" stroke-dasharray="4 4"/>')
    o.append(f'<text x="858" y="14" font-size="12" font-weight="800" fill="{CINZA}" letter-spacing=".06em">3 · UM PAGAMENTO</text>')
    o.append(f'<rect x="860" y="26" width="276" height="400" rx="14" fill="#fff" stroke="{VERDE}" stroke-width="2"/>')
    campos = [('Favorecido', 'Agropecuária Boa Vista'), ('Banco e conta', '237 · 01234-5 · 56789-0'), ('Data', '15/12/2026'), ('Valor', 'R$ 1.500,00'), ('Seu número', 'NF12345'), ('Ocorrência', 'o banco preenche')]
    for j, (k, v) in enumerate(campos):
        y = 52 + j * 60
        o.append(f'<text x="878" y="{y+14}" font-size="12" fill="{CINZA}">{k}</text><text x="878" y="{y+36}" font-size="16" font-weight="700" fill="{TINTA}">{esc(v)}</text>')
        if j < 5:
            o.append(f'<path d="M878 {y+50} H1118" stroke="#e4e0d6"/>')
    o.append('</svg>')
    return ''.join(o), 'Caixas dentro de caixas', 'Três níveis de zoom: o arquivo com seus lotes, um lote aberto, e um pagamento aberto com os dados que a pessoa reconhece da tela do AgriManager.'


def m3():
    o = ['<svg viewBox="0 0 1136 430" width="1136" height="430" font-size="13.5">']
    def caixa(x, y, w, h, t, sub, cor, cheio=False):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{cor if cheio else "#fff"}" stroke="{cor}" stroke-width="1.8"/>')
        o.append(f'<text x="{x+w/2}" y="{y+(h/2 if not sub else h/2-4)+5}" text-anchor="middle" font-weight="800" fill="{"#fff" if cheio else TINTA}">{esc(t)}</text>')
        if sub:
            o.append(f'<text x="{x+w/2}" y="{y+h/2+16}" text-anchor="middle" font-size="12" fill="{"#e9e5dc" if cheio else "#4a4740"}">{esc(sub)}</text>')
    def liga(x1, y1, x2, y2, cor):
        ym = (y1 + y2) / 2
        o.append(f'<path d="M{x1} {y1} V{ym} H{x2} V{y2}" fill="none" stroke="{cor}" stroke-width="1.8"/>')
    caixa(468, 0, 200, 52, 'Arquivo de remessa', 'um por envio', TINTA, True)
    filhos = [(40, 'Header do arquivo', 'quem envia, banco, data', AZUL), (300, 'Lote 1', 'TED a fornecedores', VERDE), (596, 'Lote 2', 'Boletos', ROXO), (896, 'Trailer do arquivo', 'quantos lotes e linhas', AZUL)]
    for x, t, s, c in filhos:
        liga(568, 52, x + 100, 104, CINZA)
        caixa(x, 104, 200, 56, t, s, c, t.startswith('Lote'))
    # netos do lote 1
    n1 = [(150, 'header do lote', 'serviço e forma'), (150, 'pagamento 1', 'A + B'), (150, 'pagamento 2', 'A + B'), (150, 'trailer do lote', 'conta e soma')]
    for j, (w, t, s) in enumerate(n1):
        y = 200 + j * 56
        o.append(f'<path d="M330 160 V{y+22} H350" fill="none" stroke="{VERDE}" stroke-width="1.8"/>')
        caixa(350, y, 190, 44, t, s, VERDE)
    n2 = [('header do lote', 'serviço e forma'), ('boleto 1', 'J + J-52'), ('trailer do lote', 'conta e soma')]
    for j, (t, s) in enumerate(n2):
        y = 200 + j * 56
        o.append(f'<path d="M626 160 V{y+22} H646" fill="none" stroke="{ROXO}" stroke-width="1.8"/>')
        caixa(646, y, 190, 44, t, s, ROXO)
    o.append(f'<text x="40" y="246" font-size="13" fill="#4a4740">Cada lote junta pagamentos</text><text x="40" y="264" font-size="13" fill="#4a4740">de um tipo só. TED e boleto</text><text x="40" y="282" font-size="13" fill="#4a4740">no mesmo envio = dois lotes.</text>')
    o.append(f'<text x="896" y="246" font-size="13" fill="#4a4740">Os trailers contam as linhas</text><text x="896" y="264" font-size="13" fill="#4a4740">e somam os valores. Se não</text><text x="896" y="282" font-size="13" fill="#4a4740">bater, o banco recusa o lote.</text>')
    o.append('</svg>')
    return ''.join(o), 'Árvore', 'Um organograma: o arquivo no topo, as quatro partes embaixo, e cada lote aberto nos seus registros. Bom para mostrar que header e trailer “abrem e fecham”.'


def m4():
    o = ['<svg viewBox="0 0 1136 430" width="1136" height="430" font-size="13.5">']
    # pasta
    o.append(f'<path d="M0 30 h150 l20 20 h420 v370 h-590 z" fill="{AMBAR_BG}" stroke="{AMBAR}" stroke-width="2"/>')
    o.append(f'<text x="18" y="22" font-size="13" font-weight="800" fill="{AMBAR}">A PASTA = O ARQUIVO</text>')
    o.append(f'<rect x="18" y="62" width="554" height="30" rx="5" fill="#fff" stroke="{AMBAR}"/><text x="30" y="82" font-weight="700">Capa: empresa, banco, data do envio</text>')
    def pedido(x, y, cor, titulo, itens, total):
        o.append(f'<rect x="{x}" y="{y}" width="262" height="270" rx="6" fill="#fff" stroke="{cor}" stroke-width="1.8"/>')
        o.append(f'<rect x="{x}" y="{y}" width="262" height="44" rx="6" fill="{cor}"/><text x="{x+12}" y="{y+19}" fill="#fff" font-weight="800">{titulo}</text><text x="{x+12}" y="{y+36}" fill="#fff" font-size="12" opacity=".85">cabeçalho: o tipo de pagamento</text>')
        for j, (a, b) in enumerate(itens):
            yy = y + 66 + j * 34
            o.append(f'<text x="{x+12}" y="{yy}" font-size="13">{esc(a)}</text><text x="{x+250}" y="{yy}" text-anchor="end" class="mono" font-size="13">{b}</text><path d="M{x+12} {yy+10} H{x+250}" stroke="#eee"/>')
        o.append(f'<path d="M{x+12} {y+228} H{x+250}" stroke="{cor}" stroke-width="1.5"/><text x="{x+12}" y="{y+252}" font-weight="800" fill="{cor}">Total</text><text x="{x+250}" y="{y+252}" text-anchor="end" class="mono" font-weight="800" fill="{cor}">{total}</text>')
    pedido(18, 106, VERDE, 'Pedido 1 · TED', [('Agropecuária Boa Vista', '1.500,00'), ('Transportadora Rio Verde', '1.500,00')], '3.000,00')
    pedido(310, 106, ROXO, 'Pedido 2 · Boletos', [('Fornecedor Exemplo', '1.500,00')], '1.500,00')
    o.append(f'<rect x="18" y="384" width="554" height="28" rx="5" fill="#fff" stroke="{AMBAR}"/><text x="30" y="403" font-weight="700">Resumo final: 2 pedidos, 12 linhas no total</text>')
    # correspondência
    pares = [('Pasta', 'Arquivo de remessa', AMBAR), ('Capa', 'Header do arquivo', AZUL), ('Pedido', 'Lote: um tipo de pagamento', VERDE), ('Cabeçalho do pedido', 'Header do lote', VERDE), ('Cada item', 'Detalhe: um pagamento (A, J…)', VERDE), ('Total do pedido', 'Trailer do lote', VERDE), ('Resumo final', 'Trailer do arquivo', AZUL)]
    o.append(f'<text x="650" y="22" font-size="13" font-weight="800" fill="{CINZA}">NA PASTA</text><text x="860" y="22" font-size="13" font-weight="800" fill="{CINZA}">NO ARQUIVO CNAB 240</text>')
    for j, (a, b, c) in enumerate(pares):
        y = 56 + j * 52
        o.append(f'<rect x="650" y="{y-22}" width="186" height="36" rx="18" fill="#fff" stroke="#c9c4b8"/><text x="743" y="{y+1}" text-anchor="middle" font-weight="700">{a}</text>')
        o.append(f'<path d="M838 {y-4} H852" stroke="{c}" stroke-width="2" marker-end="url(#seta)"/>')
        o.append(f'<rect x="860" y="{y-22}" width="276" height="36" rx="8" fill="{c}" fill-opacity=".12" stroke="{c}"/><text x="874" y="{y+1}" font-weight="700" fill="{c}">{esc(b)}</text>')
    o.append('</svg>')
    return ''.join(o), 'Como uma pasta de pedidos', 'Uma analogia do dia a dia de compras: a pasta tem capa e resumo, cada pedido tem cabeçalho, itens e total. Ao lado, a correspondência com os nomes do arquivo.'


def slide(rotulo, titulo, sub, corpo, pagina):
    return f'''
<section class="slide">
  <div class="topo"><span class="parte">{rotulo}</span><div class="selos"><span class="selo cliente">Para a página {pagina}</span></div></div>
  <h1 style="font-size:34px">{titulo}</h1>
  <p class="sub" style="font-size:17px;max-width:1120px">{sub}</p>
  <div class="corpo" style="margin-top:14px">{corpo}</div>
  <div class="rodape"><span class="fonte">Protótipo. Definições: manual do ERP v3.0, p. 1, 2, 9 e 15; FEBRABAN v10.11. Dados do arquivo: fictícios.</span><span class="num"></span></div>
</section>'''


html = '''
<section class="slide capa">
  <div><h1 style="font-size:46px">Vocabulário e estrutura do arquivo: 4 modelos de cada</h1>
  <p class="sub">Páginas 2 a 5: formas de organizar as nove palavras (página 9 do material). Páginas 6 a 9: formas de explicar arquivo, lotes e detalhes no lugar do malote (página 11).</p></div>
</section>'''
for i, f in enumerate([v1, v2, v3, v4]):
    c, t, s = f()
    html += slide(f'Vocabulário · modelo {i+1}', t, s, c, 9)
for i, f in enumerate([m1, m2, m3, m4]):
    c, t, s = f()
    html += slide(f'Arquivo e lotes · modelo {i+1}', t, s, c, 11)

head = open(os.path.join(D, 'index.html'), encoding='utf-8').read().split('<!-- ABERTURA -->')[0].replace('href="estilo.css"', 'href="../estilo.css"')
open(os.path.join(AQUI, 'vocabulario-malote-modelos.html'), 'w', encoding='utf-8').write(head + html + '\n</body>\n</html>\n')
print('ok')
