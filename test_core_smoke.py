from lexer import tokenize
from parser import parse, BinOp
from symtable import Environment, check_program
from scope_resolver import resolve_name
from frames import ActivationRecord, CallStack
from evaluator import evaluate_program
assert [t.type for t in tokenize('let y3 = 5;')]==['LET','IDENT','ASSIGN','NUMBER','SEMI','EOF']
a=parse(tokenize('let x = 2+3*4; x = x-1;')); assert isinstance(a.statements[0].expr.right,BinOp); check_program(a); assert evaluate_program(a)=={'x':13}
g=Environment(); g.define('x',1); local=Environment(g); caller=Environment(g); caller.define('x',2)
assert resolve_name('x',local,[g,caller,local],'static')==1
assert resolve_name('x',local,[g,caller,local],'dynamic')==2
s=CallStack(); f=ActivationRecord('f',{},local,'return',None,None); s.push(f); assert s.current() is f and s.pop() is f
print('Supplemental core smoke checks passed (not original PA tests)')
