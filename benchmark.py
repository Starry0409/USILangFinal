import platform
from time import perf_counter
from pathlib import Path
from lexer import tokenize
from parser import parse
from symtable import check_program
from evaluator import evaluate_program
source = 'let total = 0;\n' + 'total = total + twice(2 + 3);\n'*10000
Path('examples/benchmark.txt').write_text(source)
print('Python',platform.python_version(),'statements',10001,'characters',len(source))
results = {}
for name, fn in [('lexer',lambda:tokenize(source)),('parser',lambda:parse(tokens)),('name check',lambda:check_program(ast)),('evaluation',lambda:evaluate_program(ast))]:
    start=perf_counter(); value=fn(); results[name]=(perf_counter()-start)*1000
    if name=='lexer': tokens=value
    if name=='parser': ast=value
    if name=='evaluation': assert value['total']==100000
for name, ms in results.items(): print(f'{name}: {ms:.3f} ms')
print('Largest measured stage:',max(results,key=results.get))
