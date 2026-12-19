import sys, os, csv, collections
sys.path.insert(0, '/home/user/feltprofit/src')
from render import *
import m_basic, m_animals, m_nature_food, m_things, m_act

OUT = '/home/user/AnimaFelt'
BASES = ['menta', 'azulc', 'amarelo', 'rosa', 'lilas', 'pessego']

def collect():
    cats = collections.OrderedDict()
    # 01 Alfabeto
    L = []
    for i, ch in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
        parts, _ = m_basic.letter_sheet(ch, None)
        m = Motif(f'Letra {ch}', 'Alfabeto', parts, BASES[i % 6], 'Reconhecimento de letras', [f'Sugestão: {ch} de {m_basic.WORDS[ch].capitalize()} (peça extra à escolha)'], 'velcro')
        prepare(m, fixed=True); L.append(m)
    cats['01_Alfabeto'] = ('Alfabeto', L)
    # 02 Números
    N = []
    for n in range(10):
        parts, ex = m_basic.number_sheet(n)
        m = Motif(f'Número {n}', 'Números', parts, BASES[(n+2) % 6], 'Contagem e numerais', ex, 'contagem')
        prepare(m, fixed=True); N.append(m)
    cats['02_Numeros'] = ('Números', N)
    # 03 Formas
    S = []
    c2 = ['amarelo', 'rosa', 'menta', 'azulc', 'lilas', 'laranja']
    for i, (nm, fn, col) in enumerate(m_basic.shape_sets()):
        sizes = [(86, 'grande', col), (56, 'médio', c2[i % 6]), (32, 'pequeno', 'branco')]
        parts = [Part(f'{nm.lower()} {t}', fn(s), c) for s, t, c in sizes]
        m = Motif(f'{nm} (3 tamanhos)', 'Formas', parts, BASES[i % 6], 'Formas e tamanhos', ['empilhe do maior ao menor'], 'velcro')
        prepare(m, fixed=True); S.append(m)
    cats['03_Formas'] = ('Formas', S)
    def run(lst, catname, target=108):
        out = []
        for f in lst:
            m = f()
            if isinstance(m, list): out += m
            else: out.append(m)
        res = []
        for m in out:
            prepare(m, target); res.append(m)
        return res
    cats['04_Animais'] = ('Animais', run(m_animals.all_animals() and [lambda m=m: m for m in m_animals.all_animals()], 'Animais'))
    cats['05_Natureza'] = ('Natureza', run(m_nature_food.NATURE, 'Natureza'))
    cats['06_Alimentos'] = ('Alimentos', run(m_nature_food.FOOD, 'Alimentos'))
    cats['07_Veiculos'] = ('Veículos', run(m_things.VEH, 'Veículos'))
    cats['08_Casa_e_Objetos'] = ('Casa e Objetos', run(m_things.OBJ, 'Casa e Objetos'))
    act = run(m_act.ACT + [m_act.emocoes], 'Atividades')
    cats['09_Atividades_QuietBook'] = ('Atividades de Quiet Book', act)
    cats['10_Fantasia_e_Datas'] = ('Fantasia e Datas Festivas', run(m_act.FANT, 'Fantasia'))
    n = 0
    for key, (name, ms) in cats.items():
        for m in ms:
            n += 1; m.id = f'FM-{n:03d}'; m.cat = name
    return cats

# -------------------- páginas extras --------------------
def page_bg(c):
    c.setFillColor(PALE); c.rect(0, 0, PW*mm, PH*mm, stroke=0, fill=1)

def card(c, x, yt, w, h, r=5): rrect(c, x, yt, w, h, r, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)

