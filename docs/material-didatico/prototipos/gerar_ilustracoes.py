import sys
sys.path.insert(0, '.')
L = '0010001300001A0000182370123450000000567890 AGROPECUARIA BOA VISTA LTDA   NF12345             15122026BRL000000000000000000000000150000                    00000000000000000000000                                                    0          '
HL = '00100011C2041046'  # header de lote: banco, lote, tipo 1, C, serviço 20, forma 41, versão 046
assert len(L) == 240

TINTA = '#1b1a17'; CINZA = '#b9b3a6'

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;')

def tira(texto, ini, fim, x0, y, fs=15, cor=TINTA, pos0=None):
    """Desenha as posições ini..fim (1-based) de texto, um caractere por coluna; brancos viram ponto claro."""
    cw = fs * 0.6
    out = []
    for p in range(ini, fim + 1):
        ch = texto[p - 1]
        x = x0 + (p - ini) * cw + cw / 2
        if ch == ' ':
            out.append(f'<text x="{x:.1f}" y="{y}" text-anchor="middle" fill="{CINZA}" class="mono" font-size="{fs}">·</text>')
        else:
            out.append(f'<text x="{x:.1f}" y="{y}" text-anchor="middle" fill="{cor}" class="mono" font-size="{fs}" font-weight="700">{esc(ch)}</text>')
    return '\n'.join(out)

def xpos(p, ini, x0, fs):
    return x0 + (p - ini) * fs * 0.6

