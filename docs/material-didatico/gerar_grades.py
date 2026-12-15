"""Gera as páginas "casa por casa" da Parte 2 (o arquivo por dentro) e as grava em index.html.

Cada página mostra uma linha do arquivo de exemplo (arquivo_exemplo.py) em 4 fileiras de 60 casas,
com a posição numerada em cima de cada casa e a leitura de cada campo embaixo.
As páginas entram em index.html entre os marcadores <!-- GRADES:nome --> e <!-- /GRADES:nome -->.

Uso: python3 docs/material-didatico/gerar_grades.py
Posições: Padrão FEBRABAN 240 v10.11 (resumidas em docs/consulta/comum).
"""
import os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import arquivo_exemplo as ex

TINTA = '#1b1a17'
CINZA = '#7a756a'
CLARO = {'#e8c77e', '#a9c4e2', '#e4e0d6', '#f1ead8', '#f3dca6'}  # fundos claros levam texto escuro

# cores fixas por papel do campo, iguais em todas as páginas
C_CTRL, C_SEG, C_MOV = '#7a756a', TINTA, '#e8c77e'
C_CONTA, C_NOME, C_SEU = '#1d6b4f', '#b3202c', '#d4572a'
C_DATA, C_VALOR, C_COD = '#0b5cad', '#5b3fa0', '#8f5b00'
C_BRANCO, C_LIVRE, C_FIM, C_OCORR = '#e4e0d6', '#f1ead8', '#f3dca6', '#4a4740'


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;')


def F(a, b, cor):
    return (a, b, cor)


def cor_de(campos, p):
    for a, b, c in campos:
        if a <= p <= b:
            return c
    return C_BRANCO


# ------------------------------------------------------------------ peças de desenho
def grade(linha, campos, x0, y0, cw=18.2, ch=22, gap=60, numfs=7.2, chfs=12, linhas=4):
    """240 casas em fileiras de 60, número da posição em cima de cada casa e setas de continuação."""
    o = []
    for r in range(linhas):
        y = y0 + r * (ch + gap)
        for c in range(60):
            p = r * 60 + c + 1
            x = x0 + c * cw
            k = cor_de(campos, p)
            t = linha[p - 1]
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{cw-1.4:.1f}" height="{ch}" rx="2.5" fill="{k}"/>')
            if t != ' ':
                o.append(f'<text x="{x+(cw-1.4)/2:.1f}" y="{y+ch/2+chfs*0.36:.1f}" text-anchor="middle" class="mono" '
                         f'font-size="{chfs}" font-weight="700" fill="{TINTA if k in CLARO else "#fff"}">{esc(t)}</text>')
            dez = p % 10 == 0 or c == 0
            o.append(f'<text x="{x+(cw-1.4)/2:.1f}" y="{y-3.5}" text-anchor="middle" class="mono" font-size="{numfs}" '
                     f'fill="{TINTA if dez else "#b0aa9d"}" font-weight="{700 if dez else 400}">{p}</text>')
        if r < linhas - 1:
            xr = x0 + 60 * cw + 2
            o.append(f'<path d="M{xr} {y+ch/2} h10 v{ch/2+gap/2}" fill="none" stroke="{CINZA}" stroke-width="1.4"/>')
            o.append(f'<path d="M{x0-12} {y+ch+gap/2} v{ch/2+gap/2} h8" fill="none" stroke="{CINZA}" stroke-width="1.4" marker-end="url(#seta-cinza)"/>')
    return '\n'.join(o)


def anotacoes(anot, campos, x0, y0, cw=18.2, ch=22, gap=60, fs=11):
    """Chave embaixo de cada trecho, com o nome do campo e a leitura. Cada trecho fica numa fileira só."""
    o = []
    for a, b, t, l in anot:
        r = (a - 1) // 60
        assert (b - 1) // 60 == r, (a, b, t)
        y = y0 + r * (ch + gap) + ch + 6
        xa = x0 + ((a - 1) % 60) * cw
        xb = x0 + ((b - 1) % 60 + 1) * cw - 1.4
        cor = cor_de(campos, a)
        cor = CINZA if cor in CLARO else cor
        o.append(f'<path d="M{xa+1:.1f} {y} v5 h{xb-xa-2:.1f} v-5" fill="none" stroke="{cor}" stroke-width="1.4"/>')
        xm = (xa + xb) / 2
        if t:
            o.append(f'<text x="{xm:.1f}" y="{y+19}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{cor}">{esc(t)}</text>')
        if l:
            o.append(f'<text x="{xm:.1f}" y="{y+33}" text-anchor="middle" font-size="{fs-0.5}" fill="#4a4740">{esc(l)}</text>')
    return '\n'.join(o)


def fita(linha, campos, x0, y0, w, h=10):
    cw = w / 240
    o = [f'<rect x="{x0+(p-1)*cw:.2f}" y="{y0}" width="{cw+0.3:.2f}" height="{h}" fill="{cor_de(campos, p)}"/>' for p in range(1, 241)]
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{TINTA}" stroke-width="1"/>')
    return '\n'.join(o)


