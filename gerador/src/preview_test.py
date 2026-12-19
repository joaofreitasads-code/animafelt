import sys; sys.path.insert(0, '/home/user/feltprofit/src')
from render import *
from m_basic import *
c = canvas.Canvas('/tmp/t.pdf', pagesize=(PW*mm, PH*mm))
parts, ex = number_sheet(3)
m = Motif('Número 3', 'Números', parts, 'menta', 'Contagem', ex, 'contagem'); m.id = 'FM-001'
prepare(m, 120, True)
draw_sheet(c, m)
parts, _ = letter_sheet('A', None)
m = Motif('Letra A', 'Alfabeto', parts, 'bege', 'Letras'); m.id = 'FM-002'
prepare(m, 120, True)
draw_sheet(c, m)
c.save()
