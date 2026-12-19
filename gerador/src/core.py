"""Núcleo: primitivas geométricas (mm) e modelo Part/Motif."""
import math
from shapely.geometry import Point, Polygon, box, LineString, MultiPolygon
from shapely import affinity
from shapely.ops import unary_union

PALETTE = {  # chave: (hex, nome PT)
    'rosa': ('#F4B6C8', 'rosa'), 'rosaesc': ('#E77FA0', 'rosa escuro'),
    'lilas': ('#C3A6E0', 'lilás'), 'roxo': ('#8E6BBF', 'roxo'),
    'menta': ('#A8DBC0', 'verde menta'), 'verde': ('#7DBE6B', 'verde'),
    'verdees': ('#3F8F4A', 'verde escuro'), 'lima': ('#C9DE74', 'verde limão'),
    'amarelo': ('#F7DC6F', 'amarelo'), 'mostarda': ('#E3B23C', 'mostarda'),
    'laranja': ('#F5A25D', 'laranja'), 'pessego': ('#F9CDAD', 'pêssego'),
    'vermelho': ('#E4572E', 'vermelho'), 'azulc': ('#9CCBEB', 'azul céu'),
    'azul': ('#4A90D9', 'azul'), 'marinho': ('#2F4B7C', 'azul marinho'),
    'marrom': ('#A9744F', 'marrom'), 'marromesc': ('#6F4A31', 'marrom escuro'),
    'bege': ('#EBD9B8', 'bege'), 'branco': ('#FFFFFF', 'branco'),
    'cinza': ('#B9BEC4', 'cinza'), 'cinzaesc': ('#6D737A', 'cinza escuro'),
    'preto': ('#2B2B2B', 'preto'), 'turquesa': ('#5CC8C2', 'turquesa'),
    'goiaba': ('#F08A8A', 'coral'),
}

def circ(cx, cy, r): return Point(cx, cy).buffer(r, 40)

def ell(cx, cy, rx, ry, rot=0):
    g = affinity.scale(Point(0, 0).buffer(1, 48), rx, ry)
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def rect(cx, cy, w, h, r=0, rot=0):
    g = box(-w/2, -h/2, w/2, h/2)
    if r > 0: g = soft(g, min(r, w/2-0.01, h/2-0.01))
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def poly(pts): return Polygon(pts)

def tri(cx, cy, w, h, rot=0, r=1.2):
    g = soft(Polygon([(-w/2, -h/2), (w/2, -h/2), (0, h/2)]), r)
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def ngon(cx, cy, R, n, rot=90, r=1.2):
    pts = [(R*math.cos(math.radians(rot+360*i/n)), R*math.sin(math.radians(rot+360*i/n))) for i in range(n)]
    return affinity.translate(soft(Polygon(pts), r), cx, cy)

def star(cx, cy, R, r_in=None, n=5, rot=90, rnd=1.5):
    r_in = r_in or R*0.45
    pts = []
    for i in range(2*n):
        rr = R if i % 2 == 0 else r_in
        a = math.radians(rot + 180*i/n)
        pts.append((rr*math.cos(a), rr*math.sin(a)))
    return affinity.translate(soft(Polygon(pts), rnd), cx, cy)

def heart(cx, cy, s, rot=0):
    pts = []
    for i in range(121):
        t = math.pi*2*i/120
        x = 16*math.sin(t)**3
        y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((x*s/32, y*s/32))
    g = Polygon(pts)
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def soft(g, r=1.2):
    """arredonda cantos convexos e côncavos"""
    if g.is_empty: return g
    h = g.buffer(-r).buffer(2*r).buffer(-r)
    return h if not h.is_empty else g

def blob(cx, cy, rx, ry, k=0.15, n=7, ph=0, rot=0):
    """forma orgânica (nuvem/pedra)"""
    pts = []
    for i in range(160):
        t = 2*math.pi*i/160
        m = 1 + k*math.sin(n*t+ph)
        pts.append((rx*m*math.cos(t), ry*m*math.sin(t)))
    g = Polygon(pts)
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def crescent(cx, cy, R, thick=0.55, rot=0):
    a = circ(0, 0, R); b = circ(R*thick*0.9, R*0.1, R*0.85)
    g = soft(a.difference(b), 1.0)
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def U(*gs): return unary_union([g for g in gs if g is not None])

def move(g, dx=0, dy=0): return affinity.translate(g, dx, dy)
def rot(g, a, o=(0, 0)): return affinity.rotate(g, a, origin=o)
def scl(g, sx, sy=None, o=(0, 0)): return affinity.scale(g, sx, sy if sy is not None else sx, origin=o)
def mirror(g): return affinity.scale(g, -1, 1, origin=(0, 0))

def arc_line(cx, cy, r, a0, a1, n=24):
    return LineString([(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)])

def curve(pts, n=20):
    """Catmull-Rom simples -> LineString"""
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for j in range(n):
            t = j/n
            x = 0.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t*t+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t**3)
            y = 0.5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t*t+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t**3)
            out.append((x, y))
    out.append(P[-2])
    return LineString(out)

def thick(line, w): return line.buffer(w/2, cap_style=1, join_style=1)

class Part:
    def __init__(self, name, geom, color, qty=1, marks=None, note=''):
        self.name, self.geom, self.color, self.qty = name, geom, color, qty
        self.marks = marks or []   # linhas de bordado (shapely LineString) em coords montadas
        self.note = note

class Motif:
    def __init__(self, title, cat, parts, base='bege', skill='', extras=None, steps_kind='geral', word=''):
        self.title, self.cat, self.parts, self.base = title, cat, parts, base
        self.skill, self.extras, self.steps_kind, self.word = skill, extras or [], steps_kind, word
        self.id = ''
    def bounds(self):
        return unary_union([p.geom for p in self.parts]).bounds

def eyes(dx, y, r=2.0, color='preto', name='olho'):
    return Part(name, U(circ(-dx, y, r), circ(dx, y, r)), color, 1)

def transform_parts(parts, fn):
    out = []
    for p in parts:
        q = Part(p.name, fn(p.geom), p.color, p.qty, [fn(m) for m in p.marks], p.note)
        out.append(q)
    return out
