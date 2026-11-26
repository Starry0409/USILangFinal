import subprocess, sys
from pathlib import Path
from lexer import tokenize, LexError
from parser import parse, ParseError
from symtable import check_program, SemanticError, Environment
from evaluator import evaluate_program
from parameters import Closure, FunctionDecl
from parser import Number
from dispatcher import ClassDecl, USIObject, build_vtable, dispatch

def expect(error, fn):
    try: fn()
    except error: return
    raise AssertionError(f'Expected {error.__name__}')

def run(source):
    ast = parse(tokenize(source)); check_program(ast); return evaluate_program(ast)

for name, error, stage in [('bad_token',LexError,'lexer'),('bad_syntax',ParseError,'parser'),('bad_name',SemanticError,'name check'),('duplicate',SemanticError,'name check'),('zero_divide',ZeroDivisionError,'evaluation'),('bad_twice',ParseError,'parser'),('bad_twice_two',ParseError,'parser')]:
    path = Path('examples') / (name+'.txt')
    expect(error, lambda: run(path.read_text()))
    result = subprocess.run([sys.executable,'run_event.py',str(path)],capture_output=True,text=True)
    assert result.returncode != 0 and error.__name__ in result.stderr
    print(name, stage, error.__name__, 'PASS')
expect(ValueError, lambda: Closure(FunctionDecl(['x'],Number(1,0)),Environment()).call([],None))
expect(AttributeError, lambda: dispatch(USIObject(build_vtable(ClassDecl('Dog',{})),{}),'fly',[],None))
print('Wrong arity and undefined method: PASS')
for name in ['event','event_five','extended']:
    assert subprocess.run([sys.executable,'run_event.py',f'examples/{name}.txt'],capture_output=True).returncode == 0