# ---------------------------------------------------------------- Ideia 1 — zoom
def ideia1():
    fs = 14; cw = fs * .6
    # trechos mostrados ampliados: 1-73 e 94-134
    X1 = 40; X2 = X1 + 73 * cw + 46
    ytxt = 268
    def X(p):
        return xpos(p, 1, X1, fs) if p <= 73 else xpos(p, 94, X2, fs)
    campos = [
        (1, 3, '#0b5cad', '1', 'Banco', 'quem vai ler: 001'),
        (14, 14, '#5b3fa0', '2', 'Segmento', 'A = transferência'),
        (18, 20, '#8f5b00', '3', 'Câmara', '018 = TED'),
        (21, 43, '#1d6b4f', '4', 'Conta do favorecido', 'banco 237 · ag. 01234-5 · conta 56789-0'),
        (44, 73, '#b3202c', '5', 'Nome do favorecido', '30 posições, completadas com brancos'),
        (94, 101, '#0b5cad', '6', 'Data do pagamento', '15122026 = 15/12/2026'),
        (120, 134, '#1d6b4f', '7', 'Valor', '…150000 = R$ 1.500,00'),
    ]
    o = []
    # janela do arquivo (miniatura real)
    o.append('<rect x="0" y="0" width="1136" height="150" rx="10" fill="#fff" stroke="#c9c4b8"/>')
    o.append('<rect x="0" y="0" width="1136" height="26" rx="10" fill="#f3f0e8"/><rect x="0" y="16" width="1136" height="10" fill="#f3f0e8"/>')
    o.append('<circle cx="16" cy="13" r="5" fill="#e0a39f"/><circle cx="32" cy="13" r="5" fill="#e6cf8f"/><circle cx="48" cy="13" r="5" fill="#a9d3bf"/>')
    o.append('<text x="568" y="17" text-anchor="middle" font-size="12" fill="#7a756a">remessa.rem · aberto num editor de texto</text>')
    linhas = [
        '0010000         2' + '1' * 0,
        HL, L, L[:13].replace('00001A', '00002B') + 'B', HL[:7] + '5', '00199999',
    ]
    # miniatura: usamos a linha A real e versões curtas das demais (só o começo importa na miniatura)
    mini = [('0010000         21234567800019' + ' ' * 210)[:240], (HL + ' ' * 224)[:240], L, ('0010001300002B' + ' ' * 226)[:240], ('00100015' + ' ' * 232)[:240], ('00199999' + ' ' * 232)[:240]]
    for i, t in enumerate(mini):
        y = 46 + i * 17
        o.append(f'<text x="14" y="{y}" class="mono" font-size="6.9" fill="#7a756a" style="white-space:pre">{esc(t)}</text>')
    # destaque da linha A
    o.append('<rect x="8" y="69" width="1120" height="14" rx="4" fill="#fcf1d8" fill-opacity=".6" stroke="#8f5b00" stroke-width="1.5"/>')
    o.insert(len(o) - 1, '')
    # lupa: trapézio da linha para a tira ampliada
    o.append(f'<path d="M8 83 L{X1-14} 232 H{X(134)+cw+14} L1128 83 Z" fill="#fcf1d8" fill-opacity=".35" stroke="#8f5b00" stroke-dasharray="4 4"/>')
    o.append(f'<rect x="{X1-14}" y="232" width="{X(134)+cw+28-X1}" height="52" rx="10" fill="#fff" stroke="#8f5b00" stroke-width="2"/>')
    o.append(tira(L, 1, 73, X1, ytxt, fs))
    o.append(f'<text x="{X1+73*cw+23}" y="{ytxt}" text-anchor="middle" font-size="16" fill="#7a756a">…</text>')
    o.append(tira(L, 94, 134, X2, ytxt, fs))
    # régua de posições
    for p in (1, 14, 18, 21, 44, 73, 94, 120, 134):
        o.append(f'<text x="{X(p)+cw/2:.1f}" y="226" text-anchor="middle" class="mono" font-size="10" fill="#7a756a">{p}</text>')
    # círculos, números e legendas
    lab_y = [330, 372, 330, 372, 330, 372, 330]
    for k, (a, b, cor, n, tit, sub) in enumerate(campos):
        xa = X(a) - 3; xb = X(b) + cw + 3
        o.append(f'<rect x="{xa:.1f}" y="{ytxt-19}" width="{xb-xa:.1f}" height="26" rx="13" fill="{cor}" fill-opacity=".12" stroke="{cor}" stroke-width="2"/>')
        xm = (xa + xb) / 2
        ly = lab_y[k]
        o.append(f'<path d="M{xm:.1f} {ytxt+8} V{ly-24}" stroke="{cor}" stroke-width="1.6"/>')
        o.append(f'<circle cx="{xm:.1f}" cy="{ly-12}" r="11" fill="{cor}"/><text x="{xm:.1f}" y="{ly-8}" text-anchor="middle" fill="#fff" font-size="12" font-weight="800">{n}</text>')
    # legenda numerada em colunas
    o.append('<g font-size="13.5">')
    for k, (a, b, cor, n, tit, sub) in enumerate(campos):
        col = k % 4; row = k // 4
        x = 40 + col * 274; y = 408 + row * 44
        o.append(f'<circle cx="{x+10}" cy="{y-5}" r="10" fill="{cor}"/><text x="{x+10}" y="{y-1}" text-anchor="middle" fill="#fff" font-size="11" font-weight="800">{n}</text>')
        o.append(f'<text x="{x+28}" y="{y}" font-weight="800" fill="{TINTA}">{tit} <tspan font-weight="400" fill="#7a756a" class="mono" font-size="11.5">{a}-{b}</tspan></text>')
        o.append(f'<text x="{x+28}" y="{y+18}" fill="#4a4740" font-size="12.5">{sub}</text>')
    o.append('</g>')
    return f'<svg viewBox="0 0 1136 480" width="1136" height="480">{"".join(o)}</svg>'

