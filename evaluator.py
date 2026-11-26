from parser import Declaration, Assignment
from parameters import Cell, evaluate, assign_through
from symtable import Environment

def evaluate_program(ast):
    env = Environment()
    for stmt in ast.statements:
        value = evaluate(stmt.expr, env)
        if isinstance(stmt, Declaration):
            env.define(stmt.name, Cell(value))
        elif isinstance(stmt, Assignment):
            assign_through(env, stmt.name, value)
    return {name: cell.value for name, cell in env._names.items()}
