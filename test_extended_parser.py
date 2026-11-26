from lexer import tokenize
from parser import parse, Twice, ParseError
from symtable import check_program
from evaluator import evaluate_program
for expression, expected in [('twice(5)',10),('twice(2+3)',10),('twice(twice(3))',12)]:
    ast = parse(tokenize(f'let x = {expression};'))
    assert isinstance(ast.statements[0].expr, Twice)
    check_program(ast)
    assert evaluate_program(ast)['x'] == expected
for expression in ['twice()', 'twice(5']:
    try: parse(tokenize(f'let x = {expression};'))
    except ParseError: pass
    else: raise AssertionError(expression)
print('Extension checks passed')