# ---------------------------------------------------------------- Ideia 2 — do ERP para o arquivo
def ideia2():
    fs = 14; cw = fs * .6
    o = []
    # cartão do título (esquema)
    o.append('<rect x="0" y="0" width="430" height="270" rx="12" fill="#fff" stroke="#c9c4b8"/>')
    o.append('<rect x="0" y="0" width="430" height="34" rx="12" fill="#e3f1ea"/><rect x="0" y="22" width="430" height="12" fill="#e3f1ea"/>')
    o.append('<text x="16" y="22" font-weight="800" font-size="14" fill="#1d6b4f">Título no AgriManager</text><text x="414" y="22" text-anchor="end" font-size="11" fill="#7a756a">esquema, não é a tela real</text>')
    rows = [
        ('Serviço · Finalidade', '20 Fornecedor · 41 TED outro titular', '#d4572a'),
        ('Conta do fornecedor', 'Bradesco · ag. 1234-5 · c/c 56789-0', '#1d6b4f'),
        ('Fornecedor', 'Agropecuária Boa Vista Ltda', '#b3202c'),
        ('Documento', 'NF12345', '#8f5b00'),
        ('Data de pagamento', '15/12/2026', '#0b5cad'),
        ('Valor', 'R$ 1.500,00', '#5b3fa0'),
    ]
    ry = []
    for i, (k, v, cor) in enumerate(rows):
        y = 62 + i * 35
        ry.append(y)
        o.append(f'<rect x="12" y="{y-17}" width="406" height="30" rx="7" fill="{cor}" fill-opacity=".08"/>')
        o.append(f'<rect x="12" y="{y-17}" width="5" height="30" rx="2" fill="{cor}"/>')
        o.append(f'<text x="26" y="{y+3}" font-size="12" fill="#7a756a">{k}</text><text x="160" y="{y+3}" font-size="13.5" font-weight="700" fill="{TINTA}">{v}</text>')
    # linhas do arquivo
    X0 = 470
    o.append(f'<text x="{X0}" y="22" font-weight="800" font-size="14" fill="#0b5cad">No arquivo de remessa</text>')
    # header de lote (1-16)
    o.append(f'<text x="{X0+150}" y="87" font-size="12" fill="#7a756a">← header do lote, posições 1-16</text>')
    o.append(f'<rect x="{X0-6}" y="66" width="{16*cw+12}" height="30" rx="7" fill="#fff" stroke="#c9c4b8"/>')
    o.append(tira(HL, 1, 16, X0, 87, fs))
    # detalhe A: dois trechos 21-73 e 74-134
    o.append(f'<text x="{X0+620}" y="128" font-size="12" fill="#7a756a" text-anchor="end">detalhe, segmento A, posições 21-93</text>')
    o.append(f'<rect x="{X0-6}" y="136" width="{73*cw+12}" height="30" rx="7" fill="#fff" stroke="#c9c4b8"/>')
    o.append(tira(L, 21, 93, X0, 157, fs))
    o.append(f'<text x="{X0+350}" y="198" font-size="12" fill="#7a756a" text-anchor="end">continuação, posições 94-134</text>')
    o.append(f'<rect x="{X0-6}" y="206" width="{41*cw+12}" height="30" rx="7" fill="#fff" stroke="#c9c4b8"/>')
    o.append(tira(L, 94, 134, X0, 227, fs))
    def hl(texto_ini, a, b, ylin, cor):
        xa = X0 + (a - texto_ini) * cw - 2; xb = X0 + (b - texto_ini + 1) * cw + 2
        o.append(f'<rect x="{xa:.1f}" y="{ylin-16}" width="{xb-xa:.1f}" height="22" rx="6" fill="{cor}" fill-opacity=".16" stroke="{cor}" stroke-width="1.8"/>')
        return xa, xb
    alvos = [
        hl(1, 10, 13, 87, '#d4572a'),
        hl(21, 21, 43, 157, '#1d6b4f'),
        hl(21, 44, 73, 157, '#b3202c'),
        hl(21, 74, 93, 157, '#8f5b00'),
        hl(94, 94, 101, 227, '#0b5cad'),
        hl(94, 120, 134, 227, '#5b3fa0'),
    ]
    yl = [87, 157, 157, 157, 227, 227]
    for i, ((xa, xb), (k, v, cor)) in enumerate(zip(alvos, rows)):
        xm = (xa + xb) / 2
        y1 = ry[i]; yt = yl[i] - 16
        o.append(f'<path d="M418 {y1} C 470 {y1}, {xm:.1f} {yt-34}, {xm:.1f} {yt-4}" fill="none" stroke="{cor}" stroke-width="1.8" stroke-opacity=".9" marker-end="url(#seta)"/>')
    o.append('<g font-size="13" fill="#4a4740">')
    o.append('<text x="0" y="306"><tspan font-weight="800" fill="#1b1a17">O que o cliente aprende:</tspan> cada dado que ele preenche no ERP vira um trecho fixo da linha. Se o cadastro estiver errado, a linha sai errada.</text>')
    o.append('<text x="0" y="330">Repare que a finalidade não fica no detalhe: ela vai para o header do lote (posições 12-13), e por isso TED e boleto ficam em lotes separados.</text>')
    o.append('</g>')
    return f'<svg viewBox="0 0 1136 340" width="1136" height="340">{"".join(o)}</svg>'