def barras_arquivo(arquivo, destaque, campos_dest, linha_dest):
    """O arquivo em barras, uma por linha (cinza onde há caractere), com a linha da página em destaque."""
    o = ['<text x="0" y="12" font-size="12" font-weight="800" fill="#7a756a">O ARQUIVO · CADA BARRA É UMA LINHA DE 240 CARACTERES</text>']
    for k, (n, l) in enumerate(arquivo):
        y = 22 + k * 14
        dest = k == destaque
        o.append(f'<text x="140" y="{y+8.5}" text-anchor="end" font-size="10.5" font-weight="{800 if dest else 500}" fill="{"#8f5b00" if dest else CINZA}">{n}</text>')
        if dest:
            o.append(fita(linha_dest, campos_dest, 150, y, 986, 10))
            o.append(f'<rect x="147" y="{y-3}" width="992" height="16" rx="3" fill="none" stroke="#8f5b00" stroke-width="1.6"/>')
        else:
            w = 986 / 240
            for p in range(240):
                if l[p] != ' ':
                    o.append(f'<rect x="{150+p*w:.1f}" y="{y}" width="{w+.3:.1f}" height="10" fill="#c9c4b8"/>')
            o.append(f'<rect x="150" y="{y}" width="986" height="10" fill="none" stroke="#e4e0d6"/>')
    yb = 22 + len(arquivo) * 14 + 14
    o.append(f'<text x="1136" y="{yb}" text-anchor="end" font-size="11" fill="#7a756a">cinza = posição com caractere · vazio = espaço em branco</text>')
    return '\n'.join(o), yb


def mapa_arquivo(destaques, titulo):
    """O arquivo completo (4 lotes, 16 linhas) como uma fileira de etiquetas, com a(s) linha(s) da página em destaque."""
    n = len(ex.ESTRUTURA)
    o = [f'<text x="0" y="12" font-size="12" font-weight="800" fill="#7a756a">{esc(titulo)} · {n} LINHAS</text>']
    passo = 1136 / n
    xs_dest = [i * passo + (passo - 5) / 2 for i in destaques]
    w = passo - 5
    y = 24
    centros = []
    # caixas dos lotes atrás das etiquetas
    for lote, (nome, cor) in ex.LOTES.items():
        idx = [i for i, (_, l) in enumerate(ex.ESTRUTURA) if l == lote]
        xa = idx[0] * passo - 2
        xb = idx[-1] * passo + w + 2
        o.append(f'<rect x="{xa:.1f}" y="{y-4}" width="{xb-xa:.1f}" height="44" rx="7" fill="{cor}" fill-opacity=".09" stroke="{cor}" stroke-opacity=".5"/>')
        xm, anc = (xa + xb) / 2, 'middle'
        perto = [xd for xd in xs_dest if abs(xd - xm) < 75]
        if perto:  # a seta passaria por cima do rótulo: joga o rótulo para o outro lado do lote
            xm, anc = ((xb - 6), 'end') if perto[0] < (xa + xb) / 2 else ((xa + 6), 'start')
        o.append(f'<text x="{xm:.1f}" y="{y+54}" text-anchor="{anc}" font-size="11" font-weight="700" fill="{cor}">{nome}</text>')
    for i, (rot, lote) in enumerate(ex.ESTRUTURA):
        x = i * passo
        dest = i in destaques
        cor = ex.LOTES[lote][1] if lote else '#0b5cad'
        fundo = '#8f5b00' if dest else '#fff'
        o.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="36" rx="5" fill="{fundo}" stroke="{"#8f5b00" if dest else cor}" stroke-width="{2 if dest else 1}"/>')
        partes = rot.split('|')
        tc = '#fff' if dest else TINTA
        if len(partes) == 1:
            o.append(f'<text x="{x+w/2:.1f}" y="{y+23}" text-anchor="middle" font-size="14" font-weight="800" fill="{tc}">{partes[0]}</text>')
        else:
            o.append(f'<text x="{x+w/2:.1f}" y="{y+16}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{tc}">{partes[0]}</text>')
            o.append(f'<text x="{x+w/2:.1f}" y="{y+29}" text-anchor="middle" font-size="10.5" fill="{tc}">{partes[1]}</text>')
        centros.append(x + w / 2)
    return '\n'.join(o), centros, y + 36


def seta_para_grade(xc, y_de, y_ate, texto):
    o = [f'<path d="M{xc:.1f} {y_de+2} V{y_ate}" stroke="#8f5b00" stroke-width="2" marker-end="url(#seta)"/>']
    if xc < 700:
        o.append(f'<text x="{xc+12:.1f}" y="{y_ate-2}" font-size="12" font-weight="800" fill="#8f5b00">{esc(texto)}</text>')
    else:
        o.append(f'<text x="{xc-12:.1f}" y="{y_ate-2}" text-anchor="end" font-size="12" font-weight="800" fill="#8f5b00">{esc(texto)}</text>')
    return '\n'.join(o)


# ------------------------------------------------------------------ campos e leituras de cada linha
CTRL = [F(1, 13, C_CTRL)]

CAMPOS_HA = [F(1, 7, C_CTRL), F(8, 8, C_SEG), F(9, 17, C_BRANCO), F(18, 32, C_SEU), F(33, 52, C_VALOR), F(53, 72, C_CONTA),
             F(73, 102, C_NOME), F(103, 132, C_DATA), F(133, 142, C_BRANCO), F(143, 143, C_COD), F(144, 157, '#4a8bd0'),
             F(158, 163, C_CTRL), F(164, 166, C_COD), F(167, 171, C_BRANCO), F(172, 211, C_LIVRE), F(212, 240, C_BRANCO)]
