# parameters.py

from typing import Any, List, Tuple

from parser import BinOp, Number, Variable, Twice
from symtable import Environment



class Cell:
    """A mutable storage location for a variable."""

    __slots__ = ("value",)

    def __init__(self, value: Any) -> None:
        self.value = value

    def __repr__(self):
        return f"Cell({self.value!r})"



class FunctionDecl:
    """A function declaration with parameters and a body."""

    __slots__ = ("params", "body")

    def __init__(self, params: List[str], body) -> None:
        self.params = params
        self.body = body



def evaluate(node, env: Environment):
    """Evaluate supported expression nodes."""

    if isinstance(node, Twice):
        return 2 * evaluate(node.expr, env)
    if isinstance(node, Number):
        return node.value

    if isinstance(node, Variable):
        value = env.resolve(node.name)
        return value.value if isinstance(value, Cell) else value

    if isinstance(node, BinOp):
        if node.op == "neg":
            return -evaluate(node.left, env)

        left = evaluate(node.left, env)
        right = evaluate(node.right, env)

        operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }

        if node.op not in operations:
            raise ValueError(f"Unsupported operator: {node.op}")

        return operations[node.op](left, right)

    raise ValueError(f"Cannot evaluate node: {node!r}")



def assign_through(env: Environment, name: str, value: Any) -> None:
    """Update the value inside an existing Cell."""
    cell = env.resolve(name)

    if not isinstance(cell, Cell):
        raise TypeError(f"Variable {name!r} is not stored in a Cell")

    cell.value = value



def _define_cell(env: Environment, name: str, cell: Cell) -> None:
    """Bind a name to the supplied Cell without copying it."""
    env.define(name, cell)



def bind_parameters(
    param_specs: List[Tuple[str, str]],
    arg_nodes: list,
    caller_env: Environment,
    callee_record,
) -> None:
    """Bind parameters using value, reference, or value-result mode."""
    if len(param_specs) != len(arg_nodes):
        raise ValueError("Parameter count does not match argument count")

    pending_writeback = []

    for (param_name, mode), arg_node in zip(param_specs, arg_nodes):

        if mode == "value":
            value = evaluate(arg_node, caller_env)
            _define_cell(
                callee_record.locals_env,
                param_name,
                Cell(value),
            )

        elif mode == "reference":
            if not isinstance(arg_node, Variable):
                raise TypeError(
                    f"Reference parameter {param_name!r} "
                    "requires a variable argument"
                )

            caller_cell = caller_env.resolve(arg_node.name)

            if not isinstance(caller_cell, Cell):
                raise TypeError(
                    f"Caller variable {arg_node.name!r} "
                    "is not stored in a Cell"
                )

            # Share the exact same Cell.
            _define_cell(
                callee_record.locals_env,
                param_name,
                caller_cell,
            )

        elif mode == "value-result":
            if not isinstance(arg_node, Variable):
                raise TypeError(
                    f"Value-result parameter {param_name!r} "
                    "requires a variable argument"
                )

            destination_cell = caller_env.resolve(arg_node.name)

            if not isinstance(destination_cell, Cell):
                raise TypeError(
                    f"Caller variable {arg_node.name!r} "
                    "is not stored in a Cell"
                )

            # Copy the original value into a separate Cell.
            local_cell = Cell(destination_cell.value)

            _define_cell(
                callee_record.locals_env,
                param_name,
                local_cell,
            )

            # Keep the original destination for copy-back.
            pending_writeback.append(
                (param_name, destination_cell)
            )

        else:
            raise ValueError(f"Unknown parameter mode: {mode!r}")

    # Preserve declaration order for value-result copy-back.
    callee_record.pending_writeback = pending_writeback



def commit_value_result(callee_record, caller_env: Environment) -> None:
    """Copy value-result values back in parameter declaration order."""

    pending = getattr(callee_record, "pending_writeback", [])

    for param_name, destination_cell in pending:
        local_cell = callee_record.locals_env.resolve(param_name)

        if not isinstance(local_cell, Cell):
            raise TypeError(
                f"Parameter {param_name!r} is not stored in a Cell"
            )

        destination_cell.value = local_cell.value
class Closure:
    """A function declaration and its defining environment."""

    def __init__(
        self,
        declaration: FunctionDecl,
        defining_env: Environment,
    ) -> None:
        self.declaration = declaration
        self.defining_env = defining_env

    def call(self, args: list, caller_env: Environment):
        """Call the function using lexical scoping."""

        if len(args) != len(self.declaration.params):
            raise ValueError(
                "Argument count does not match parameter count"
            )

        # Use the defining environment, not the caller's environment.
        callee_env = Environment(parent=self.defining_env)

        for param_name, argument_value in zip(
            self.declaration.params,
            args,
        ):
            _define_cell(
                callee_env,
                param_name,
                Cell(argument_value),
            )

        return evaluate(self.declaration.body, callee_env)