# ---------------------------------------------------------------- Ideia 3 — grade de 240 casas
def ideia3():
    grupos = [
        ((1, 14), '#c9c4b8', 'Controle: banco, lote, tipo, sequência, segmento'),
        ((15, 20), '#8f5b00', 'Movimento e câmara'),
        ((21, 43), '#1d6b4f', 'Banco, agência e conta do favorecido'),
        ((44, 73), '#b3202c', 'Nome do favorecido'),
        ((74, 93), '#d4572a', 'Seu número (documento)'),
        ((94, 101), '#0b5cad', 'Data do pagamento'),
        ((102, 119), '#9db9d8', 'Moeda'),
        ((120, 134), '#5b3fa0', 'Valor'),
        ((135, 230), '#e4e0d6', 'Campos de retorno, informações e finalidade (zeros ou brancos na remessa)'),
        ((231, 240), '#7a756a', 'Ocorrências (o banco preenche no retorno)'),
    ]
    def cor(p):
        for (a, b), c, _ in grupos:
            if a <= p <= b:
                return c
    cw, ch = 17.6, 30
    o = []
    for r in range(4):
        y = 10 + r * (ch + 14)
        o.append(f'<text x="0" y="{y+20}" class="mono" font-size="11" fill="#7a756a">{r*60+1:>3}</text>')
        for c in range(60):
            p = r * 60 + c + 1
            x = 34 + c * cw
            k = cor(p); t = L[p - 1]
            claro = k in ('#e4e0d6', '#9db9d8', '#c9c4b8')
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{cw-1.5:.1f}" height="{ch}" rx="3" fill="{k}" fill-opacity="{1 if not claro else .9}"/>')
            if t != ' ':
                o.append(f'<text x="{x+(cw-1.5)/2:.1f}" y="{y+20}" text-anchor="middle" class="mono" font-size="12.5" font-weight="700" fill="{"#1b1a17" if claro else "#fff"}">{esc(t)}</text>')
    brancos = L.count(' ')
    o.append('<g font-size="13">')
    for i, ((a, b), c, txt) in enumerate(grupos):
        col = i % 2; row = i // 2
        x = 34 + col * 540; y = 210 + row * 24
        o.append(f'<rect x="{x}" y="{y-12}" width="16" height="16" rx="3" fill="{c}"/><text x="{x+24}" y="{y+1}" fill="#1b1a17"><tspan class="mono" fill="#7a756a" font-size="11.5">{a:>3}-{b:<3}</tspan>  {txt}</text>')
    o.append('</g>')
    return f'<svg viewBox="0 0 1136 330" width="1136" height="330">{"".join(o)}</svg>', brancos

