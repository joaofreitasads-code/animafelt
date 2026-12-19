from real import *
from core import *

def horse(title='Cavalo Alazão', body='caramelo', mane='chocolate', blaze=True, base='menta'):
    torso = spline_poly([(-50, 0), (-46, 22), (-26, 33), (5, 31), (30, 27), (46, 15), (49, -6), (38, -23), (10, -29), (-22, -27), (-44, -19)])
    neck = spline_poly([(30, 26), (40, 52), (56, 78), (70, 86), (76, 70), (68, 48), (60, 22), (50, -2)])
    head = spline_poly([(64, 84), (78, 88), (90, 76), (100, 56), (104, 44), (98, 38), (88, 42), (78, 56), (64, 68)])
    silhouette = soft(U(torso, neck, head), 1.5)
    hind = tapered([(-34, -8), (-42, -32), (-36, -50), (-38, -64)], 20, 7)
    fore = tapered([(34, -10), (37, -32), (35, -50), (36, -64)], 15, 6.5)
    hind_far = affinity.translate(tapered([(-30, -8), (-32, -32), (-26, -50), (-27, -64)], 18, 6.5), 4, 0)
    fore_far = affinity.translate(tapered([(34, -10), (30, -32), (30, -50), (32, -64)], 14, 6), 10, 0)
    hooves = lambda xs: U(*[rect(x, -66, 9, 7, 2) for x in xs])
    tail = tapered([(-48, 14), (-64, 4), (-70, -22), (-62, -50)], 9, 4, wmid=14)
    mane_g = tapered([(58, 84), (48, 68), (40, 50), (32, 30)], 9, 4, wmid=10)
    parts = [Part('tronco', soft(U(torso), 1), body)]  # placeholder replaced below
    parts = [
        Part('pata traseira (longe)', hind_far, shade_key(body)),
        Part('pata dianteira (longe)', fore_far, shade_key(body)),
        Part('rabo', tail, mane),
        Part('corpo (silhueta)', silhouette, body, 1, fur_marks(torso, 8, 5, lambda x, y: -75, seed=3)),
        Part('pata traseira', hind, body),
        Part('pata dianteira', fore, body),
        Part('barriga', torso.intersection(rect(0, -22, 100, 14)), light_key(body, 0.3)),
        Part('crina', mane_g, mane),
        Part('focinho', ell(98, 46, 8, 11, -25).intersection(head), light_key(body, 0.45)),
        Part('casco', hooves([-38, -27, 36, 32]) if False else U(rect(-38, -66, 11, 7, 2), rect(-27, -66, 10, 7, 2), rect(36, -66, 10, 7, 2), rect(32, -66, 10, 7, 2)), 'chocolate'),
        Part('orelha', soft(Polygon([(66, 86), (68, 100), (76, 88)]), 0.8), body),
        Part('orelha (interna)', soft(Polygon([(68, 88), (69, 96), (73, 89)]), 0.5), 'rosaantigo'),
        Part('narina', ell(100, 44, 1.7, 3, -30), 'chocolate'),
    ]
    if blaze: parts.append(Part('estrela (testa)', tapered([(84, 80), (92, 62), (98, 50)], 5, 3).intersection(head), 'marfim'))
    parts += eye_parts(86, 72, 3.0)
    parts[3].marks += []
    return Motif(title, 'Animais', parts, base, 'Anatomia e vocabulário')