ANOT_HA = [
    (1, 3, 'banco', '001'), (4, 7, 'lote', '0000'), (8, 8, 'tipo', '0'), (9, 17, 'brancos', ''),
    (18, 32, 'empresa', '2 = CNPJ · 12345678000190'), (33, 52, 'convênio no banco', '000123456 · 0126'),
    (53, 60, 'agência e conta →', ''),
    (61, 72, '← agência e conta', '1234-5 · 98765-4'), (73, 102, 'nome da empresa', 'FAZENDA EXEMPLO LTDA'),
    (103, 120, 'nome do banco →', ''),
    (121, 132, '← nome do banco', 'BANCO DO BRASIL S.A.'), (133, 142, 'brancos', ''),
    (143, 157, 'remessa, data e hora', '1 · 15/12/2026 · 09:30:00'), (158, 163, 'nº do arquivo', '000001'),
    (164, 166, 'versão', '103'), (167, 171, 'densidade', 'zeros'), (172, 180, 'uso do banco →', ''),
    (181, 191, '← uso do banco', 'brancos'), (192, 211, 'uso da empresa', 'brancos'), (212, 240, 'brancos (uso FEBRABAN)', ''),
]

CAMPOS_HL = [F(1, 7, C_CTRL), F(8, 8, C_SEG), F(9, 9, C_MOV), F(10, 13, C_COD), F(14, 16, C_CTRL), F(17, 17, C_BRANCO),
             F(18, 32, C_SEU), F(33, 52, C_VALOR), F(53, 72, C_CONTA), F(73, 102, C_NOME), F(103, 142, C_LIVRE),
             F(143, 177, '#4a8bd0'), F(178, 192, C_LIVRE), F(193, 222, '#4a8bd0'), F(223, 224, C_FIM), F(225, 230, C_BRANCO),
             F(231, 240, C_OCORR)]
ANOT_HL = [
    (1, 8, 'banco, lote, tipo', '001 · 0001 · 1'), (9, 16, 'serviço e forma', '20 fornec. · 41 TED'),
    (18, 32, 'empresa', '2 = CNPJ · 12345678000190'), (33, 52, 'convênio no banco', 'igual ao header do arquivo'),
    (53, 60, 'agência e conta →', ''),
    (61, 72, '← agência e conta', '1234-5 · 98765-4'), (73, 102, 'nome da empresa', 'FAZENDA EXEMPLO LTDA'),
    (103, 120, 'mensagem →', ''),
    (121, 142, '← mensagem', 'brancos'), (143, 172, 'endereço da empresa', 'RODOVIA BR 163 KM 10'), (173, 177, 'número', '0'),
    (178, 180, '', ''),
    (181, 192, '← complemento', 'brancos'), (193, 212, 'cidade', 'SORRISO'), (213, 222, 'CEP e UF', '78890-000 · MT'),
    (223, 230, 'indic. + brancos', '00'), (231, 240, 'ocorrências', 'vem no retorno'),
]

CAMPOS_A = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_MOV), F(18, 20, C_COD), F(21, 43, C_CONTA), F(44, 73, C_NOME),
            F(74, 93, C_SEU), F(94, 101, C_DATA), F(102, 119, '#a9c4e2'), F(120, 134, C_VALOR), F(135, 177, C_BRANCO),
            F(178, 217, C_LIVRE), F(218, 230, C_FIM), F(231, 240, C_OCORR)]
ANOT_A = [
    (1, 13, 'controle', 'banco 001, lote 1, tipo 3'), (14, 14, 'segm.', 'A'), (18, 20, 'câmara', '018 = TED'),
    (21, 43, 'conta do favorecido', '237 · 01234-5 · 56789-0'), (44, 60, 'nome do favorecido →', 'continua'),
    (61, 73, '← nome', 'fim do nome'), (74, 93, 'seu número', 'NF12345'), (94, 101, 'data', '15/12/2026'),
    (102, 119, 'moeda', 'BRL, zeros'),
    (121, 134, '← valor (começa na 120)', 'R$ 1.500,00'), (135, 177, 'o banco preenche no retorno', 'nosso número, data e valor reais'),
    (181, 217, 'outras informações', 'livre'), (218, 230, 'finalidade', 'brancos aqui'),
    (231, 240, 'ocorrências', 'vem no retorno'),
]

CAMPOS_B = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_BRANCO), F(18, 32, C_SEU), F(33, 127, C_CONTA),
            F(73, 87, C_LIVRE), F(128, 135, C_DATA), F(136, 150, C_VALOR), F(151, 226, C_BRANCO), F(227, 240, C_LIVRE)]
# F(73, 87) vem depois de F(33, 127) na lista, mas cor_de pega o primeiro que casa: reordena
CAMPOS_B = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_BRANCO), F(18, 32, C_SEU), F(33, 67, C_CONTA), F(68, 72, '#4f9a7c'),
            F(73, 87, C_LIVRE), F(88, 102, '#4f9a7c'), F(103, 117, C_CONTA), F(118, 125, '#4f9a7c'), F(126, 127, C_CONTA),
            F(128, 135, C_DATA), F(136, 150, C_VALOR), F(151, 226, C_BRANCO), F(227, 240, C_LIVRE)]
