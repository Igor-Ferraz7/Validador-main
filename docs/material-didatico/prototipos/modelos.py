import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import arquivo_exemplo as ex

TINTA = '#1b1a17'
CLAROS = set()

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;')

def F(a, b, cor, nome, lido='', claro=False):
    if claro:
        CLAROS.add(cor)
    return dict(a=a, b=b, cor=cor, nome=nome, lido=lido)

CAMPOS_A = [
    F(1, 13, '#7a756a', 'Controle', 'banco 001 · lote 0001 · tipo 3 · registro 00001'),
    F(14, 14, TINTA, 'Segmento', 'A = transferência'),
    F(15, 17, '#e8c77e', 'Movimento', 'inclusão', True),
    F(18, 20, '#8f5b00', 'Câmara', '018 = TED'),
    F(21, 43, '#1d6b4f', 'Conta do favorecido', '237 · 01234-5 · 56789-0'),
    F(44, 73, '#b3202c', 'Nome do favorecido', 'AGROPECUARIA BOA VISTA LTDA'),
    F(74, 93, '#d4572a', 'Seu número (documento)', 'NF12345'),
    F(94, 101, '#0b5cad', 'Data do pagamento', '15/12/2026'),
    F(102, 119, '#a9c4e2', 'Moeda e quantidade', 'BRL', True),
    F(120, 134, '#5b3fa0', 'Valor do pagamento', 'R$ 1.500,00'),
    F(135, 177, '#e4e0d6', 'Preenchidos pelo banco', 'nosso número, data e valor reais', True),
    F(178, 217, '#f1ead8', 'Outras informações', 'livre', True),
    F(218, 230, '#f3dca6', 'Finalidade e aviso', 'brancos neste exemplo', True),
    F(231, 240, '#4a4740', 'Ocorrências', 'o banco preenche no retorno'),
]
CAMPOS_J = [
    F(1, 13, '#7a756a', 'Controle'), F(14, 14, TINTA, 'Segmento J'), F(15, 17, '#e8c77e', 'Movimento', '', True),
    F(18, 61, '#0b5cad', 'Código de barras (44)'), F(62, 91, '#b3202c', 'Beneficiário'),
    F(92, 99, '#4a8bd0', 'Vencimento'), F(100, 114, '#8a73c4', 'Valor do título'),
    F(115, 144, '#e4e0d6', 'Desconto e acréscimos', '', True), F(145, 152, '#1d6b4f', 'Data do pagamento'),
    F(153, 167, '#5b3fa0', 'Valor do pagamento'), F(168, 182, '#a9c4e2', 'Qtde. moeda', '', True),
    F(183, 202, '#d4572a', 'Seu número'), F(203, 222, '#f1ead8', 'Nosso número', '', True),
    F(223, 224, '#8f5b00', 'Moeda 09'), F(225, 230, '#f3dca6', 'Uso FEBRABAN', '', True), F(231, 240, '#4a4740', 'Ocorrências'),
]
CAMPOS_O = [
    F(1, 13, '#7a756a', 'Controle'), F(14, 14, TINTA, 'Segmento O'), F(15, 17, '#e8c77e', 'Movimento', '', True),
    F(18, 61, '#0b5cad', 'Código de barras (44)'), F(62, 91, '#b3202c', 'Concessionária / órgão'),
    F(92, 99, '#4a8bd0', 'Vencimento'), F(100, 107, '#1d6b4f', 'Data do pagamento'), F(108, 122, '#5b3fa0', 'Valor'),
    F(123, 142, '#d4572a', 'Seu número'), F(143, 162, '#f1ead8', 'Nosso número', '', True),
    F(163, 230, '#e4e0d6', 'Uso FEBRABAN', '', True), F(231, 240, '#4a4740', 'Ocorrências'),
]

def cor_de(campos, p):
    for c in campos:
        if c['a'] <= p <= c['b']:
            return c['cor']
    return '#eee'

