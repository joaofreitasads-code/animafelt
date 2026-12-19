import sys; sys.path.insert(0, '/home/user/feltprofit/src')
from render import *
def contact(motifs, path, cols=6, rows=5):
    c = canvas.Canvas(path, pagesize=(PW*mm, PH*mm))
    per = cols*rows; cw = PW/cols; ch = (PH-10)/rows
    for pi in range(0, len(motifs), per):
        for k, m in enumerate(motifs[pi:pi+per]):
            r, cc = divmod(k, cols)
            x = cc*cw+2; yt = 5+r*ch
            prepare(m)
            draw_preview(c, m, x, Y(yt+ch-2)+0, cw-4)
            text(c, m.title, x+(cw-4)/2, yt+ch-0.2, 'Body', 6, INK, 'c')
        c.showPage()
    c.save()
if __name__ == '__main__':
    import m_animals
    ms = m_animals.all_animals()
    print(len(ms))
    contact(ms, '/tmp/qa_animals.pdf')