ANOT_B = [
    (1, 13, 'controle', 'banco 001, lote 1, tipo 3'), (14, 17, 'segm. B', '15-17: só no PIX'),
    (18, 32, 'favorecido', '2 = CNPJ · 98765432000110'), (33, 60, 'logradouro (informação 10) →', 'RUA DAS PALMEIRAS'),
    (61, 67, '← logr.', ''), (68, 72, 'nº', '100'), (73, 87, 'complemento', 'brancos'), (88, 102, 'bairro', 'CENTRO'),
    (103, 117, 'cidade', 'RONDONOPOLIS'), (118, 120, 'CEP →', ''),
    (121, 125, '← CEP', '78700-000'), (126, 127, 'UF', 'MT'), (128, 135, 'vencimento', '15/12/2026'),
    (136, 150, 'valor do documento', 'R$ 1.500,00'), (151, 180, 'demais valores (informação 12) →', 'zeros'),
    (181, 226, '← demais valores', 'zeros'), (227, 232, 'SIAPE', 'zeros'), (233, 240, 'ISPB', 'zeros'),
]

CAMPOS_J = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_MOV), F(18, 61, C_COD), F(62, 91, C_NOME), F(92, 99, '#4a8bd0'),
            F(100, 114, '#8a73c4'), F(115, 144, C_BRANCO), F(145, 152, C_DATA), F(153, 167, C_VALOR), F(168, 182, '#a9c4e2'),
            F(183, 202, C_SEU), F(203, 222, C_LIVRE), F(223, 224, C_CONTA), F(225, 230, C_BRANCO), F(231, 240, C_OCORR)]
ANOT_J = [
    (1, 13, 'controle', 'banco 001, lote 2, tipo 3'), (14, 14, 'segm.', 'J'), (15, 17, 'mov.', '000'),
    (18, 60, 'código de barras: 44 dígitos, de 18 a 61 →', 'banco 001 · moeda 9 · DV 2 · fator 1661 · valor 0000150000 · campo livre'),
    (61, 61, '', ''), (62, 91, 'beneficiário', 'FORNECEDOR EXEMPLO LTDA'), (92, 99, 'vencimento', '15/12/2026'),
    (100, 114, 'valor do título', 'R$ 1.500,00'), (115, 120, 'desc. →', ''),
    (121, 129, '← desconto', 'zeros'), (130, 144, 'mora e multa', 'zeros'), (145, 152, 'data pgto.', '15/12/2026'),
    (153, 167, 'valor do pagamento', 'R$ 1.500,00'), (168, 180, 'qtde. moeda →', 'zeros'),
    (181, 182, '', ''), (183, 202, 'seu número', 'NF67890'), (203, 222, 'nosso número', 'brancos'), (223, 224, 'moeda', '09'),
    (225, 230, 'brancos', ''), (231, 240, 'ocorrências', 'vem no retorno'),
]

CAMPOS_J52 = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_MOV), F(18, 19, C_COD), F(20, 35, '#4f9a7c'), F(36, 75, C_CONTA),
              F(76, 91, '#d06a72'), F(92, 131, C_NOME), F(132, 187, C_BRANCO), F(188, 240, C_LIVRE)]
ANOT_J52 = [
    (1, 13, 'controle', 'banco 001, lote 2, tipo 3, reg. 2'), (14, 19, 'J … 52', '= J-52'),
    (20, 35, 'pagador', '2 = CNPJ · 012345678000190'), (36, 60, 'nome do pagador →', 'FAZENDA EXEMPLO LTDA'),
    (61, 75, '← nome', ''), (76, 91, 'beneficiário', '2 = CNPJ · 011222333000181'),
    (92, 120, 'nome do beneficiário →', 'FORNECEDOR EXEMPLO LTDA'),
    (121, 131, '← nome', ''), (132, 147, 'sacador avalista', '0 · zeros'), (148, 180, 'nome do sacador avalista →', 'brancos'),
    (181, 187, '←', ''), (188, 240, 'brancos (uso FEBRABAN)', ''),
]

CAMPOS_O = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_MOV), F(18, 61, C_COD), F(62, 91, C_NOME), F(92, 99, '#4a8bd0'),
            F(100, 107, C_DATA), F(108, 122, C_VALOR), F(123, 142, C_SEU), F(143, 162, C_LIVRE), F(163, 230, C_BRANCO),
            F(231, 240, C_OCORR)]
ANOT_O = [
    (1, 13, 'controle', 'banco 001, lote 3, tipo 3'), (14, 14, 'segm.', 'O'), (15, 17, 'mov.', '000'),
    (18, 60, 'código de barras: 44 dígitos, de 18 a 61 →', 'começa com 8: conta de consumo ou tributo (arrecadação)'),
    (61, 61, '', ''), (62, 91, 'concessionária', 'ENERGIA EXEMPLO S.A.'), (92, 99, 'vencimento', '20/12/2026'),
    (100, 107, 'data pgto.', '20/12/2026'), (108, 120, 'valor →', 'R$ 350,00'),
    (121, 122, '←', ''), (123, 142, 'seu número', 'CONTA 11/2026'), (143, 162, 'nosso número', 'brancos'),
    (163, 180, 'brancos (uso FEBRABAN) →', ''),
    (181, 230, '← brancos (uso FEBRABAN)', ''), (231, 240, 'ocorrências', 'vem no retorno'),
]