def cover(c, total, ncats, sample):
    page_bg(c)
    c.setFillColor(hexc('#F4B6C8', 0.55)); c.circle(190*mm, Y(30)*mm, 62*mm, stroke=0, fill=1)
    c.setFillColor(hexc('#C3A6E0', 0.55)); c.circle(10*mm, Y(250)*mm, 70*mm, stroke=0, fill=1)
    c.setFillColor(hexc('#A8DBC0', 0.6)); c.circle(205*mm, Y(270)*mm, 40*mm, stroke=0, fill=1)
    rrect(c, 22, 30, 166, 100, 12, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=1)
    text(c, 'Anima', 105, 66, 'Fred', 52, ACC, 'c')
    text(c, 'Felt', 105, 90, 'Fred', 52, INK, 'c')
    text(c, f'{total} moldes de feltro imprimíveis', 105, 106, 'BodyB', 15, INK, 'c')
    text(c, 'em tamanho real · A4 · PDF vetorial', 105, 114, 'Body', 11, SOFT, 'c')
    rrect(c, 62, 119, 86, 7, 3.5, fill=ACC)
    text(c, 'IMPRIMA A 100% — SEM AJUSTAR À PÁGINA', 105, 123.8, 'BodyB', 7, HexColor('#FFFFFF'), 'c')
    # grade de amostras
    cols, rows = 5, 3
    size = 32; gap = 4.6
    x0 = (PW-(cols*size+(cols-1)*gap))/2
    for k, m in enumerate(sample[:cols*rows]):
        r, cc = divmod(k, cols)
        x = x0+cc*(size+gap); yt = 148+r*(size+gap)
        draw_preview(c, m, x, Y(yt+size), size)
    text(c, f'{total} folhas · {ncats} categorias · nível iniciante a médio', 105, 270, 'BodyB', 10, INK, 'c')
    text(c, 'Alfabeto · Números · Formas · Animais · Natureza · Alimentos · Veículos · Casa · Quiet Book · Fantasia', 105, 277, 'Body', 8, SOFT, 'c')
    c.showPage()

