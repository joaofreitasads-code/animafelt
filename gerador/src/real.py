"""Toolkit de realismo: silhuetas por splines, membros afilados, olhos realistas, pelagem, sombras automáticas."""
import math, random
from core import *
from core import PALETTE
from shapely.geometry import Polygon, LineString, MultiPolygon

# ---- paleta natural extra ----
PALETTE.update({
 'caramelo': ('#C98B4E', 'caramelo'), 'dourado': ('#D9A441', 'dourado'), 'creme': ('#F1E3C6', 'creme'), 'marfim': ('#FBF3E2', 'marfim'),
 'areia': ('#D8BE94', 'areia'), 'ferrugem': ('#B5532B', 'ferrugem'), 'chocolate': ('#4B2E1E', 'chocolate'), 'oliva': ('#7A8B4A', 'verde oliva'),
 'floresta': ('#2F5D3A', 'verde floresta'), 'petroleo': ('#2E6F8E', 'azul petróleo'), 'rosaantigo': ('#D99A9A', 'rosa antigo'), 'grafite': ('#4A4F57', 'grafite'),
 'cinzaclaro': ('#D5D8DC', 'cinza claro'), 'noite': ('#1F2A44', 'azul noite'), 'pele': ('#E8B796', 'pele'), 'tijolo': ('#9C3D2E', 'tijolo'),
})
# paleta principal mais natural (menos pastel)
PALETTE.update({
 'rosa': ('#EFA9BD', 'rosa'), 'rosaesc': ('#D9688E', 'rosa pink'), 'lilas': ('#B79AD6', 'lilás'), 'roxo': ('#7C5AA8', 'roxo'),
 'menta': ('#9ED3B5', 'verde menta'), 'verde': ('#5FA85A', 'verde'), 'verdees': ('#2F7A3F', 'verde escuro'), 'lima': ('#B7D35A', 'verde limão'),
 'amarelo': ('#F2CF4F', 'amarelo'), 'mostarda': ('#D9A52E', 'mostarda'), 'laranja': ('#EE8F3E', 'laranja'), 'pessego': ('#F3C3A0', 'pêssego'),
 'vermelho': ('#D63A2C', 'vermelho'), 'azulc': ('#8EC3E6', 'azul céu'), 'azul': ('#3F7FC4', 'azul'), 'marinho': ('#243E6B', 'azul marinho'),
 'marrom': ('#9A6840', 'marrom'), 'marromesc': ('#5E3C25', 'marrom escuro'), 'bege': ('#E3CFA8', 'bege'), 'cinza': ('#A9AFB6', 'cinza'),
 'cinzaesc': ('#5E656D', 'cinza escuro'), 'turquesa': ('#4DB5AE', 'turquesa'), 'goiaba': ('#EA7C7C', 'coral'),
})

def shade_key(key, amt=0.22):
    k = key+'_d'
    if k not in PALETTE:
        h = PALETTE[key][0].lstrip('#'); r, g, b = [int(h[i:i+2], 16) for i in (0, 2, 4)]
        f = 1-amt
        PALETTE[k] = ('#%02X%02X%02X' % (int(r*f), int(g*f*0.98), int(b*f*0.96)), PALETTE[key][1]+' (tom escuro)')
    return k

def light_key(key, amt=0.25):
    k = key+'_l'
    if k not in PALETTE:
        h = PALETTE[key][0].lstrip('#'); r, g, b = [int(h[i:i+2], 16) for i in (0, 2, 4)]
        PALETTE[k] = ('#%02X%02X%02X' % (int(r+(255-r)*amt), int(g+(255-g)*amt), int(b+(255-b)*amt)), PALETTE[key][1]+' (tom claro)')
    return k

# ---- formas ----
def spline_poly(pts, n=12):
    """polígono fechado suave passando pelos pontos (Catmull-Rom)."""
    P = list(pts); N = len(P); out = []
    for i in range(N):
        p0, p1, p2, p3 = P[(i-1) % N], P[i], P[(i+1) % N], P[(i+2) % N]
        for j in range(n):
            t = j/n
            x = 0.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t*t+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t**3)
            y = 0.5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t*t+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t**3)
            out.append((x, y))
    g = Polygon(out).buffer(0)
    return g

def tapered(pts, w0, w1, n=16, wmid=None):
    """membro/rabo: linha central suave com largura variável (w0 -> w1)."""
    ln = curve(pts, n) if len(pts) > 2 else LineString(pts)
    cs = list(ln.coords); m = len(cs)
    L, R = [], []
    for i, (x, y) in enumerate(cs):
        a = cs[min(i+1, m-1)]; b = cs[max(i-1, 0)]
        dx, dy = a[0]-b[0], a[1]-b[1]; d = math.hypot(dx, dy) or 1
        t = i/(m-1)
        w = (w0+(w1-w0)*t)
        if wmid is not None: w = w + (wmid-(w0+w1)/2)*math.sin(math.pi*t)
        w /= 2
        L.append((x-dy/d*w, y+dx/d*w)); R.append((x+dy/d*w, y-dx/d*w))
    g = Polygon(L+R[::-1]).buffer(0)
    g = U(g, circ(cs[0][0], cs[0][1], w0/2), circ(cs[-1][0], cs[-1][1], w1/2))
    return g