CAMPOS_N = [F(1, 13, C_CTRL), F(14, 14, C_SEG), F(15, 17, C_MOV), F(18, 37, C_SEU), F(38, 57, C_LIVRE), F(58, 87, C_NOME),
            F(88, 95, C_DATA), F(96, 110, C_VALOR), F(111, 116, C_COD), F(117, 132, '#d06a72'), F(133, 134, C_COD),
            F(135, 140, '#4a8bd0'), F(141, 170, '#8a73c4'), F(171, 185, C_BRANCO), F(186, 230, C_BRANCO), F(231, 240, C_OCORR)]
ANOT_N = [
    (1, 13, 'controle', 'banco 001, lote 4, tipo 3'), (14, 14, 'segm.', 'N'), (15, 17, 'mov.', '000'),
    (18, 37, 'seu número', 'GPS112026'), (38, 57, 'nosso número', 'brancos'), (58, 60, 'nome →', ''),
    (61, 87, '← nome do contribuinte', 'FAZENDA EXEMPLO LTDA'), (88, 95, 'data pgto.', '20/12/2026'),
    (96, 110, 'valor total', 'R$ 1.000,00'), (111, 116, 'receita', '2100'), (117, 120, 'contrib. →', ''),
    (121, 132, '← tipo e nº', 'CNPJ'), (133, 134, 'GPS', '17'), (135, 140, 'compet.', '11/2026'),
    (141, 155, 'valor do INSS', 'R$ 800,00'), (156, 170, 'outras entidades', 'R$ 200,00'), (171, 180, 'atualiz. →', ''),
    (181, 185, '←', 'zeros'), (186, 230, 'brancos (uso FEBRABAN)', ''), (231, 240, 'ocorrências', 'vem no retorno'),
]

CAMPOS_TL = [F(1, 7, C_CTRL), F(8, 8, C_SEG), F(9, 17, C_BRANCO), F(18, 23, C_COD), F(24, 41, C_VALOR), F(42, 59, '#a9c4e2'),
             F(60, 65, C_LIVRE), F(66, 230, C_BRANCO), F(231, 240, C_OCORR)]
ANOT_TL = [
    (1, 3, 'banco', '001'), (4, 7, 'lote', '0001'), (8, 8, 'tipo', '5'), (9, 17, 'brancos', ''),
    (18, 23, 'registros', '4'), (24, 41, 'soma dos valores', 'R$ 1.500,00'), (42, 59, 'qtde. de moedas', 'zeros'),
]
CAMPOS_TA = [F(1, 7, C_CTRL), F(8, 8, C_SEG), F(9, 17, C_BRANCO), F(18, 23, C_COD), F(24, 29, C_SEU), F(30, 35, C_LIVRE),
             F(36, 240, C_BRANCO)]
ANOT_TA = [
    (1, 3, 'banco', '001'), (4, 7, 'lote', '9999'), (8, 8, 'tipo', '9'), (9, 17, 'brancos', ''),
    (18, 23, 'lotes', '4'), (24, 29, 'registros', '16'), (30, 35, 'contas', 'zeros'), (36, 60, 'brancos até o fim →', ''),
]


# ------------------------------------------------------------------ montagem das páginas
X0, CW, CH, GAP = 30, 18.2, 22, 60


def pagina_segmento(linha, campos, anot, destaque, texto_seta, extra=None, titulo_mapa='O ARQUIVO DE EXEMPLO COMPLETO · 4 LOTES'):
    o = []
    mapa, centros, yb = mapa_arquivo([destaque], titulo_mapa)
    o.append(mapa)
    y0 = yb + 66
    o.append(seta_para_grade(centros[destaque], yb, y0 - 22, texto_seta))
    o.append(grade(linha, campos, X0, y0))
    o.append(anotacoes(anot, campos, X0, y0))
    h = y0 + 3 * (CH + GAP) + CH + 44
    if extra:
        o.append(extra(h + 16))
        h += 52
    return o, h


def pagina_a():
    o = []
    barras, yb = barras_arquivo(ex.ARQUIVO, 2, CAMPOS_A, ex.A)
    o.append(barras)
    o.append(f'<text x="0" y="{yb}" font-size="12" font-weight="800" fill="#8f5b00">↓ a linha do segmento A, aberta casa por casa (quebrada em 4 fileiras só para caber na página)</text>')
    y0 = yb + 26
    o.append(grade(ex.A, CAMPOS_A, X0, y0))
    o.append(anotacoes(ANOT_A, CAMPOS_A, X0, y0))
    return o, y0 + 3 * (CH + GAP) + CH + 44