def guide_use(c):
    page_bg(c); c.bookmarkPage('guia1'); c.addOutlineEntry('Como usar o kit', 'guia1', level=0)
    card(c, 8, 8, 194, 22); text(c, 'Como usar o AnimaFelt', 105, 24, 'Fred', 26, INK, 'c')
    steps = [('1', 'Escolha o molde', 'Use o catálogo (clique no cartão para ir até a folha) ou o marcador lateral do PDF. Cada folha traz a prévia colorida, os materiais, o nível e o tempo.'),
             ('2', 'Imprima a 100%', 'Em A4, escolha “Tamanho real”, “Escala 100%” ou “Tamanho real (sem ajuste)”. Nunca use “Ajustar à página”. Confira a régua de 5 cm (e a de 10 cm logo abaixo).'),
             ('3', 'Recorte e transfira', 'Recorte os moldes pela linha contínua. Prenda no feltro com alfinetes ou risque com giz/caneta de tecido e corte com tesoura afiada.'),
             ('4', 'Monte na base', 'Siga a “Prévia da página pronta”: ela mostra a posição de cada peça sobre a base de 15 × 15 cm. Fixe com alfinetes ou cola para tecido.'),
             ('5', 'Costure e borde', 'Costure ao longo da linha tracejada (cerca de 2 mm da borda) com ponto caseado. A linha pontilhada rosa indica detalhes a bordar.')]
    y = 38
    for n, t, d in steps:
        card(c, 8, y, 194, 24)
        c.setFillColor(ACC); c.circle(20*mm, Y(y+12)*mm, 6*mm, stroke=0, fill=1)
        text(c, n, 20, y+14.6, 'Fred', 15, HexColor('#FFFFFF'), 'c')
        text(c, t, 32, y+9, 'Fred', 12, INK)
        for i, l in enumerate(wrap(d, 'Body', 8.6, 160)): text(c, l, 32, y+15+i*4, 'Body', 8.6, INK)
        y += 27
    # régua de teste
    card(c, 8, y+2, 194, 40)
    text(c, 'Teste de escala (imprima esta página para conferir)', 14, y+11, 'Fred', 11, INK)
    ry = y+27
    c.setStrokeColor(INK); c.setLineWidth(0.8); x0 = 18
    c.line(x0*mm, Y(ry)*mm, (x0+100)*mm, Y(ry)*mm)
    for i in range(0, 101, 5):
        h = 5 if i % 10 == 0 else 2.6
        c.line((x0+i)*mm, Y(ry)*mm, (x0+i)*mm, Y(ry-h)*mm)
        if i % 10 == 0: text(c, str(i//10), x0+i, ry+4.5, 'BodyB', 7, INK, 'c')
    text(c, 'cm', x0+106, ry+4.5, 'BodyB', 7, INK)
    c.setStrokeColor(ACC); c.setLineWidth(1)
    c.rect(150*mm, Y(ry+4)*mm, 50*mm, 20*mm, stroke=1, fill=0)
    text(c, 'Este retângulo deve medir 5 × 2 cm', 175, ry+9.5, 'Body', 7, ACC, 'c')
    y += 46
    # legenda
    card(c, 8, y, 194, 34); text(c, 'Legenda das linhas', 14, y+9, 'Fred', 11, INK)
    def leg(x, yy, kind, label):
        if kind == 'cut': c.setStrokeColor(INK); c.setLineWidth(1); c.line(x*mm, Y(yy)*mm, (x+16)*mm, Y(yy)*mm)
        if kind == 'seam': c.setStrokeColor(SOFT); c.setLineWidth(0.7); c.setDash(1.8, 1.4); c.line(x*mm, Y(yy)*mm, (x+16)*mm, Y(yy)*mm); c.setDash()
        if kind == 'emb': c.setStrokeColor(HexColor('#D2457A')); c.setLineWidth(1.2); c.setDash(0.6, 1.5); c.line(x*mm, Y(yy)*mm, (x+16)*mm, Y(yy)*mm); c.setDash()
        text(c, label, x+19, yy+1, 'Body', 8.2, INK)
    leg(14, y+17, 'cut', 'Linha contínua: corte'); leg(14, y+24, 'seam', 'Linha tracejada: costura')
    leg(104, y+17, 'emb', 'Pontilhada rosa: bordado')
    c.setFillColor(INK); c.circle(108*mm, Y(y+24)*mm, 2.4*mm, stroke=0, fill=1); text(c, '1', 108, y+25, 'BodyB', 7, HexColor('#FFFFFF'), 'c'); text(c, 'Número da peça (igual ao da lista)', 114, y+25, 'Body', 8.2, INK)
    y += 38
    card(c, 8, y, 194, 40); text(c, 'Níveis e segurança', 14, y+9, 'Fred', 11, INK)
    lv = [('Iniciante', 'poucas peças, só ponto caseado'), ('Fácil', 'mais peças ou botão/velcro'), ('Médio', 'zíper, cadarço, fivela ou muitas peças')]
    for i, (n, d) in enumerate(lv):
        xx = 14+i*62
        rrect(c, xx, y+13, 22, 5.5, 2.75, fill=HexColor(LEVEL_COL[n])); text(c, n, xx+11, y+16.9, 'BodyB', 7, HexColor(LEVEL_TXT[n]), 'c')
        for j, l in enumerate(wrap(d, 'Body', 7.4, 38)): text(c, l, xx+24, y+16.5+j*3.6, 'Body', 7.4, INK)
    for j, l in enumerate(wrap('Atenção: peças pequenas (botões, contas, olhos) são risco de engasgo. Costure tudo com firmeza e use sob supervisão de um adulto. Para menores de 3 anos, prefira bordar os olhos e evitar botões soltos.', 'Body', 7.8, 176)):
        text(c, l, 14, y+27+j*3.8, 'Body', 7.8, INK)
    text(c, 'AnimaFelt', 105, 292.5, 'Body', 6.5, SOFT, 'c')
    c.showPage()

def stitch_diagram(c, kind, x, yt, w, h):
    # tira de feltro
    c.setFillColor(hexc('#C3A6E0', 0.45)); c.setStrokeColor(hexc('#C3A6E0', 0, 0.2)); c.setLineWidth(0.6)
    c.roundRect(x*mm, Y(yt+h)*mm, w*mm, h*mm, 2*mm, stroke=1, fill=1)
    th = HexColor('#D2457A'); c.setStrokeColor(th); c.setFillColor(th); c.setLineWidth(1.2); c.setLineCap(1)
    m = 5
    if kind == 'caseado':
        edge = yt+h-6
        c.setStrokeColor(hexc('#C3A6E0', 0, 0.35)); c.setLineWidth(0.8); c.line(x*mm, Y(edge+3)*mm, (x+w)*mm, Y(edge+3)*mm)
        c.setStrokeColor(th); c.setLineWidth(1.2)
        xx = x+m
        while xx < x+w-m:
            c.line(xx*mm, Y(edge-7)*mm, xx*mm, Y(edge+3)*mm)
            c.line(xx*mm, Y(edge-7)*mm, (xx+5)*mm, Y(edge-7)*mm)
            xx += 5
        c.line((x+m)*mm, Y(edge+3)*mm, (x+w-m)*mm, Y(edge+3)*mm) if False else None
    elif kind == 'reto':
        yy = yt+h/2; xx = x+m
        while xx+4 < x+w-m:
            c.line(xx*mm, Y(yy)*mm, (xx+4)*mm, Y(yy)*mm); xx += 7
    elif kind == 'atras':
        yy = yt+h/2; xx = x+m
        while xx+4.5 < x+w-m:
            c.line(xx*mm, Y(yy)*mm, (xx+4.5)*mm, Y(yy)*mm); xx += 4.5
        c.setFillColor(HexColor('#FFFFFF')); xx = x+m
        while xx < x+w-m: c.circle(xx*mm, Y(yy)*mm, 0.55*mm, stroke=0, fill=1); xx += 4.5
    elif kind == 'no':
        yy = yt+h/2
        for i in range(5):
            xx = x+m+3+i*((w-2*m-6)/4)
            c.setLineWidth(0.8); c.line(xx*mm, Y(yy+5)*mm, xx*mm, Y(yy)*mm)
            c.setFillColor(th); c.circle(xx*mm, Y(yy)*mm, 1.7*mm, stroke=0, fill=1)
    elif kind == 'cheio':
        cx = x+w/2
        c.setFillColor(hexc('#F7DC6F', 0, 0.0)); 
        c.setStrokeColor(HexColor('#E3B23C')); c.setLineWidth(0.9)
        for i in range(-8, 9):
            c.line((cx+i*1.9)*mm, Y(yt+h/2-6+abs(i)*0.35)*mm, (cx+i*1.9)*mm, Y(yt+h/2+6-abs(i)*0.35)*mm)
    elif kind == 'caseado2':
        pass
    c.setLineCap(0)

def guide_stitch(c):
    page_bg(c); c.bookmarkPage('guia2'); c.addOutlineEntry('Pontos de costura e bordado', 'guia2', level=0)
    card(c, 8, 8, 194, 22); text(c, 'Pontos de costura e bordado', 105, 24, 'Fred', 24, INK, 'c')
    items = [('caseado', 'Ponto caseado (festonê)', 'O ponto principal do kit. Costure na borda das peças para fixar e dar acabamento. Use 2 fios de linha de bordar.', 'Faça o ponto bem rente à borda, com cerca de 3 mm entre um e outro. A linha tracejada de cada molde mostra onde costurar.'),
             ('reto', 'Ponto reto (alinhavo)', 'Pontos curtos e alternados com espaços iguais. Ótimo para detalhes e para unir camadas.', 'Mantenha o comprimento do ponto e do espaço igual (≈ 4 mm) para um visual uniforme.'),
             ('atras', 'Ponto atrás (pesponto)', 'Contorno firme e contínuo. Use para bocas, sobrancelhas, bigodes e linhas pontilhadas rosa.', 'Volte sempre ao final do ponto anterior para não deixar falhas.'),
             ('no', 'Nó francês', 'Pequenos nós para olhos, narizes e miolos de flor. Alternativa segura aos olhos de botão para bebês.', 'Enrole a linha 2 vezes na agulha e volte quase no mesmo furo.'),
             ('cheio', 'Ponto cheio (cetim)', 'Preenche áreas pequenas, como bochechas, focinhos e miolos, com linhas paralelas e coladas.', 'Siga a direção do formato e mantenha a linha sem torcer.')]
    y = 38
    for k, t, d, tip in items:
        card(c, 8, y, 194, 40)
        stitch_diagram(c, k, 14, y+6, 62, 28)
        text(c, t, 84, y+12, 'Fred', 12.5, INK)
        for i, l in enumerate(wrap(d, 'Body', 8.6, 112)): text(c, l, 84, y+18.5+i*4, 'Body', 8.6, INK)
        for i, l in enumerate(wrap('Dica: '+tip, 'BodyI', 8, 112)): text(c, l, 84, y+30.5+i*3.7, 'BodyI', 8, ACC)
        y += 43
    text(c, 'AnimaFelt', 105, 292.5, 'Body', 6.5, SOFT, 'c')
    c.showPage()

def guide_felt(c):
    page_bg(c); c.bookmarkPage('guia3'); c.addOutlineEntry('Guia de feltro e materiais', 'guia3', level=0)
    card(c, 8, 8, 194, 22); text(c, 'Guia de feltro e materiais', 105, 24, 'Fred', 24, INK, 'c')
    card(c, 8, 36, 194, 62); text(c, 'Qual feltro usar?', 14, 46, 'Fred', 12, INK)
    tips = [('Feltro de lã/mistura (1–2 mm)', 'Melhor acabamento e durabilidade; não desfia e é macio para bebês. Ideal para as peças principais.'),
            ('Feltro acrílico (1–1,5 mm)', 'Mais barato e com muitas cores; ótimo para peças pequenas e treino de corte.'),
            ('Feltro rígido (3 mm)', 'Use somente nas bases de 15 × 15 cm para dar estrutura às páginas.'),
            ('Linha', 'Linha de bordar (mouliné) com 2 fios para o caseado; linha de costura comum para fixar velcro, zíper e botões.'),
            ('Ferramentas', 'Tesoura pequena e afiada, alfinetes, agulha de bordar, giz de alfaiate, cola para tecido e furador.')]
    y = 52
    for t, d in tips:
        text(c, '•  '+t+':', 14, y, 'BodyB', 8.4, ACC)
        for i, l in enumerate(wrap(d, 'Body', 8.4, 118)): text(c, l, 74, y+i*3.9, 'Body', 8.4, INK)
        y += 8.6 if len(wrap(d, 'Body', 8.4, 118)) == 1 else 12
    card(c, 8, 104, 194, 130); text(c, 'Paleta de cores usada nos moldes', 14, 114, 'Fred', 12, INK)
    text(c, 'As prévias usam estas cores. Você pode trocar à vontade!', 14, 120, 'Body', 8.2, SOFT)
    keys = list(PALETTE.keys())
    cols = 5; cw = 36; ch = 20.6
    for i, k in enumerate(keys):
        r, cc = divmod(i, cols)
        x = 14+cc*(cw+1.5); yy = 124+r*(ch+2)
        c.setFillColor(hexc(PALETTE[k][0])); c.setStrokeColor(hexc(PALETTE[k][0], 0, 0.3)); c.setLineWidth(0.6)
        c.roundRect(x*mm, Y(yy+13)*mm, cw*mm, 13*mm, 3*mm, stroke=1, fill=1)
        c.setStrokeColor(hexc('#FFFFFF', 0, 0)); c.setLineWidth(0.5); c.setDash(1.1, 1); c.roundRect((x+1.5)*mm, Y(yy+11.5)*mm, (cw-3)*mm, 10*mm, 2*mm, stroke=1, fill=0); c.setDash()
        text(c, PALETTE[k][1], x+cw/2, yy+17.3, 'Body', 7.4, INK, 'c')
    card(c, 8, 238, 194, 50); text(c, 'Como montar o Quiet Book (livro de atividades)', 14, 246, 'Fred', 11, INK)
    st = ['Corte 2 quadrados de 15 × 15 cm por página (frente e verso) em feltro rígido ou 2 camadas de feltro comum.',
          'Costure as atividades na frente de cada base, conforme a prévia. Deixe peças soltas em bolsinhos com velcro.',
          'Una frente e verso com ponto caseado em volta de toda a página (ou cole e costure).',
          'Faça 2 ou 3 furos de 5 mm a 1,5 cm da lateral esquerda; reforce com ilhós ou ponto cheio.',
          'Junte as páginas com argolas, fitas ou ziper de livro. Faça uma capa com título e iniciais da criança.']
    y = 252
    for i, s in enumerate(st):
        c.setFillColor(ACC); c.circle(18*mm, Y(y+1.2)*mm, 2.6*mm, stroke=0, fill=1); text(c, str(i+1), 18, y+2.4, 'BodyB', 7.8, HexColor('#FFFFFF'), 'c')
        for j, l in enumerate(wrap(s, 'Body', 8.4, 172)): text(c, l, 24, y+2+j*3.9, 'Body', 8.4, INK)
        y += 7.2
    text(c, 'AnimaFelt', 105, 292.5, 'Body', 6.5, SOFT, 'c')
    c.showPage()

def catalog(c, motifs, title):
    per, cols = 15, 3
    cw, chh = 62, 48.5
    for pi in range(0, len(motifs), per):
        page_bg(c)
        card(c, 8, 8, 194, 20); text(c, title, 105, 22, 'Fred', 18, INK, 'c')
        for k, m in enumerate(motifs[pi:pi+per]):
            r, cc = divmod(k, cols)
            x = 8+cc*(cw+4); yt = 32+r*(chh+2.2)
            card(c, x, yt, cw, chh, 4)
            draw_preview(c, m, x+3, Y(yt+3+36), 36)
            text(c, m.id, x+42, yt+9, 'BodyB', 7, SOFT)
            lvl = level_of(m)
            rrect(c, x+42, yt+12, 17, 5, 2.5, fill=HexColor(LEVEL_COL[lvl])); text(c, lvl, x+50.5, yt+15.5, 'BodyB', 6, HexColor(LEVEL_TXT[lvl]), 'c')
            text(c, f'{len(m.parts)} peças', x+42, yt+23, 'Body', 6.8, INK)
            text(c, time_of(m), x+42, yt+28, 'Body', 6.8, INK)
            fs = 8.6
            ls = wrap(m.title, 'Fred', fs, cw-6)
            while len(ls) > 2 and fs > 6: fs -= 0.5; ls = wrap(m.title, 'Fred', fs, cw-6)
            for j, l in enumerate(ls[:2]): text(c, l, x+3, yt+44+j*0 - (4 if len(ls) > 1 else 0) + j*4, 'Fred', fs, INK)
            c.linkRect('', m.id, (x*mm, Y(yt+chh)*mm, (x+cw)*mm, Y(yt)*mm), relative=0, thickness=0)
        text(c, 'Clique em um cartão para ir à folha de moldes', 105, 292.5, 'BodyI', 6.8, SOFT, 'c')
        c.showPage()

def category_cover(c, name, n, motifs):
    page_bg(c)
    c.setFillColor(hexc('#F4B6C8', 0.55)); c.circle(190*mm, Y(40)*mm, 70*mm, stroke=0, fill=1)
    c.setFillColor(hexc('#A8DBC0', 0.6)); c.circle(15*mm, Y(270)*mm, 70*mm, stroke=0, fill=1)
    rrect(c, 24, 70, 162, 96, 12, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=1)
    text(c, 'AnimaFelt', 105, 92, 'Fred', 16, ACC, 'c')
    fs = 40
    while SW(name, 'Fred', fs) > 150*mm: fs -= 2
    text(c, name, 105, 122, 'Fred', fs, INK, 'c')
    text(c, f'{n} moldes em tamanho real', 105, 138, 'BodyB', 13, INK, 'c')
    text(c, 'Imprima a 100% (sem ajustar à página)', 105, 147, 'Body', 9.5, SOFT, 'c')
    size = 30; gap = 4
    sample = motifs[:5]
    x0 = (PW-(len(sample)*size+(len(sample)-1)*gap))/2
    for k, m in enumerate(sample): draw_preview(c, m, x0+k*(size+gap), Y(205+size), size)
    c.showPage()

def build_all():
    os.makedirs(OUT, exist_ok=True)
    cats = collect()
    allm = [m for _, (n, ms) in cats.items() for m in ms]
    total = len(allm)
    print('TOTAL folhas:', total)
    for k, (n, ms) in cats.items(): print(k, len(ms))
    # amostra para capa
    import random
    random.Random(7).shuffle(sample := [m for m in allm if m.cat in ('Animais', 'Alimentos', 'Atividades de Quiet Book', 'Natureza', 'Fantasia e Datas Festivas')])
    # catálogo CSV
    with open(f'{OUT}/catalogo_moldes.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(['ID', 'Título', 'Categoria', 'Nível', 'Tempo', 'Peças', 'Arquivo'])
        for k, (n, ms) in cats.items():
            for m in ms: w.writerow([m.id, m.title, n, level_of(m), time_of(m), len(m.parts), f'{k}.pdf'])
    # PDF por categoria
    for k, (n, ms) in cats.items():
        c = canvas.Canvas(f'{OUT}/{k}.pdf', pagesize=(PW*mm, PH*mm)); c.setTitle(f'AnimaFelt — {n}'); c.setAuthor('AnimaFelt')
        category_cover(c, n, len(ms), ms)
        catalog(c, ms, f'{n} — índice')
        for m in ms: draw_sheet(c, m)
        c.save(); print('ok', k)
    # Guia
    c = canvas.Canvas(f'{OUT}/00_Capa_e_Guia_de_Uso.pdf', pagesize=(PW*mm, PH*mm)); c.setTitle('AnimaFelt — Guia de Uso')
    cover(c, total, len(cats), sample); guide_use(c); guide_stitch(c); guide_felt(c); c.save()
    # Completo
    c = canvas.Canvas(f'{OUT}/AnimaFelt_COMPLETO.pdf', pagesize=(PW*mm, PH*mm)); c.setTitle('AnimaFelt — Coleção Completa'); c.setAuthor('AnimaFelt')
    cover(c, total, len(cats), sample); guide_use(c); guide_stitch(c); guide_felt(c)
    catalog(c, allm, 'Catálogo completo')
    for k, (n, ms) in cats.items():
        for m in ms: draw_sheet(c, m)
    c.save()
    return cats

if __name__ == '__main__':
    build_all()
