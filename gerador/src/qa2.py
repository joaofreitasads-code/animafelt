import sys; sys.path.insert(0, '/home/user/feltprofit/src')
from qa import *
import importlib
mod, attr, out = sys.argv[1:4]
m = importlib.import_module(mod)
ms = []
for f in getattr(m, attr):
    try: ms.append(f())
    except Exception as e:
        import traceback; print('ERRO', getattr(f, '__name__', f), e); traceback.print_exc(limit=2)
print(len(ms))
contact(ms, out)