# ------------------------------------------------------------------ peças
def grade(linha, campos, x0, y0, cols=60, cw=17.6, ch=24, gap=24, numfs=7.6, chfs=12.5, numeros=True,
          continua=True, badges=False, rotulo_fileira=False):
    o = []
    rows = 240 // cols
    for r in range(rows):
        y = y0 + r * (ch + gap)
        if rotulo_fileira:
            o.append(f'<text x="{x0-10}" y="{y+ch/2+4}" text-anchor="end" class="mono" font-size="10" fill="#7a756a">{r*cols+1}–{(r+1)*cols}</text>')
        if badges:
            o.append(f'<circle cx="{x0-16}" cy="{y+ch/2}" r="10" fill="{TINTA}"/><text x="{x0-16}" y="{y+ch/2+4}" text-anchor="middle" fill="#fff" font-size="11" font-weight="800">{r+1}</text>')
        for c in range(cols):
            p = r * cols + c + 1
            x = x0 + c * cw
            k = cor_de(campos, p); t = linha[p - 1]
            claro = k in CLAROS
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{cw-1.4:.1f}" height="{ch}" rx="2.5" fill="{k}"/>')
            if t != ' ':
                o.append(f'<text x="{x+(cw-1.4)/2:.1f}" y="{y+ch/2+chfs*0.36:.1f}" text-anchor="middle" class="mono" font-size="{chfs}" font-weight="700" fill="{TINTA if claro else "#fff"}">{esc(t)}</text>')
            if numeros:
                dez = p % 10 == 0 or p == 1 or c == 0
                o.append(f'<text x="{x+(cw-1.4)/2:.1f}" y="{y-3.5}" text-anchor="middle" class="mono" font-size="{numfs}" '
                         f'fill="{TINTA if dez else "#b0aa9d"}" font-weight="{700 if dez else 400}">{p}</text>')
        if continua and r < rows - 1:
            xr = x0 + cols * cw + 2
            o.append(f'<path d="M{xr} {y+ch/2} h10 v{ch/2+gap/2} " fill="none" stroke="#7a756a" stroke-width="1.4"/>')
            o.append(f'<path d="M{x0-12} {y+ch+gap/2} v{ch/2+gap/2-ch/2+ch/2} h8" fill="none" stroke="#7a756a" stroke-width="1.4" marker-end="url(#seta-cinza)"/>')
    return '\n'.join(o)

def legenda(campos, x0, y0, colunas=3, larg=360, passo=22, fs=12.5, mostrar_pos=True, mostrar_lido=False):
    o = [f'<g font-size="{fs}">']
    for i, c in enumerate(campos):
        col = i % colunas; row = i // colunas
        x = x0 + col * larg; y = y0 + row * passo
        o.append(f'<rect x="{x}" y="{y-10}" width="13" height="13" rx="3" fill="{c["cor"]}" stroke="#00000018"/>')
        pos = f'<tspan class="mono" fill="#7a756a" font-size="{fs-1.5}">{c["a"]}' + (f'-{c["b"]}' if c['b'] != c['a'] else '') + '</tspan> ' if mostrar_pos else ''
        lido = f' <tspan fill="#7a756a">· {esc(c["lido"])}</tspan>' if mostrar_lido and c['lido'] else ''
        o.append(f'<text x="{x+20}" y="{y+1}" fill="{TINTA}">{pos}{esc(c["nome"])}{lido}</text>')
    o.append('</g>')
    return '\n'.join(o)

