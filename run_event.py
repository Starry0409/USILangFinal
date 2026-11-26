import sys
from pathlib import Path
from lexer import tokenize, LexError
from parser import parse, ParseError
from symtable import check_program, SemanticError
from evaluator import evaluate_program

def main():
    if len(sys.argv) != 2:
        print('Usage: python run_event.py FILE', file=sys.stderr)
        return 2
    try:
        ast = parse(tokenize(Path(sys.argv[1]).read_text(encoding='utf-8')))
        check_program(ast)
        for name, value in evaluate_program(ast).items():
            print(f'{name} = {value}')
    except (OSError, LexError, ParseError, SemanticError, ZeroDivisionError) as exc:
        print(f'{type(exc).__name__}: {exc}', file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