def eye_parts(x, y, r=3.4, iris='chocolate', pair_dx=None, name='olho'):
    """olho realista: íris, pupila e brilho. Retorna lista de Parts."""
    xs = [(x, y)] if pair_dx is None else [(x-pair_dx, y), (x+pair_dx, y)]
    return [Part(name+' (íris)', U(*[circ(a, b, r) for a, b in xs]), iris),
            Part(name+' (pupila)', U(*[circ(a, b, r*0.58) for a, b in xs]), 'preto'),
            Part(name+' (brilho)', U(*[circ(a+r*0.32, b+r*0.34, r*0.24) for a, b in xs]), 'branco')]

def fur_marks(geom, spacing=7, length=4.5, angle=lambda x, y: -60, jitter=1.6, seed=1, inset=2.5):
    """traços de bordado simulando pelo dentro de uma região."""
    rnd = random.Random(seed)
    g = geom.buffer(-inset)
    if g.is_empty: return []
    x0, y0, x1, y1 = g.bounds
    out = []
    y = y0
    row = 0
    while y < y1:
        x = x0+(spacing/2 if row % 2 else 0)
        while x < x1:
            px, py = x+rnd.uniform(-jitter, jitter), y+rnd.uniform(-jitter, jitter)
            if g.contains(Point(px, py)):
                a = math.radians(angle(px, py)+rnd.uniform(-10, 10))
                l = length*rnd.uniform(0.8, 1.2)
                ln = LineString([(px, py), (px+l*math.cos(a), py+l*math.sin(a))])
                ln = ln.intersection(g)
                if not ln.is_empty and ln.length > 1: out.append(ln)
            x += spacing
        y += spacing*0.85; row += 1
    return out

def stripes_on(geom, lines_pts, w0=6, w1=2, seed=0):
    """listras (tigre/zebra): cada lista de pontos vira faixa afilada recortada pela geometria."""
    return U(*[tapered(p, w0, w1).intersection(geom) for p in lines_pts])

def spots_on(geom, pts_r, wob=0.25, seed=0):
    rnd = random.Random(seed)
    return U(*[blob(x, y, r, r*rnd.uniform(0.7, 1.0), wob, rnd.randint(4, 7), rnd.uniform(0, 6), rnd.uniform(0, 180)) for x, y, r in pts_r]).intersection(geom)

def flip(parts, cx=0):
    """espelha horizontalmente (animal olhando para o outro lado)."""
    def f(g): return affinity.scale(g, -1, 1, origin=(cx, 0))
    return transform_parts(parts, f)

# ---- sombras automáticas ----
NO_SHADE = {'olho', 'pupila', 'brilho', 'íris', 'dente', 'unha', 'garra', 'nariz', 'sombra', 'luz', 'bolha', 'pinta', 'semente', 'estrela', 'cabinho', 'marca', 'número', 'letra'}

def add_premium(m, strength=1.0):
    """acrescenta camadas de sombra (parte inferior direita) e luz (topo esquerdo) às peças grandes."""
    if getattr(m, 'premium_done', False): return m
    new = []
    for p in m.parts:
        new.append(p)
        low = p.name.lower()
        if any(k in low for k in NO_SHADE) or p.color in ('preto',): continue
        g = p.geom
        if g.is_empty: continue
        x0, y0, x1, y1 = g.bounds
        mn = min(x1-x0, y1-y0)
        if g.area < 300 or mn < 16 or g.buffer(-4.5).is_empty: continue
        d = max(2.0, min(4.2, mn*0.075))*strength
        try:
            inner = g.buffer(-0.9)
            shade = inner.difference(affinity.translate(g, -d, d)).intersection(inner)
            shade = shade.buffer(-0.9).buffer(0.9)
            parts_ = [s for s in polys_of(shade) if s.area > 22 and min(s.bounds[2]-s.bounds[0], s.bounds[3]-s.bounds[1]) > 3.2]
            if parts_:
                new.append(Part('sombra ('+p.name+')', soft(U(*parts_), 0.6), shade_key(p.color)))
            if g.area > 1100 and mn > 26 and g.buffer(-8).area > 200 and p.color not in ('branco', 'marfim', 'creme'):
                hl = g.buffer(-d*1.6).intersection(affinity.translate(g, d*0.9, -d*0.9).buffer(-d*0.9)).difference(affinity.translate(g.buffer(-d*1.6), d*1.2, -d*1.2))
                hl = hl.buffer(-1.0).buffer(1.0)
                hp = [s for s in polys_of(hl) if s.area > 30 and min(s.bounds[2]-s.bounds[0], s.bounds[3]-s.bounds[1]) > 3.2]
                if hp: new.append(Part('luz ('+p.name+')', soft(U(*hp), 0.6), light_key(p.color, 0.22)))
        except Exception:
            pass
    m.parts = new; m.premium_done = True
    return m

def polys_of(g):
    if g is None or g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    if hasattr(g, 'geoms'):
        o = []
        for x in g.geoms: o += polys_of(x)
        return o
    return []