def pagina_trailers():
    o = []
    mapa, centros, yb = mapa_arquivo([4, 15], 'O ARQUIVO DE EXEMPLO COMPLETO · 4 LOTES')
    o.append(mapa)
    y = yb + 44
    FX, FW = 200, 936
    u = FW / 240
    for nome, linha, campos, anot, notas in [
        ('Trailer do lote 1', ex.TL, CAMPOS_TL, ANOT_TL, [(60, 65, '60-65 aviso de débito', 'start'), (66, 230, '66-230 brancos', 'middle'), (231, 240, '231-240 ocorrências', 'end')]),
        ('Trailer do arquivo', ex.TA_COMPLETO, CAMPOS_TA, ANOT_TA, [(36, 240, '36-240 brancos', 'middle')]),
    ]:
        o.append(f'<text x="0" y="{y+5}" font-size="14" font-weight="800" fill="{TINTA}">{nome}</text>')
        o.append(f'<text x="0" y="{y+21}" font-size="11" fill="#7a756a">a linha inteira, 240 casas</text>')
        o.append(fita(linha, campos, FX, y - 6, FW, 12))
        o.append(f'<path d="M{FX+1} {y+10} v5 h{60*u-2:.1f} v-5" fill="none" stroke="#8f5b00" stroke-width="1.6"/>')
        o.append(f'<text x="{FX+30*u:.1f}" y="{y+29}" text-anchor="middle" font-size="11" font-weight="700" fill="#8f5b00">1 a 60, ampliado abaixo ↓</text>')
        for a, b, t, anc in notas:
            xa, xb = FX + (a - 1) * u, FX + b * u
            xt = {'start': xa, 'middle': (xa + xb) / 2, 'end': xb}[anc]
            o.append(f'<path d="M{xa+1:.1f} {y+10} v5 h{xb-xa-2:.1f} v-5" fill="none" stroke="#b0aa9d" stroke-width="1.2"/>')
            o.append(f'<text x="{xt:.1f}" y="{y+29}" text-anchor="{anc}" font-size="11" fill="#7a756a">{t}</text>')
        gy = y + 58
        o.append(grade(linha, campos, X0, gy, linhas=1))
        o.append(anotacoes(anot, campos, X0, gy))
        y = gy + CH + 44 + 40
    return o, y - 34


def svg(o, h, hmax=455):
    s = min(1, hmax / h)
    return (f'<svg viewBox="0 0 1136 {h:.0f}" width="{1136*s:.0f}" height="{h*s:.0f}" style="margin:0 auto">'
            + '\n'.join(x for x in o if x) + '</svg>')


def slide(titulo, sub, corpo, fonte, selos='<span class="selo interno">Interno</span>'):
    return f'''<section class="slide">
  <div class="topo"><span class="parte">2 · O arquivo</span><div class="selos">{selos}</div></div>
  <h1>{titulo}</h1>
  <p class="sub">{sub}</p>
  <div class="corpo" style="margin-top:12px">
    {corpo}
  </div>
  <div class="rodape"><span class="fonte">{fonte}</span><span class="num"></span></div>
</section>'''


FONTE_EX = 'Dados fictícios. Posições do Padrão FEBRABAN 240 v10.11'


def nota(h, texto):
    return f'<text x="0" y="{h+8}" font-size="13" fill="#4a4740">{texto}</text>'


