"""Renderização das folhas de moldes (A4, 100%)."""
import math, textwrap
from reportlab.pdfgen import canvas
from reportlab.pdfgen.canvas import FILL_EVEN_ODD
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from shapely.geometry import MultiPolygon, Polygon, LineString, MultiLineString, GeometryCollection
from shapely import affinity
from shapely.ops import unary_union
import font_fredoka_one
from core import *

pdfmetrics.registerFont(TTFont('Fred', font_fredoka_one.FredokaOne))
pdfmetrics.registerFont(TTFont('Body', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('BodyB', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('BodyI', '/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf'))
SW = pdfmetrics.stringWidth
PW, PH = 210, 297
INK = HexColor('#3B2F3F'); SOFT = HexColor('#8A7F8E'); ACC = HexColor('#E77FA0'); PALE = HexColor('#FFF8F0')

def hexc(h, mix=0.0, dark=0.0):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    r, g, b = r+(1-r)*mix, g+(1-g)*mix, b+(1-b)*mix
    r, g, b = r*(1-dark), g*(1-dark), b*(1-dark)
    return Color(r, g, b)

def polys(g):
    if g is None or g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    if g.geom_type in ('MultiPolygon', 'GeometryCollection'):
        out = []
        for x in g.geoms: out += polys(x)
        return out
    return []

def lines(g):
    if g is None or g.is_empty: return []
    if g.geom_type == 'LineString': return [g]
    if g.geom_type == 'Polygon': return [g.exterior]
    if hasattr(g, 'geoms'):
        out = []
        for x in g.geoms: out += lines(x)
        return out
    return []

def gpath(c, g, ox, oy, s=1.0):
    p = c.beginPath()
    for pg in polys(g):
        pg = pg.simplify(0.04)
        for ring in [pg.exterior]+list(pg.interiors):
            pts = list(ring.coords)
            p.moveTo((ox+pts[0][0]*s)*mm, (oy+pts[0][1]*s)*mm)
            for x, y in pts[1:]: p.lineTo((ox+x*s)*mm, (oy+y*s)*mm)
            p.close()
    return p

def lpath(c, ln, ox, oy, s=1.0):
    p = c.beginPath()
    pts = list(ln.coords)
    p.moveTo((ox+pts[0][0]*s)*mm, (oy+pts[0][1]*s)*mm)
    for x, y in pts[1:]: p.lineTo((ox+x*s)*mm, (oy+y*s)*mm)
    return p

def Y(yt): return PH-yt   # y topo -> y pdf (mm)

def rrect(c, x, yt, w, h, r=3, fill=None, stroke=None, lw=0.6, dash=None):
    if fill is not None: c.setFillColor(fill)
    if stroke is not None: c.setStrokeColor(stroke); c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    c.roundRect(x*mm, Y(yt+h)*mm, w*mm, h*mm, r*mm, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    c.setDash()

def text(c, s, x, yt, font='Body', size=8, color=INK, align='l'):
    c.setFont(font, size); c.setFillColor(color)
    if align == 'l': c.drawString(x*mm, Y(yt)*mm, s)
    elif align == 'c': c.drawCentredString(x*mm, Y(yt)*mm, s)
    else: c.drawRightString(x*mm, Y(yt)*mm, s)

def wrap(s, font, size, wmm):
    words, lines_, cur = s.split(), [], ''
    for w in words:
        t = (cur+' '+w).strip()
        if SW(t, font, size) <= wmm*mm: cur = t
        else: lines_.append(cur); cur = w
    if cur: lines_.append(cur)
    return lines_

# ---------- preparação do motivo ----------
def prepare(m, target=108.0, fixed=False):
    clean(m)
    allg = unary_union([p.geom for p in m.parts])
    x0, y0, x1, y1 = allg.bounds
    cx, cy = (x0+x1)/2, (y0+y1)/2
    mx = max(x1-x0, y1-y0)
    s = 1.0 if fixed else target/mx
    if mx*s > 132: s = 132/mx
    def fn(g): return affinity.scale(affinity.translate(g, -cx, -cy), s, s, origin=(0, 0))
    m.parts = transform_parts(m.parts, fn)
    m.scale = s
    return m

def flatten(m):
    """Parts -> lista de peças planas (geom normalizada, qty)."""
    pieces = []
    for p in m.parts:
        comps = polys(p.geom)
        if not comps: continue
        if len(comps) == 1:
            pieces.append(dict(name=p.name, geom=comps[0], color=p.color, qty=p.qty, marks=p.marks, note=p.note))
        else:
            groups = []
            for g in comps:
                for gr in groups:
                    if abs(gr[0].area-g.area) < 0.02*gr[0].area+0.05: gr.append(g); break
                else: groups.append([g])
            for gr in groups:
                pieces.append(dict(name=p.name, geom=gr[0], color=p.color, qty=p.qty*len(gr), marks=[], note=p.note))
    for pc in pieces:
        x0, y0, x1, y1 = pc['geom'].bounds
        # alinha marcas somente se peça única
        pc['marks'] = [affinity.translate(mk, -x0, -y0) for mk in pc['marks']]
        pc['geom'] = affinity.translate(pc['geom'], -x0, -y0)
        pc['w'], pc['h'] = x1-x0, y1-y0
    return pieces

# ---------- desenho de peças ----------
def draw_piece(c, pc, num, x, yb, label=True):
    """x,yb: canto inferior esquerdo (mm, pdf coords)."""
    g = pc['geom']; col = PALETTE[pc['color']][0]
    c.setFillColor(hexc(col, 0.78)); c.setStrokeColor(INK); c.setLineWidth(0.8)
    c.drawPath(gpath(c, g, x, yb), stroke=1, fill=1, fillMode=FILL_EVEN_ODD)
    # linha de costura
    if min(pc['w'], pc['h']) >= 9:
        ins = g.buffer(-2.3)
        if not ins.is_empty:
            c.setStrokeColor(SOFT); c.setLineWidth(0.5); c.setDash(1.6, 1.3)
            for pg in polys(ins):
                if pg.area > 6: c.drawPath(gpath(c, pg, x, yb), stroke=1, fill=0)
            c.setDash()
    for mk in pc['marks']:
        mk = mk.intersection(g.buffer(0.3))
        c.setStrokeColor(HexColor('#D2457A')); c.setLineWidth(0.9); c.setDash(0.6, 1.4)
        for ln in lines(mk):
            if ln.length > 0: c.drawPath(lpath(c, ln, x, yb), stroke=1, fill=0)
        c.setDash()
    # número
    if min(pc['w'], pc['h']) >= 8.5:
        rp = g.buffer(-2.2).representative_point() if not g.buffer(-2.2).is_empty else g.representative_point()
        bx, by = x+rp.x, yb+rp.y
    else:
        bx, by = None, None
    if bx is not None:
        c.setFillColor(INK); c.circle(bx*mm, by*mm, 2.7*mm, stroke=0, fill=1)
        c.setFillColor(HexColor('#FFFFFF')); c.setFont('BodyB', 7.5 if num < 10 else 6.5)
        c.drawCentredString(bx*mm, (by-0.95)*mm, str(num))

def piece_label(pc, num):
    q = f" ×{pc['qty']}" if pc['qty'] > 1 else ''
    return f"{num}  {pc['name']}{q}"

def _maxrects_place(free, w, h):
    best = None
    for i, (fx, fy, fw, fh) in enumerate(free):
        if w <= fw+1e-6 and h <= fh+1e-6:
            sc = (min(fw-w, fh-h), max(fw-w, fh-h))
            if best is None or sc < best[0]: best = (sc, i, fx, fy)
    if best is None: return None
    _, i, x, y = best
    # divide os retângulos livres que cruzam o item colocado
    new = []
    for (fx, fy, fw, fh) in free:
        if x >= fx+fw or x+w <= fx or y >= fy+fh or y+h <= fy:
            new.append((fx, fy, fw, fh)); continue
        if x > fx: new.append((fx, fy, x-fx, fh))
        if x+w < fx+fw: new.append((x+w, fy, fx+fw-(x+w), fh))
        if y > fy: new.append((fx, fy, fw, y-fy))
        if y+h < fy+fh: new.append((fx, y+h, fw, fy+fh-(y+h)))
    new = [r for r in new if r[2] > 0.5 and r[3] > 0.5]
    pruned = []
    for r in new:
        if not any(o is not r and o[0] <= r[0]+1e-6 and o[1] <= r[1]+1e-6 and o[0]+o[2] >= r[0]+r[2]-1e-6 and o[1]+o[3] >= r[1]+r[3]-1e-6 for o in new): pruned.append(r)
    free[:] = pruned
    return x, y

def shelf_pack(pieces, regions, gap=3.5, lab_h=7.0):
    """MaxRects. regions: (page_idx, x, ytop, w, h) em mm. Retorna slots."""
    order = sorted(range(len(pieces)), key=lambda i: -(pieces[i]['w']*pieces[i]['h']))
    frees = [[(0, 0, r[3], r[4])] for r in regions]
    slots = {}
    for i in order:
        pc = pieces[i]
        lw = SW(piece_label(pc, 0)+'  ', 'Body', 6.8)/mm
        w = max(pc['w'], lw)+gap; h = pc['h']+lab_h+gap
        for ri, (pg, rx, ry, rw, rh) in enumerate(regions):
            pos = _maxrects_place(frees[ri], w, h)
            if pos is None: continue
            x, y = pos
            px = rx+x+(w-gap-pc['w'])/2
            slots[i] = (pg, px, Y(ry+y+pc['h']), rx+x, ry+y+pc['h']+4.2, w-gap, ri)
            break
        else:
            raise RuntimeError('sem espaço: '+pc['name'])
    return slots

STEPS = {
 'geral': ("Posicione as peças sobre a base seguindo a prévia colorida. Prenda com alfinetes ou cola de tecido.",
           "Costure em ponto caseado ao longo da linha tracejada e borde os detalhes (olhos, bocas) com linha."),
 'botoes': ("Posicione as peças na base. Marque o lugar dos botões e faça as casas de botão com tesoura pequena.",
            "Costure as peças em ponto caseado e fixe os botões com linha firme — a criança aprende a abotoar."),
 'ziper': ("Prenda o zíper atrás da abertura da peça. Cole com cola de tecido e deixe secar.",
           "Costure em volta do zíper e do contorno com ponto caseado. Teste abrir e fechar."),
 'velcro': ("Cole as peças na base e marque onde ficarão as tiras de velcro (lado macio e lado áspero).",
            "Costure o velcro (nunca só cole!) e monte as peças soltas. Guarde-as em um bolso."),
 'pressao': ("Marque no feltro onde vão os botões de pressão (macho e fêmea) e fixe com alicate ou costure.",
             "Costure o contorno em ponto caseado. Teste encaixar e desencaixar as peças."),
 'cadarco': ("Faça os furos na linha marcada com furador de papel ou tesoura pequena (diâmetro ~4 mm).",
             "Passe o cadarço/fita pelos furos, deixe as pontas soltas para a criança amarrar."),
 'fivela': ("Costure a fivela em uma ponta da tira e prenda a outra ponta na base com costura firme.",
            "Costure o contorno da peça. Passe a tira pela fivela para testar o ajuste."),
 'contagem': ("Corte todas as peças de contar. Posicione a peça principal na base e costure o contorno.",
              "Costure as peças pequenas soltas com ponto caseado e guarde-as em um bolsinho de feltro."),
 'laco': ("Posicione as peças na base. Costure o contorno da peça principal em ponto caseado, deixando as fitas/tiras soltas.",
          "Fixe as tiras (ou fita) pelo meio com costura firme. A criança treina laçar, cruzar e trançar."),
 'mover': ("Prenda as peças soltas com fita ou velcro costurado e deixe as peças móveis livres.",
           "Costure o contorno em ponto caseado e bordadas os detalhes. Teste o movimento antes de finalizar."),
}

def steps_for(m):
    s3, s4 = STEPS.get(m.steps_kind, STEPS['geral'])
    return ["Imprima este PDF a 100% (sem “ajustar à página”). Confira a régua de 5 cm. Recorte os moldes.",
            "Prenda cada molde no feltro com alfinetes (ou risque com giz) e corte seguindo a linha contínua.",
            s3, s4]

def level_of(m):
    n = len(m.parts)
    if m.steps_kind in ('ziper', 'cadarco', 'fivela') or n >= 11: return 'Médio'
    if n >= 6 or m.steps_kind in ('botoes', 'velcro', 'pressao'): return 'Fácil'
    return 'Iniciante'

def time_of(m):
    n = len(m.parts)+ (1 if m.steps_kind != 'geral' else 0)
    return f"{20+n*5} min"

LEVEL_COL = {'Iniciante': '#DDEFE0', 'Fácil': '#DCE8F7', 'Médio': '#FBE5CC'}
LEVEL_TXT = {'Iniciante': '#2F7D46', 'Fácil': '#2F5F9E', 'Médio': '#B5651D'}

# ---------- prévia montada (estilo feltro real) ----------
from reportlab.lib.utils import ImageReader
_FELT = ImageReader('/home/user/feltprofit/felt_tile.png')
_WOOD = ImageReader('/home/user/feltprofit/wood_tile.png')
DETAIL_WORDS = ('olho', 'nariz', 'boca', 'bochecha', 'brilho', 'pupila', 'íris', 'pinta', 'listra', 'mancha', 'botão', 'dente', 'semente', 'bolha', 'bolinha', 'sorriso', 'orelha (interna)', 'estrela', 'número', 'letra', 'cabinho', 'miolo', 'janela', 'farol', 'furo', 'marca')

def clean(m):
    """une peças da mesma cor que se tocam (silhueta única de feltro, como numa página real)."""
    if getattr(m, 'cleaned', False): return m
    parts = list(m.parts); changed = True
    def is_detail(p): return any(w in p.name.lower() for w in DETAIL_WORDS)
    while changed:
        changed = False
        for i in range(len(parts)):
            for j in range(i+1, len(parts)):
                p, q = parts[i], parts[j]
                if p.color != q.color or is_detail(p) or is_detail(q): continue
                if p.geom.area < 120 or q.geom.area < 120: continue
                if p.geom.buffer(0.2).intersects(q.geom):
                    # só funde se nada de outra cor ficar "entre" (j-1 camadas) -> mantém ordem de z do primeiro
                    p.geom = unary_union([p.geom, q.geom]).buffer(0.01).buffer(-0.01); p.marks = p.marks+q.marks
                    p.qty = max(p.qty, q.qty); parts.pop(j); changed = True; break
            if changed: break
    m.parts = parts; m.cleaned = True
    return m

def felt_fill(c, path, bbox, scale=1.0, alpha=1.0):
    """aplica a textura de fibras de feltro dentro do caminho."""
    x0, y0, x1, y1 = bbox
    c.saveState(); c.clipPath(path, stroke=0, fill=0, fillMode=FILL_EVEN_ODD)
    t = 14.0
    xx = x0
    while xx < x1:
        yy = y0
        while yy < y1:
            c.drawImage(_FELT, xx*mm, yy*mm, t*mm, t*mm, mask='auto'); yy += t
        xx += t
    c.restoreState()

def draw_button(c, cx, cy, r, col):
    c.setFillColor(Color(0, 0, 0, 0.18)); c.circle((cx+0.4)*mm, (cy-0.5)*mm, r*mm, stroke=0, fill=1)
    c.setFillColor(hexc(col)); c.setStrokeColor(hexc(col, 0, 0.22)); c.setLineWidth(0.5); c.circle(cx*mm, cy*mm, r*mm, stroke=1, fill=1)
    c.setStrokeColor(hexc(col, 0.35)); c.setLineWidth(0.4); c.circle(cx*mm, cy*mm, r*0.72*mm, stroke=1, fill=0)
    c.setFillColor(hexc(col, 0, 0.45)); o = r*0.26
    for dx, dy in ((-o, -o), (o, -o), (-o, o), (o, o)): c.circle((cx+dx)*mm, (cy+dy)*mm, r*0.13*mm, stroke=0, fill=1)
    c.setStrokeColor(HexColor('#FFFFFF')); c.setLineWidth(0.5)
    c.line((cx-o)*mm, (cy-o)*mm, (cx+o)*mm, (cy+o)*mm); c.line((cx+o)*mm, (cy-o)*mm, (cx-o)*mm, (cy+o)*mm)

def draw_preview(c, m, ox, oy, size, base=True, rich=True):
    """ox, oy: canto inferior esquerdo (mm pdf). size: lado da caixa."""
    clean(m)
    k = 0.86 if rich else 1.0
    s = size*k/150.0
    cx, cy = ox+size/2+(size*0.015 if rich else 0), oy+size/2
    if rich:   # mesa de madeira
        c.saveState()
        p = c.beginPath(); p.roundRect(ox*mm, oy*mm, size*mm, size*mm, 3*mm); c.clipPath(p, stroke=0, fill=0)
        t = 40.0; xx = ox
        while xx < ox+size:
            yy = oy
            while yy < oy+size: c.drawImage(_WOOD, xx*mm, yy*mm, t*mm, t*mm); yy += t
            xx += t
        c.restoreState()
        c.setStrokeColor(HexColor('#B58B5E')); c.setLineWidth(0.6); c.roundRect(ox*mm, oy*mm, size*mm, size*mm, 3*mm, stroke=1, fill=0)
    if base:
        bs = 150*s; bx, by = cx-bs/2, cy-bs/2
        bc = PALETTE[m.base][0]
        c.setFillColor(Color(0, 0, 0, 0.22)); c.roundRect((bx+0.9)*mm, (by-1.1)*mm, bs*mm, bs*mm, 2.2*mm, stroke=0, fill=1)
        c.setFillColor(hexc(bc)); c.setStrokeColor(hexc(bc, 0, 0.25)); c.setLineWidth(0.5)
        c.roundRect(bx*mm, by*mm, bs*mm, bs*mm, 2.2*mm, stroke=1, fill=1)
        bp = c.beginPath(); bp.roundRect(bx*mm, by*mm, bs*mm, bs*mm, 2.2*mm)
        felt_fill(c, bp, (bx, by, bx+bs, by+bs))
        c.setStrokeColor(HexColor('#FFFBF2')); c.setLineWidth(0.7 if rich else 0.5); c.setDash(1.6, 1.1)
        c.roundRect((bx+2.4)*mm, (by+2.4)*mm, (bs-4.8)*mm, (bs-4.8)*mm, 1.4*mm, stroke=1, fill=0); c.setDash()
        if rich:   # argolas de fita
            for ry in (by+bs*0.22, by+bs*0.78):
                c.setFillColor(hexc('#F2B8C6')); c.setStrokeColor(hexc('#F2B8C6', 0, 0.25)); c.setLineWidth(0.4)
                c.roundRect((bx-3.6)*mm, (ry-2.6)*mm, 6.2*mm, 5.2*mm, 1.2*mm, stroke=1, fill=1)
                c.setStrokeColor(HexColor('#9AA0A6')); c.setLineWidth(0.8); c.circle((bx+0.2)*mm, ry*mm, 2.6*mm, stroke=1, fill=0)
    for p in m.parts:   # sombra
        if 'botão' in p.name.lower(): continue
        c.setFillColor(Color(0, 0, 0, 0.20)); c.drawPath(gpath(c, p.geom, cx+0.45, cy-0.55, s), stroke=0, fill=1, fillMode=FILL_EVEN_ODD)
    for p in m.parts:
        col = PALETTE[p.color][0]
        if 'botão' in p.name.lower():
            for pg in polys(p.geom):
                rc = pg.representative_point(); r_ = max(1.0, math.sqrt(pg.area/math.pi))*s
                draw_button(c, cx+rc.x*s, cy+rc.y*s, r_, col)
            continue
        path = gpath(c, p.geom, cx, cy, s)
        c.setFillColor(hexc(col)); c.setStrokeColor(hexc(col, 0, 0.18)); c.setLineWidth(0.35)
        c.drawPath(path, stroke=1, fill=1, fillMode=FILL_EVEN_ODD)
        gb = p.geom.bounds
        felt_fill(c, path, (cx+gb[0]*s, cy+gb[1]*s, cx+gb[2]*s, cy+gb[3]*s))
        ins = p.geom.buffer(-1.5)
        if not ins.is_empty and p.geom.area > 60 and min(gb[2]-gb[0], gb[3]-gb[1]) > 7:
            c.setStrokeColor(hexc(col, 0.72) if p.color not in ('branco', 'marfim', 'creme') else hexc('#C9BBA6')); c.setLineWidth(0.55 if rich else 0.4); c.setDash(1.15, 0.85)
            for pg in polys(ins):
                if pg.area > 6: c.drawPath(gpath(c, pg, cx, cy, s), stroke=1, fill=0)
            c.setDash()
        for mk in p.marks:
            dark = p.color in ('preto', 'marromesc', 'marinho', 'cinzaesc', 'chocolate', 'grafite')
            c.setStrokeColor(hexc('#FFFFFF') if dark else hexc(col, 0, 0.5)); c.setLineWidth(0.8); c.setLineCap(1)
            for ln in lines(mk):
                if ln.length > 0: c.drawPath(lpath(c, ln, cx, cy, s), stroke=1, fill=0)
            c.setLineCap(0)
        if any(w in p.name.lower() for w in ('olho', 'pupila')) and p.color == 'preto':   # brilho do olho
            for pg in polys(p.geom):
                rc = pg.representative_point(); r_ = math.sqrt(pg.area/math.pi)*s
                if r_ > 0.5:
                    c.setFillColor(HexColor('#FFFFFF')); c.circle((cx+rc.x*s+r_*0.35)*mm, (cy+rc.y*s+r_*0.38)*mm, r_*0.3*mm, stroke=0, fill=1)

# ---------- folha ----------
def draw_sheet(c, m, page_no=None):
    c.bookmarkPage(m.id); c.addOutlineEntry(f"{m.id} · {m.title}", m.id, level=0)
    prep_pieces = flatten(m)
    # fundo
    c.setFillColor(PALE); c.rect(0, 0, PW*mm, PH*mm, stroke=0, fill=1)
    # cabeçalho
    rrect(c, 8, 8, 194, 28, 6, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)
    fs = 26
    while SW(m.title, 'Fred', fs) > 150*mm and fs > 14: fs -= 1
    text(c, m.title, 105, 24, 'Fred', fs, INK, 'c')
    text(c, f"{m.id}  ·  {m.cat.upper()}", 105, 31.5, 'BodyB', 7.5, SOFT, 'c')
    # selo de escala
    rrect(c, 12, 12, 24, 7, 3.5, fill=ACC)
    text(c, 'TAMANHO REAL', 24, 16.6, 'BodyB', 6.3, HexColor('#FFFFFF'), 'c')
    # badges: nível / tempo / habilidade
    lvl = level_of(m)
    rrect(c, 12, 28, 26, 5.5, 2.75, fill=HexColor(LEVEL_COL[lvl]))
    text(c, f"Nível: {lvl}", 25, 31.8, 'BodyB', 6.5, HexColor(LEVEL_TXT[lvl]), 'c')
    rrect(c, 172, 28, 26, 5.5, 2.75, fill=HexColor('#F1E8F7'))
    text(c, f"Tempo: {time_of(m)}", 185, 31.8, 'BodyB', 6.5, HexColor('#6A4C93'), 'c')
    # caixa de materiais
    rrect(c, 8, 40, 98, 78, 5, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)
    text(c, 'Você vai precisar', 13, 49, 'Fred', 12, INK)
    y = 55.5
    cols = []
    for p in m.parts:
        if p.color not in cols: cols.append(p.color)
    lines_ = []
    lines_.append(('Feltro', ', '.join(PALETTE[k][1] for k in cols)))
    lines_.append(('Base', f"feltro {PALETTE[m.base][1]} 15×15 cm"))
    lines_.append(('Costura', 'linha, agulha, alfinetes, tesoura'))
    lines_.append(('Fixação', 'cola de tecido (opcional)'))
    for e in m.extras: lines_.append(('Extra', e))
    lines_.append(('Habilidade', m.skill or 'Coordenação motora fina'))
    for k, v in lines_:
        ls = wrap(v, 'Body', 7.6, 66)
        text(c, k+':', 13, y, 'BodyB', 7.6, ACC)
        for i, l in enumerate(ls):
            text(c, l, 36, y+i*3.7, 'Body', 7.6, INK)
        y += 3.7*len(ls)+1.8
    # prévia
    rrect(c, 112, 40, 90, 78, 5, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)
    text(c, 'Prévia da página pronta', 157, 46.3, 'Fred', 9.5, INK, 'c')
    draw_preview(c, m, 124, Y(114.5), 66)
    # área dos moldes
    steps_top = 264.5
    rrect(c, 8, 122, 194, steps_top-122-2, 5, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)
    text(c, 'MOLDES — imprimir a 100%', 13, 128.4, 'Fred', 9.5, INK)
    text(c, '(sem “ajustar à página”)', 62, 128.4, 'BodyI', 7, SOFT)
    # legenda compacta
    def leg(x, yy, kind, label):
        if kind == 'cut': c.setStrokeColor(INK); c.setLineWidth(0.9); c.line(x*mm, Y(yy)*mm, (x+7)*mm, Y(yy)*mm)
        if kind == 'seam': c.setStrokeColor(SOFT); c.setLineWidth(0.6); c.setDash(1.4, 1.1); c.line(x*mm, Y(yy)*mm, (x+7)*mm, Y(yy)*mm); c.setDash()
        if kind == 'emb': c.setStrokeColor(HexColor('#D2457A')); c.setLineWidth(1.0); c.setDash(0.6, 1.2); c.line(x*mm, Y(yy)*mm, (x+7)*mm, Y(yy)*mm); c.setDash()
        text(c, label, x+8.5, yy+0.9, 'Body', 6.3, INK)
    leg(104, 127.6, 'cut', 'corte'); leg(122, 127.6, 'seam', 'costura'); leg(143, 127.6, 'emb', 'bordado')
    # régua de 5 cm (dentro da caixa de materiais)
    ry = 112.5
    text(c, 'Teste de escala:', 13, ry-1.0, 'BodyB', 6.8, ACC)
    c.setStrokeColor(INK); c.setLineWidth(0.7)
    x0 = 40
    c.line(x0*mm, Y(ry)*mm, (x0+50)*mm, Y(ry)*mm)
    for i in range(0, 51, 5):
        h_ = 2.2 if i % 10 == 0 else 1.2
        c.line((x0+i)*mm, Y(ry)*mm, (x0+i)*mm, Y(ry-h_)*mm)
    text(c, '5 cm', x0+52, ry+0.3, 'BodyB', 6.8, INK)
    regions = [(0, 12, 133, 186, steps_top-133-6)]
    for k in range(1, 6):
        regions.append((k, 12, 24, 186, 250))
    slots = shelf_pack(prep_pieces, regions)
    maxpage = max(s[0] for s in slots.values())
    pagepieces = {}
    for i, pc in enumerate(prep_pieces):
        pg, px, ybot, lx, lyt, w, ri = slots[i]
        pagepieces.setdefault(pg, []).append((i, pc, px, ybot, lx, lyt, w))
    num = {i: i+1 for i in range(len(prep_pieces))}
    def draw_batch(pg):
        for i, pc, px, ybot, lx, lyt, w in pagepieces.get(pg, []):
            draw_piece(c, pc, num[i], px, ybot)
            text(c, piece_label(pc, num[i]), lx+w/2, lyt+0.8, 'Body', 6.8, INK, 'c')
            # chip de cor
    draw_batch(0)
    # passos
    st = steps_for(m)
    text(c, 'Passo a passo', 10, steps_top+4.6, 'Fred', 9.5, INK)
    bw = 46.0
    for i, s in enumerate(st):
        x = 8+i*(bw+3.3)
        rrect(c, x, steps_top+6.5, bw, 18.5, 3.5, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.7)
        c.setFillColor(ACC); c.circle((x+4.3)*mm, Y(steps_top+11.3)*mm, 2.6*mm, stroke=0, fill=1)
        text(c, str(i+1), x+4.3, steps_top+12.3, 'BodyB', 8, HexColor('#FFFFFF'), 'c')
        for j, l in enumerate(wrap(s, 'Body', 6.2, bw-9.5)[:5]):
            text(c, l, x+8.5, steps_top+10.4+j*2.95, 'Body', 6.2, INK)
    footer(c, m)
    c.showPage()
    for pg in range(1, maxpage+1):
        c.setFillColor(PALE); c.rect(0, 0, PW*mm, PH*mm, stroke=0, fill=1)
        rrect(c, 8, 8, 194, 12, 5, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)
        text(c, f"{m.title} — moldes (continuação {pg})", 14, 15.8, 'Fred', 11, INK)
        text(c, 'imprimir a 100%', 196, 15.8, 'BodyI', 7.5, SOFT, 'r')
        rrect(c, 8, 22, 194, 262, 5, fill=HexColor('#FFFFFF'), stroke=HexColor('#EADFD3'), lw=0.8)
        draw_batch(pg)
        footer(c, m)
        c.showPage()

def footer(c, m):
    text(c, f"AnimaFelt  ·  {m.id}  ·  {m.title}", 8, 292.5, 'Body', 6.3, SOFT)
    text(c, 'Imprima em tamanho real (100%)', 202, 292.5, 'Body', 6.3, SOFT, 'r')
