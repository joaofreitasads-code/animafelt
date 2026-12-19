import sys, json, math
sys.path.insert(0, '/home/user/feltprofit/src')
import build
from render import *
cats = build.collect()
OUT = '/home/user/FeltProfit_Plataforma'
def npages(m):
    pcs = flatten(m)
    regions = [(0, 12, 133, 186, 264.5-133-6)]+[(k, 12, 24, 186, 250) for k in range(1, 6)]
    sl = shelf_pack(pcs, regions); return max(s[0] for s in sl.values())+1
items = []; cat_meta = []
allp = 4+math.ceil(sum(len(ms) for _, (n, ms) in cats.items())/15)+1
for key, (name, ms) in cats.items():
    p = 1+math.ceil(len(ms)/15)+1
    cat_meta.append(dict(key=key, name=name, n=len(ms), file=f'pdf/{key}.pdf', pieces=0))
    for m in ms:
        np_ = npages(m)
        items.append(dict(id=m.id, title=m.title, cat=key, catname=name, level=level_of(m), time=time_of(m), parts=len(flatten(m)),
                          skill=m.skill, page=p, pageAll=allp, colors=[PALETTE[c][1] for c in dict.fromkeys(pp.color for pp in m.parts)][:5], base=PALETTE[m.base][1]))
        p += np_; allp += np_
for c in cat_meta: c['pieces'] = sum(i['parts'] for i in items if i['cat'] == c['key'])
json.dump(dict(cats=cat_meta, items=items), open(f'{OUT}/catalog.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('total pages completo (calculado):', allp-1)
# miniaturas
c = canvas.Canvas('/tmp/thumbs.pdf', pagesize=(80*mm, 80*mm))
for _, (n, ms) in cats.items():
    for m in ms:
        draw_preview(c, m, 0, 0, 80); c.showPage()
c.save()