def editor(x, y, w, destaque=2, fs=None, rot=150, passo=16, titulo='remessa.rem'):
    o = []
    h = 30 + passo * len(ex.ARQUIVO) + 6
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#c9c4b8"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="10" fill="#f3f0e8"/><rect x="{x}" y="{y+14}" width="{w}" height="10" fill="#f3f0e8"/>')
    o.append(f'<circle cx="{x+14}" cy="{y+12}" r="4.5" fill="#e0a39f"/><circle cx="{x+28}" cy="{y+12}" r="4.5" fill="#e6cf8f"/><circle cx="{x+42}" cy="{y+12}" r="4.5" fill="#a9d3bf"/>')
    o.append(f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-size="11.5" fill="#7a756a">{titulo} · 6 linhas, cada uma com 240 caracteres</text>')
    tw = w - rot - 16
    fs = fs or tw / (240 * 0.6)
    ys = []
    for i, (nome, linha) in enumerate(ex.ARQUIVO):
        yy = y + 30 + i * passo + passo * 0.7
        ys.append(yy)
        if i == destaque:
            o.append(f'<rect x="{x+4}" y="{yy-passo*0.72}" width="{w-8}" height="{passo}" rx="4" fill="#fcf1d8" stroke="#8f5b00" stroke-width="1.5"/>')
        o.append(f'<text x="{x+rot-8}" y="{yy}" text-anchor="end" font-size="11" font-weight="{800 if i == destaque else 500}" fill="{TINTA if i == destaque else "#7a756a"}">{nome}</text>')
        o.append(f'<text x="{x+rot}" y="{yy}" class="mono" font-size="{fs:.2f}" fill="{TINTA if i == destaque else "#7a756a"}" style="white-space:pre">{esc(linha)}</text>')
    return '\n'.join(o), ys, h, fs

def fita(linha, campos, x0, y0, w, h=18, ticks=True):
    cw = w / 240
    o = []
    for p in range(1, 241):
        o.append(f'<rect x="{x0+(p-1)*cw:.2f}" y="{y0}" width="{cw+0.3:.2f}" height="{h}" fill="{cor_de(campos, p)}"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{TINTA}" stroke-width="1"/>')
    if ticks:
        for p in [1] + list(range(10, 241, 10)):
            x = x0 + (p - 0.5) * cw
            o.append(f'<path d="M{x:.1f} {y0-2} v-4" stroke="#7a756a"/>')
            o.append(f'<text x="{x:.1f}" y="{y0-9}" text-anchor="middle" class="mono" font-size="8.5" fill="#7a756a">{p}</text>')
    return '\n'.join(o)

# ------------------------------------------------------------------ modelos
def modelo1():
    o = []
    ed, ys, h, fs = editor(0, 0, 1136)
    o.append(ed)
    x0, y0, cw = 46, 196, 17.6
    ya = ys[2]
    o.append(f'<path d="M4 {ya+4} L{x0-16} {y0-16} H{x0+60*cw+14} L1132 {ya+4} Z" fill="#fcf1d8" fill-opacity=".45" stroke="#8f5b00" stroke-dasharray="4 4"/>')
    o.append(f'<rect x="{x0-30}" y="{y0-18}" width="{60*cw+60}" height="{4*48+4}" rx="10" fill="#fff" stroke="#8f5b00" stroke-width="1.5"/>')
    o.append(grade(ex.A, CAMPOS_A, x0, y0))
    o.append(legenda(CAMPOS_A, 16, 410, colunas=4, larg=280, passo=21, fs=12))
    return o, 'Do arquivo para a linha', 'O arquivo aberto num editor tem 6 linhas. A lupa pega a linha do pagamento e a mostra casa por casa. Como 240 casas não cabem numa fileira legível, a linha foi dobrada em 4; as setas na margem mostram onde ela continua.'

def modelo2():
    o = []
    # nível 1: estrutura
    o.append('<text x="0" y="14" font-size="12" font-weight="800" fill="#7a756a">1 · O ARQUIVO</text>')
    blocos = [('Header do arquivo', '#0b5cad', 0), ('Header do lote', '#1d6b4f', 1), ('Segmento A', '#8f5b00', 1), ('Segmento B', '#1d6b4f', 1), ('Trailer do lote', '#1d6b4f', 1), ('Trailer do arquivo', '#0b5cad', 0)]
    x = 130; xs = []
    o.append('<rect x="120" y="24" width="1016" height="54" rx="10" fill="#e4eef9" stroke="#0b5cad"/>')
    o.append('<rect x="290" y="30" width="676" height="42" rx="8" fill="#e3f1ea" stroke="#1d6b4f"/>')
    o.append('<text x="128" y="20" font-size="11" fill="#0b5cad" font-weight="700"></text>')
    largs = [150, 150, 150, 150, 150, 150]
    pos = [130, 300, 470, 640, 810, 976]
    for (n, c, nivel), x in zip(blocos, pos):
        dest = n == 'Segmento A'
        o.append(f'<rect x="{x}" y="36" width="150" height="30" rx="6" fill="{"#8f5b00" if dest else "#fff"}" stroke="{c}"/>')
        o.append(f'<text x="{x+75}" y="56" text-anchor="middle" font-size="12.5" font-weight="700" fill="{"#fff" if dest else TINTA}">{n}</text>')
    o.append('<text x="0" y="46" font-size="12" fill="#4a4740">6 linhas</text><text x="0" y="62" font-size="12" fill="#4a4740">1 lote</text>')
    # nível 2: fita
    o.append('<text x="0" y="112" font-size="12" font-weight="800" fill="#7a756a">2 · UMA LINHA</text>')
    X0, W = 40, 1056
    o.append('<path d="M545 68 V104" stroke="#8f5b00" stroke-width="2" marker-end="url(#seta)"/>')
    o.append('<text x="558" y="94" font-size="12" fill="#8f5b00" font-weight="700">esta linha, inteira e sem dobrar: 240 casas coloridas por campo</text>')
    o.append(fita(ex.A, CAMPOS_A, X0, 140, W, 20))
    for q in range(4):
        xa = X0 + q * W / 4
        o.append(f'<path d="M{xa+2:.1f} 166 v6 h{W/4-4:.1f} v-6" fill="none" stroke="{TINTA}" stroke-width="1.3"/>')
        o.append(f'<circle cx="{xa+W/8:.1f}" cy="182" r="10" fill="{TINTA}"/><text x="{xa+W/8:.1f}" y="186" text-anchor="middle" fill="#fff" font-size="11" font-weight="800">{q+1}</text>')
    # nível 3: grade
    o.append('<text x="0" y="214" font-size="12" font-weight="800" fill="#7a756a">3 · CASA POR CASA</text>')
    o.append(grade(ex.A, CAMPOS_A, 46, 236, gap=22, ch=22, continua=False, badges=True))
    o.append(legenda(CAMPOS_A, 16, 428, colunas=5, larg=226, passo=20, fs=11.2))
    return o, 'Três níveis de zoom', 'Do arquivo (6 linhas e 1 lote) para uma linha inteira, numa fita de 240 casas, e daí para cada caractere. Os números 1 a 4 mostram qual trecho da fita está em cada fileira.'

def modelo3():
    o = []
    # mini arquivo vertical à esquerda
    o.append('<text x="0" y="12" font-size="12" font-weight="800" fill="#7a756a">O ARQUIVO</text>')
    tipos = [('0', 'header do arquivo', '#0b5cad'), ('1', 'header do lote', '#1d6b4f'), ('3', 'segmento A', '#8f5b00'), ('3', 'segmento B', '#1d6b4f'), ('5', 'trailer do lote', '#1d6b4f'), ('9', 'trailer do arquivo', '#0b5cad')]
    for i, (t, n, c) in enumerate(tipos):
        y = 24 + i * 30
        dest = i == 2
        o.append(f'<rect x="0" y="{y}" width="150" height="24" rx="5" fill="{"#8f5b00" if dest else "#fff"}" stroke="{c}"/>')
        o.append(f'<text x="10" y="{y+16}" class="mono" font-size="12" font-weight="700" fill="{"#fff" if dest else c}">{t}</text><text x="26" y="{y+16}" font-size="12" fill="{"#fff" if dest else TINTA}">{n}</text>')
    o.append('<text x="0" y="222" font-size="11.5" fill="#4a4740">o número é a posição 8:</text><text x="0" y="238" font-size="11.5" fill="#4a4740">o tipo de cada linha</text>')
    o.append('<path d="M150 96 C 175 96, 175 70, 196 70" fill="none" stroke="#8f5b00" stroke-width="2" marker-end="url(#seta)"/>')
    # grade com chaves e leituras embaixo de cada fileira
    x0, cw, ch, gap = 206, 15.4, 22, 66
    o.append(grade(ex.A, CAMPOS_A, x0, 60, cw=cw, ch=ch, gap=gap, numfs=6.6, chfs=11, continua=True))
    anot = [  # (a, b, fileira, texto, leitura)
        (1, 13, 0, 'controle', 'banco 001, lote 1, tipo 3'), (14, 14, 0, 'segm.', 'A'), (18, 20, 0, 'câmara', '018 = TED'),
        (21, 43, 0, 'conta do favorecido', '237 · 01234-5 · 56789-0'), (44, 60, 0, 'nome do favorecido →', 'continua'),
        (61, 73, 1, '← nome', 'fim do nome'), (74, 93, 1, 'seu número', 'NF12345'), (94, 101, 1, 'data', '15/12/2026'),
        (102, 119, 1, 'moeda', 'BRL, zeros'), (120, 120, 1, '', ''),
        (121, 134, 2, '← valor (começa na 120)', 'R$ 1.500,00'), (135, 177, 2, 'o banco preenche no retorno', 'nosso número, data e valor reais'),
        (178, 180, 2, '', ''), (181, 217, 3, 'outras informações', 'livre'), (218, 230, 3, 'finalidade', 'brancos aqui'),
        (231, 240, 3, 'ocorrências', 'vem no retorno'),
    ]
    for a, b, r, t, l in anot:
        if not t:
            continue
        y = 60 + r * (ch + gap) + ch + 6
        xa = x0 + ((a - 1) % 60) * cw; xb = x0 + ((b - 1) % 60 + 1) * cw - 1.4
        cor = cor_de(CAMPOS_A, a)
        cor = '#7a756a' if cor in CLAROS else cor
        o.append(f'<path d="M{xa+1:.1f} {y} v5 h{xb-xa-2:.1f} v-5" fill="none" stroke="{cor}" stroke-width="1.4"/>')
        xm = (xa + xb) / 2
        o.append(f'<text x="{xm:.1f}" y="{y+19}" text-anchor="middle" font-size="11" font-weight="800" fill="{cor}">{t}</text>')
        o.append(f'<text x="{xm:.1f}" y="{y+33}" text-anchor="middle" font-size="10.5" fill="#4a4740">{l}</text>')
    return o, 'Grade anotada', 'Sem legenda separada: cada campo tem a chave e a leitura logo abaixo. À esquerda, o arquivo inteiro reduzido aos tipos de linha, com o segmento A destacado.'

def modelo4():
    o = []
    o.append('<text x="0" y="12" font-size="12" font-weight="800" fill="#7a756a">O ARQUIVO · CADA BARRA É UMA LINHA DE 240 CARACTERES</text>')
    for i, (n, l) in enumerate(ex.ARQUIVO):
        y = 22 + i * 14
        dest = i == 2
        o.append(f'<text x="140" y="{y+8.5}" text-anchor="end" font-size="10.5" font-weight="{800 if dest else 500}" fill="{"#8f5b00" if dest else "#7a756a"}">{n}</text>')
        if dest:
            o.append(fita(ex.A, CAMPOS_A, 150, y, 986, 10, ticks=False))
            o.append(f'<rect x="147" y="{y-3}" width="992" height="16" rx="3" fill="none" stroke="#8f5b00" stroke-width="1.6"/>')
        else:
            cw = 986 / 240
            for p in range(240):
                if l[p] != ' ':
                    o.append(f'<rect x="{150+p*cw:.1f}" y="{y}" width="{cw+.3:.1f}" height="10" fill="#c9c4b8"/>')
            o.append(f'<rect x="150" y="{y}" width="986" height="10" fill="none" stroke="#e4e0d6"/>')
    o.append('<text x="1136" y="120" text-anchor="end" font-size="11" fill="#7a756a">cinza = posição com caractere · vazio = espaço em branco</text>')
    o.append('<text x="0" y="120" font-size="12" font-weight="800" fill="#8f5b00">↓ a linha do segmento A, ampliada em 8 fileiras de 30</text>')
    x0, cw, ch, gap = 40, 29, 22, 17
    o.append(grade(ex.A, CAMPOS_A, x0, 146, cols=30, cw=cw, ch=ch, gap=gap, numfs=8.5, chfs=13, continua=False, rotulo_fileira=True))
    o.append(legenda(CAMPOS_A, x0 + 30 * cw + 28, 150, colunas=1, larg=0, passo=21.5, fs=11.5, mostrar_pos=True))
    return o, 'Casas grandes, numeradas uma a uma', 'O arquivo em barras (uma por linha, cinza onde há caractere) e a linha do segmento A em 8 fileiras de 30 casas grandes, cada uma com o seu número. A contagem fica fácil de seguir: cada fileira termina em 30, 60, 90…'

ANOT_A = [  # (a, b, fileira, texto, leitura)
    (1, 13, 0, 'controle', 'banco 001, lote 1, tipo 3'), (14, 14, 0, 'segm.', 'A'), (18, 20, 0, 'câmara', '018 = TED'),
    (21, 43, 0, 'conta do favorecido', '237 · 01234-5 · 56789-0'), (44, 60, 0, 'nome do favorecido →', 'continua'),
    (61, 73, 1, '← nome', 'fim do nome'), (74, 93, 1, 'seu número', 'NF12345'), (94, 101, 1, 'data', '15/12/2026'),
    (102, 119, 1, 'moeda', 'BRL, zeros'),
    (121, 134, 2, '← valor (começa na 120)', 'R$ 1.500,00'), (135, 177, 2, 'o banco preenche no retorno', 'nosso número, data e valor reais'),
    (181, 217, 3, 'outras informações', 'livre'), (218, 230, 3, 'finalidade', 'brancos aqui'),
    (231, 240, 3, 'ocorrências', 'vem no retorno'),
]

def anotacoes(anot, campos, x0, y0, cw, ch, gap, fs=11):
    o = []
    for a, b, r, t, l in anot:
        y = y0 + r * (ch + gap) + ch + 6
        xa = x0 + ((a - 1) % 60) * cw; xb = x0 + ((b - 1) % 60 + 1) * cw - 1.4
        cor = cor_de(campos, a)
        cor = '#7a756a' if cor in CLAROS else cor
        o.append(f'<path d="M{xa+1:.1f} {y} v5 h{xb-xa-2:.1f} v-5" fill="none" stroke="{cor}" stroke-width="1.4"/>')
        xm = (xa + xb) / 2
        o.append(f'<text x="{xm:.1f}" y="{y+19}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{cor}">{t}</text>')
        o.append(f'<text x="{xm:.1f}" y="{y+33}" text-anchor="middle" font-size="{fs-0.5}" fill="#4a4740">{l}</text>')
    return '\n'.join(o)

def mesclado():
    o = []
    # em cima: o arquivo em barras (modelo 4)
    o.append('<text x="0" y="12" font-size="12" font-weight="800" fill="#7a756a">O ARQUIVO · CADA BARRA É UMA LINHA DE 240 CARACTERES</text>')
    for k, (n, l) in enumerate(ex.ARQUIVO):
        y = 22 + k * 14
        dest = k == 2
        o.append(f'<text x="140" y="{y+8.5}" text-anchor="end" font-size="10.5" font-weight="{800 if dest else 500}" fill="{"#8f5b00" if dest else "#7a756a"}">{n}</text>')
        if dest:
            o.append(fita(ex.A, CAMPOS_A, 150, y, 986, 10, ticks=False))
            o.append(f'<rect x="147" y="{y-3}" width="992" height="16" rx="3" fill="none" stroke="#8f5b00" stroke-width="1.6"/>')
        else:
            w = 986 / 240
            for p in range(240):
                if l[p] != ' ':
                    o.append(f'<rect x="{150+p*w:.1f}" y="{y}" width="{w+.3:.1f}" height="10" fill="#c9c4b8"/>')
            o.append(f'<rect x="150" y="{y}" width="986" height="10" fill="none" stroke="#e4e0d6"/>')
    o.append('<text x="1136" y="120" text-anchor="end" font-size="11" fill="#7a756a">cinza = posição com caractere · vazio = espaço em branco</text>')
    o.append('<text x="0" y="120" font-size="12" font-weight="800" fill="#8f5b00">↓ a linha do segmento A, aberta casa por casa (quebrada em 4 fileiras só para caber na página)</text>')
    # embaixo: a grade anotada (modelo 3)
    x0, y0, cw, ch, gap = 30, 146, 18.2, 22, 60
    o.append(grade(ex.A, CAMPOS_A, x0, y0, cw=cw, ch=ch, gap=gap, numfs=7.2, chfs=12, continua=True))
    o.append(anotacoes(ANOT_A, CAMPOS_A, x0, y0, cw, ch, gap))
    return o, 'Do arquivo para os 240 caracteres', 'Em cima, o arquivo inteiro: 6 linhas de 240 caracteres. Embaixo, a linha do pagamento aberta casa por casa, com a posição numerada em cima e a leitura de cada campo embaixo.'

def outros():
    o = []
    o.append('<text x="0" y="14" font-size="15" font-weight="800" fill="#1b1a17">Segmento J · boleto</text>')
    o.append(grade(ex.J, CAMPOS_J, 46, 38, ch=20, gap=18, chfs=11, numfs=7, continua=True))
    o.append(legenda(CAMPOS_J, 16, 200, colunas=6, larg=186, passo=18, fs=10.5))
    o.append('<text x="0" y="276" font-size="15" font-weight="800" fill="#1b1a17">Segmento O · conta de consumo com código de barras</text>')
    o.append(grade(ex.O, CAMPOS_O, 46, 300, ch=20, gap=18, chfs=11, numfs=7, continua=True))
    o.append(legenda(CAMPOS_O, 16, 462, colunas=6, larg=186, passo=18, fs=10.5))
    return o, 'E os outros segmentos?', 'O mesmo formato serve para todos. Aqui, J e O no estilo do modelo 1, sem o editor. No material final, cada segmento (A, B, J, J-52, O, N) e os headers e trailers ganham a sua página.'

def svg(o, h):
    return f'<svg viewBox="0 0 1136 {h}" width="1136" height="{h}">' + '\n'.join(o) + '</svg>'

def slide(rotulo, titulo, sub, corpo, rodape):
    return f'''
<section class="slide" style="padding-top:44px">
  <div class="topo"><span class="parte">{rotulo}</span></div>
  <h1 style="font-size:32px">{titulo}</h1>
  <p class="sub" style="font-size:15.5px;margin-top:6px;max-width:1120px">{sub}</p>
  <div class="corpo" style="margin-top:14px">{corpo}</div>
  <div class="rodape"><span class="fonte">{rodape}</span><span class="num"></span></div>
</section>'''

ROD = 'Exemplo fictício: TED de R$ 1.500,00 pelo Banco do Brasil. Posições do padrão FEBRABAN v10.11 (segmentos A, J e O); campos em cinza claro vão em branco ou zero na remessa.'
html_slides = ''
html_slides += '''
<section class="slide capa">
  <div><h1 style="font-size:48px">A linha de 240 caracteres: 4 modelos</h1>
  <p class="sub">Refinamentos da ideia 3. Todos partem do arquivo inteiro e chegam a cada caractere, com a contagem numerada em cima de cada casa.</p></div>
  <div class="meta"><b>Arquivo de exemplo:</b> 6 linhas, 1 lote de TED. Header e trailers coerentes entre si (trailer do lote conta 4 registros e soma R$ 1.500,00; trailer do arquivo conta 6). Dados fictícios.</div>
</section>'''
for i, (f, h) in enumerate([(modelo1, 500), (modelo2, 480), (modelo3, 420), (modelo4, 460)]):
    o, t, s = f()
    html_slides += slide(f'Modelo {i+1}', t, s, svg(o, h), ROD)
o, t, s = outros()
html_slides += slide('Extra', t, s, svg(o, 500), 'Exemplos fictícios. J: boleto de R$ 1.500,00 (o mesmo da ideia 4). O: conta de energia de R$ 350,00. Posições FEBRABAN v10.11.')

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
head = open(D + 'index.html').read().split('<!-- ABERTURA -->')[0]
head = head.replace('href="estilo.css"', 'href="../estilo.css"')
open(D + 'prototipos/linha-240-modelos.html', 'w').write(head + html_slides + '\n</body>\n</html>\n')
o, t, s_ = mesclado()
open(D + 'prototipos/linha-240-mesclado.html', 'w').write(head + slide('Modelo 3 + 4', t, s_, svg(o, 470), ROD) + '\n</body>\n</html>\n')
print('ok')