def boleto():
    """Linha digitável (47) → código de barras (44), com as mesmas cores."""
    ld = ('0019000009', '01234567004', '00000123174', '2', '16610000150000')
    bar = ex.BAR_J
    B, Lv, DV, K, FV = '#0b5cad', '#1d6b4f', '#b3202c', '#8f5b00', '#5b3fa0'
    cores_ld = [B] * 4 + [Lv] * 5 + [DV] + [Lv] * 10 + [DV] + [Lv] * 10 + [DV] + [K] + [FV] * 14
    cores_bar = [B] * 4 + [K] + [FV] * 14 + [Lv] * 25
    o = []
    o.append('<rect x="0" y="0" width="1136" height="190" rx="12" fill="#fff" stroke="#c9c4b8"/>')
    o.append('<rect x="18" y="16" width="92" height="34" rx="6" fill="#f3f0e8"/><text x="64" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#4a4740">Banco</text>')
    o.append('<path d="M122 14 V52" stroke="#c9c4b8" stroke-width="2"/><text x="136" y="40" class="mono" font-size="17" font-weight="700" fill="#1b1a17">001-9</text><path d="M200 14 V52" stroke="#c9c4b8" stroke-width="2"/>')
    fs = 19; cw = fs * .6; x = 218
    sep = {5: 4, 10: 14, 15: 4, 21: 14, 26: 4, 32: 14, 33: 14}
    for idx, d in enumerate(''.join(ld)):
        o.append(f'<rect x="{x-1:.1f}" y="18" width="{cw+2:.1f}" height="30" rx="3" fill="{cores_ld[idx]}" fill-opacity=".14"/>')
        o.append(f'<text x="{x+cw/2:.1f}" y="40" text-anchor="middle" class="mono" font-size="{fs}" font-weight="700" fill="{cores_ld[idx]}">{d}</text>')
        if cores_ld[idx] == DV:
            o.append(f'<path d="M{x:.1f} 46 L{x+cw:.1f} 20" stroke="{DV}" stroke-width="1.6"/>')
        x += cw
        if idx + 1 in sep:
            if idx + 1 in (5, 15, 26):
                o.append(f'<text x="{x+1:.1f}" y="40" class="mono" font-size="{fs}" fill="#7a756a">.</text>')
            x += sep[idx + 1]
    o.append('<g font-size="11.5" fill="#7a756a">')
    o.append('<rect x="18" y="66" width="760" height="44" rx="4" fill="none" stroke="#e4e0d6"/><text x="26" y="80">Beneficiário</text><text x="26" y="100" font-size="14" font-weight="700" fill="#1b1a17">Fornecedor Exemplo Ltda</text>')
    o.append('<rect x="786" y="66" width="160" height="44" rx="4" fill="none" stroke="#e4e0d6"/><text x="794" y="80">Vencimento</text><text x="794" y="100" font-size="14" font-weight="700" fill="#5b3fa0">15/12/2026</text>')
    o.append('<rect x="954" y="66" width="164" height="44" rx="4" fill="none" stroke="#e4e0d6"/><text x="962" y="80">Valor do documento</text><text x="962" y="100" font-size="14" font-weight="700" fill="#5b3fa0">1.500,00</text>')
    o.append('</g>')
    bx = 18
    for d in bar * 2:
        w = 1.4 + (int(d) % 3) * 1.1
        o.append(f'<rect x="{bx:.1f}" y="128" width="{w:.1f}" height="46" fill="#1b1a17"/>')
        bx += w + 1.6 + (int(d) % 2) * 1.2
        if bx > 600:
            break
    o.append('<text x="640" y="150" font-size="13" fill="#4a4740">As barras codificam os 44 dígitos do código de barras (desenho ilustrativo).</text>')
    o.append('<text x="640" y="170" font-size="13" fill="#4a4740">O leitor óptico lê as barras; a pessoa digita a linha de cima.</text>')
    o.append('<path d="M568 196 V236" stroke="#1b1a17" stroke-width="2.5" marker-end="url(#seta)"/>')
    o.append('<text x="584" y="222" font-size="13.5" font-weight="700" fill="#1b1a17">no arquivo vai o código de barras, não a linha digitável</text>')
    fs2 = 19; cw2 = fs2 * .6; x0 = 568 - 44 * cw2 / 2
    o.append(f'<rect x="{x0-90}" y="246" width="{44*cw2+180}" height="46" rx="10" fill="#fff" stroke="#1b1a17" stroke-width="1.5"/>')
    o.append(f'<text x="{x0-80}" y="275" class="mono" font-size="13" fill="#7a756a">…J000</text>')
    for i, d in enumerate(bar):
        x = x0 + i * cw2
        o.append(f'<rect x="{x-1:.1f}" y="254" width="{cw2+2:.1f}" height="30" rx="3" fill="{cores_bar[i]}" fill-opacity=".14"/>')
        o.append(f'<text x="{x+cw2/2:.1f}" y="276" text-anchor="middle" class="mono" font-size="{fs2}" font-weight="700" fill="{cores_bar[i]}">{d}</text>')
    o.append(f'<text x="{x0+44*cw2+12}" y="275" class="mono" font-size="13" fill="#7a756a">FORNEC…</text>')
    o.append(f'<text x="{x0}" y="308" class="mono" font-size="11" fill="#7a756a">18</text><text x="{x0+44*cw2}" y="308" text-anchor="end" class="mono" font-size="11" fill="#7a756a">61</text>')
    leg = [(B, 'Banco e moeda: mesmo lugar nos dois'), (Lv, 'Campo livre: vai para o fim'), (K, 'DV geral: sobe para a 5ª posição'),
           (FV, 'Vencimento (fator) e valor: logo depois do DV geral'), (DV, '3 dígitos de conferência: só existem na linha digitável')]
    o.append('<g font-size="13">')
    for i, (c, t) in enumerate(leg):
        x = (i % 3) * 380; y = 336 + (i // 3) * 24
        o.append(f'<rect x="{x}" y="{y-12}" width="16" height="16" rx="3" fill="{c}"/><text x="{x+24}" y="{y+1}" fill="#1b1a17">{t}</text>')
    o.append('</g>')
    return o, 366


def gerar():
    paginas = {}

    o, h = pagina_a()
    paginas['segmento-a'] = slide(
        'Do arquivo para os 240 caracteres',
        'Cada linha do arquivo tem exatamente 240 caracteres. Esta é a do pagamento, casa por casa.',
        svg(o, h, 470),
        f'Exemplo fictício: TED de R$ 1.500,00 pelo Banco do Brasil, num arquivo de 6 linhas. Posições do Padrão FEBRABAN 240 v10.11, segmento A (linhas 1001-1079). Campos em cinza claro vão em branco ou zero na remessa.',
        '<span class="selo cliente">Cliente · resumido</span>')

    o, h = pagina_segmento(ex.HA, CAMPOS_HA, ANOT_HA, 0, 'a primeira linha: header do arquivo')
    paginas['header-arquivo'] = slide(
        'Header do arquivo: quem envia e para qual banco',
        'A primeira linha identifica a empresa, o convênio, a conta e quando o arquivo foi gerado.',
        svg(o, h),
        f'{FONTE_EX}, header de arquivo (linhas 651-722). Convênio do BB: 33-41 número, 42-45 “0126”, 46-50 brancos, 51-52 “TS” só em teste (bancos/001). Cada banco divide 33-52 de um jeito.')

    o, h = pagina_segmento(ex.HL, CAMPOS_HL, ANOT_HL, 1, 'abre o lote 1: header do lote')
    paginas['header-lote'] = slide(
        'Header do lote: o tipo de pagamento do envelope',
        'As posições 10 a 13 dizem o que o lote paga. Tudo o que vem até o trailer segue essa escolha.',
        svg(o, h),
        f'{FONTE_EX}, header de lote (linhas 926-1000). Serviço 20 = pagamento a fornecedor; forma 41 = TED outra titularidade (comum/tabelas-tipos-servico-e-formas.md). “C” em 9 = crédito; 046 em 14-16 = versão do lote.')

    def extra_b(h):
        return nota(h, '<tspan font-weight="700" fill="#1b1a17">No lote PIX, a mesma linha muda de sentido:</tspan> 15-17 forma de iniciação (01 telefone · 02 e-mail · 03 CPF/CNPJ · 04 aleatória · 05 dados bancários), 33-67 TX ID, 128-226 a chave.')
    o, h = pagina_segmento(ex.B, CAMPOS_B, ANOT_B, 3, 'logo depois do A: segmento B', extra_b)
    paginas['segmento-b'] = slide(
        'Segmento B: o complemento do A',
        'Fora do PIX, o B leva o endereço do favorecido e os valores do documento.',
        svg(o, h),
        f'{FONTE_EX}, segmento B (linhas 1080-1124), G100 e G101. A divisão de 128-226 em vencimento e valores segue o layout clássico (Placeholders/REMESSA-BRADESCO.srb). Bradesco usa CEP de 8 posições em 118-125.')

    o, h = boleto()
    paginas['boleto'] = slide(
        'Boletos: linha digitável não é código de barras',
        'O boleto mostra 47 dígitos; o arquivo leva o código de barras, com 44, em outra ordem.',
        svg(o, h, 400) + '\n    <div class="nota-cli" style="margin-top:14px"><b>No AgriManager:</b> o código é informado à mão ou com leitor óptico, na modalidade Código de Barras das Informações de Pagamento.</div>',
        'Manual do ERP v3.0, p. 6. Exemplo fictício, com os dígitos verificadores calculados. Fontes: FEBRABAN v10.11, segmento J (linhas 1295-1352); manual Santander, nota G008 (conversão com exemplo); fator de vencimento na base nova (1000 em 22/02/2025).',
        '<span class="selo cliente">Cliente · resumido</span><span class="selo interno">Detalhe interno</span>')

    o, h = pagina_segmento(ex.J, CAMPOS_J, ANOT_J, 6, 'o boleto: segmento J')
    paginas['segmento-j'] = slide(
        'Segmento J: o boleto casa por casa',
        'O código de barras ocupa 44 casas. Valor do título e valor do pagamento são campos diferentes.',
        svg(o, h),
        f'{FONTE_EX}, segmento J (linhas 1295-1352). Lote 2: serviço 20, forma 30 (títulos do próprio banco, porque o boleto é do BB). Retorno CC costuma ser conversão errada da linha digitável.')

    def extra_j52(h):
        return nota(h, '<tspan font-weight="700" fill="#b3202c">Erro comum:</tspan> repetir o pagador no bloco do sacador avalista. Ele é quem emitiu o título original; sem sacador, vai tipo 0, zeros e brancos.')
    o, h = pagina_segmento(ex.J52, CAMPOS_J52, ANOT_J52, 7, 'logo depois do J: o J-52', extra_j52)
    paginas['segmento-j52'] = slide(
        'J-52: quem é quem no boleto',
        'Também começa com J na posição 14. O que o distingue é o 52 nas posições 18 e 19.',
        svg(o, h),
        f'{FONTE_EX}, segmento J-52 (linhas 1353-1405). Inscrição com 15 posições: o CNPJ entra com um zero à esquerda. O template da Caixa repete o titular no sacador avalista (pendência registrada).')

    o, h = pagina_segmento(ex.O, CAMPOS_O, ANOT_O, 10, 'conta com código de barras: segmento O')
    paginas['segmento-o'] = slide(
        'Segmento O: conta de consumo com código de barras',
        'Mesmo código de barras de 44 casas do J, mas sem valor do título, desconto ou mora.',
        svg(o, h),
        f'{FONTE_EX}, segmento O (linhas 1619-1672). Lote 3: serviço 22, forma 11. Exemplo: conta de energia de R$ 350,00, com o dígito verificador do código de barras calculado.')

    def extra_n(h):
        return nota(h, '<tspan font-weight="700" fill="#1b1a17">111 a 230 é a área do tributo:</tspan> as primeiras 24 casas são iguais em todos; a partir da 135, cada tributo (N1 a N8) tem o seu formato.')
    o, h = pagina_segmento(ex.N, CAMPOS_N, ANOT_N, 13, 'tributo sem código de barras: segmento N', extra_n)
    paginas['segmento-n'] = slide(
        'Segmento N: tributo sem código de barras (GPS)',
        'Tronco fixo até a 110 e uma área de 120 casas que muda conforme o tributo.',
        svg(o, h),
        f'{FONTE_EX}, segmento N e sub-layout N1 GPS (linhas 1673-1757). Código 17 em 133-134 conforme Placeholders/REMESSA-BB.srb. Lote 4: serviço 22, forma 17. No ERP, N só para BB e Itaú.')

    o, h = pagina_trailers()
    paginas['trailers'] = slide(
        'Os trailers: a conferência no fim',
        'Quase tudo é branco. O que importa está nas primeiras casas: quantos registros e quanto dinheiro.',
        svg(o, h),
        f'{FONTE_EX}, trailer de lote (linhas 1184-1210) e de arquivo (723-745). O trailer do lote 1 conta header, A, B e trailer: 4. O do arquivo conta as 16 linhas.')

    caminho = os.path.join(AQUI, 'index.html')
    html = open(caminho, encoding='utf-8').read()
    for nome, conteudo in paginas.items():
        ini, fim = f'<!-- GRADES:{nome} -->', f'<!-- /GRADES:{nome} -->'
        padrao = re.compile(re.escape(ini) + '.*?' + re.escape(fim), re.S)
        assert padrao.search(html), f'marcador ausente em index.html: {ini}'
        html = padrao.sub(lambda m: f'{ini}\n{conteudo}\n{fim}', html)
    open(caminho, 'w', encoding='utf-8').write(html)
    print('páginas geradas:', ', '.join(paginas))


if __name__ == '__main__':
    gerar()