# ---------------------------------------------------------------- Ideia 4 — boleto anotado
def ideia4():
    ld = ('0019000009', '01234567004', '00000123174', '2', '16610000150000')
    bar = '00192166100001500000000001234567000000012317'
    # grupos: (rótulo, cor)
    B, Lv, DV, K, FV = '#0b5cad', '#1d6b4f', '#b3202c', '#8f5b00', '#5b3fa0'
    # mapa de cores por dígito na linha digitável
    cores_ld = [B]*4 + [Lv]*5 + [DV] + [Lv]*10 + [DV] + [Lv]*10 + [DV] + [K] + [FV]*14
    num_ld = ['1']*4 + ['2']*5 + ['✕'] + ['2']*10 + ['✕'] + ['2']*10 + ['✕'] + ['3'] + ['4']*14
    cores_bar = [B]*4 + [K] + [FV]*14 + [Lv]*25
    o = []
    # boleto desenhado
    o.append('<rect x="0" y="0" width="1136" height="190" rx="12" fill="#fff" stroke="#c9c4b8"/>')
    o.append('<rect x="18" y="16" width="92" height="34" rx="6" fill="#f3f0e8"/><text x="64" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#4a4740">Banco</text>')
    o.append('<path d="M122 14 V52" stroke="#c9c4b8" stroke-width="2"/><text x="136" y="40" class="mono" font-size="17" font-weight="700" fill="#1b1a17">001-9</text><path d="M200 14 V52" stroke="#c9c4b8" stroke-width="2"/>')
    # linha digitável com espaços entre campos, como impressa
    fs = 19; cw = fs * .6; x = 218; i = 0
    sep = {5: 4, 10: 14, 15: 4, 21: 14, 26: 4, 32: 14, 33: 14}  # espaço depois do índice (ponto e espaço)
    pos_x = []
    flat = ''.join(ld)
    for idx, d in enumerate(flat):
        pos_x.append(x)
        o.append(f'<rect x="{x-1:.1f}" y="18" width="{cw+2:.1f}" height="30" rx="3" fill="{cores_ld[idx]}" fill-opacity=".14"/>')
        o.append(f'<text x="{x+cw/2:.1f}" y="40" text-anchor="middle" class="mono" font-size="{fs}" font-weight="700" fill="{cores_ld[idx]}">{d}</text>')
        if cores_ld[idx] == DV:
            o.append(f'<path d="M{x:.1f} 46 L{x+cw:.1f} 20" stroke="{DV}" stroke-width="1.6"/>')
        x += cw
        if idx + 1 in sep:
            if idx + 1 in (5, 15, 26):
                o.append(f'<text x="{x+1:.1f}" y="40" class="mono" font-size="{fs}" fill="#7a756a">.</text>')
            x += sep[idx + 1]
    # campos do boleto
    o.append('<g font-size="11.5" fill="#7a756a">')
    o.append('<rect x="18" y="66" width="760" height="44" rx="4" fill="none" stroke="#e4e0d6"/><text x="26" y="80">Beneficiário</text><text x="26" y="100" font-size="14" font-weight="700" fill="#1b1a17">Fornecedor Exemplo Ltda</text>')
    o.append('<rect x="786" y="66" width="160" height="44" rx="4" fill="none" stroke="#e4e0d6"/><text x="794" y="80">Vencimento</text><text x="794" y="100" font-size="14" font-weight="700" fill="#5b3fa0">15/12/2026</text>')
    o.append('<rect x="954" y="66" width="164" height="44" rx="4" fill="none" stroke="#e4e0d6"/><text x="962" y="80">Valor do documento</text><text x="962" y="100" font-size="14" font-weight="700" fill="#5b3fa0">1.500,00</text>')
    o.append('</g>')
    # barras decorativas a partir dos dígitos (largura varia com o dígito: só ilustração)
    bx = 18
    for d in bar * 2:
        w = 1.4 + (int(d) % 3) * 1.1
        o.append(f'<rect x="{bx:.1f}" y="128" width="{w:.1f}" height="46" fill="#1b1a17"/>')
        bx += w + 1.6 + (int(d) % 2) * 1.2
        if bx > 600:
            break
    o.append('<text x="640" y="150" font-size="13" fill="#4a4740">As barras codificam os 44 dígitos do código de barras (desenho ilustrativo).</text>')
    o.append('<text x="640" y="170" font-size="13" fill="#4a4740">O leitor óptico lê as barras; a pessoa digita a linha de cima.</text>')
    # seta para o arquivo
    o.append('<path d="M568 196 V236" stroke="#1b1a17" stroke-width="2.5" marker-end="url(#seta)"/>')
    o.append('<text x="584" y="222" font-size="13.5" font-weight="700" fill="#1b1a17">no arquivo vai o código de barras, não a linha digitável</text>')
    # tira do segmento J 18-61
    fs2 = 19; cw2 = fs2 * .6; X0 = 568 - 44 * cw2 / 2
    o.append(f'<rect x="{X0-90}" y="246" width="{44*cw2+180}" height="46" rx="10" fill="#fff" stroke="#1b1a17" stroke-width="1.5"/>')
    o.append(f'<text x="{X0-80}" y="275" class="mono" font-size="13" fill="#7a756a">…J00</text>')
    for i, d in enumerate(bar):
        x = X0 + i * cw2
        o.append(f'<rect x="{x-1:.1f}" y="254" width="{cw2+2:.1f}" height="30" rx="3" fill="{cores_bar[i]}" fill-opacity=".14"/>')
        o.append(f'<text x="{x+cw2/2:.1f}" y="276" text-anchor="middle" class="mono" font-size="{fs2}" font-weight="700" fill="{cores_bar[i]}">{d}</text>')
    o.append(f'<text x="{X0+44*cw2+12}" y="275" class="mono" font-size="13" fill="#7a756a">FORNEC…</text>')
    o.append(f'<text x="{X0}" y="308" class="mono" font-size="11" fill="#7a756a">18</text><text x="{X0+44*cw2}" y="308" text-anchor="end" class="mono" font-size="11" fill="#7a756a">61</text>')
    # legenda
    leg = [(B, 'Banco e moeda: mesmo lugar nos dois'), (Lv, 'Campo livre: vai para o fim'), (K, 'DV geral: sobe para a 5ª posição'),
           (FV, 'Vencimento e valor: vêm logo depois do DV geral'), (DV, '3 dígitos de conferência: só existem na linha digitável')]
    o.append('<g font-size="13">')
    for i, (c, t) in enumerate(leg):
        x = 0 + (i % 3) * 380; y = 336 + (i // 3) * 24
        o.append(f'<rect x="{x}" y="{y-12}" width="16" height="16" rx="3" fill="{c}"/><text x="{x+24}" y="{y+1}" fill="#1b1a17">{t}</text>')
    o.append('</g>')
    return f'<svg viewBox="0 0 1136 370" width="1136" height="370">{"".join(o)}</svg>'

i1 = ideia1(); i2 = ideia2(); i3, brancos = ideia3(); i4 = ideia4()

def slide(n, titulo, para, sub, svg, pros, contras):
    return f'''
<section class="slide">
  <div class="topo"><span class="parte">Ideia {n} · {para}</span></div>
  <h1 style="font-size:34px">{titulo}</h1>
  <p class="sub" style="font-size:17px;margin-top:6px">{sub}</p>
  <div class="corpo" style="margin-top:14px">{svg}</div>
  <div class="rodape" style="align-items:flex-start"><span class="fonte" style="max-width:1080px"><b style="color:#1d6b4f">A favor:</b> {pros} &nbsp; <b style="color:#b3202c">Contra:</b> {contras}</span><span class="num"></span></div>
</section>'''

head = open('/home/user/repo/docs/material-didatico/index.html').read().split('<!-- ABERTURA -->')[0]
head = head.replace('<link rel="stylesheet" href="estilo.css">', '<link rel="stylesheet" href="../estilo.css">').replace('url(fontes/', 'url(../fontes/')
corpo = ''
corpo += '''
<section class="slide capa">
  <div><h1 style="font-size:50px">Como mostrar o arquivo por dentro</h1>
  <p class="sub">Quatro ideias de ilustração para substituir as barras da Parte 2. Todas usam o mesmo pagamento de exemplo, com o texto real da linha.</p></div>
  <div class="meta"><b>Exemplo:</b> TED de R$ 1.500,00 para a Agropecuária Boa Vista, em 15/12/2026, pelo Banco do Brasil. Dados fictícios; posições do padrão FEBRABAN v10.11.</div>
</section>'''
corpo += slide(1, 'Zoom no arquivo', 'sua sugestão, refinada', 'O arquivo aparece como é, num editor de texto. Uma lupa amplia a linha do pagamento e cada trecho é circulado e numerado.', i1,
               'é o que a pessoa vê ao abrir o arquivo; funciona para qualquer segmento, trocando a linha.',
               'uma linha tem 240 caracteres e não cabe legível inteira; mostra só os trechos que importam (aqui, 1-73 e 94-134).')
corpo += slide(2, 'Do título no ERP para a linha do arquivo', 'a mais útil para clientes', 'Cada dado preenchido no AgriManager tem uma cor; a mesma cor marca onde ele cai no arquivo.', i2,
               'liga o que o cliente faz no ERP ao que o banco recebe; explica por que cadastro errado gera rejeição.',
               'precisa de uma tela real do ERP para a versão final; hoje é um esquema.')
corpo += slide(3, 'A linha inteira como grade de 240 casas', 'para mostrar o todo', f'A linha quebrada em 4 fileiras de 60 casas, cada casa um caractere, colorida por campo. Neste exemplo, {brancos} das 240 casas ficam em branco.', i3,
               'mostra a linha completa e o quanto dela é espaço; bom para o slide “CNAB em uma frase”.',
               'quebrar a linha em fileiras pode confundir quem ainda não sabe que é uma linha só; precisa de legenda.')
corpo += slide(4, 'Boleto anotado', 'para o segmento J', 'Um boleto desenhado com a linha digitável colorida por bloco. Logo abaixo, o código de barras como vai no arquivo, com as mesmas cores.', i4,
               'troca as linhas cruzadas por cores; o leitor compara os dois e enxerga o que sumiu e o que mudou de lugar.',
               'a regra de conversão ainda exige atenção; para o cliente basta a frase da seta, e o resto fica no material interno.')
html = head + corpo + '\n</body>\n</html>\n'
import os
os.makedirs('/home/user/repo/docs/material-didatico/prototipos', exist_ok=True)
open('/home/user/repo/docs/material-didatico/prototipos/ilustracoes-arquivo.html', 'w').write(html)
print('ok', brancos)
