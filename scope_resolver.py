"""
PA 5: The Scope Resolver -- starter.

Complete resolve_name below. See the assignment, Part B,
for the full requirements.
"""

from symtable import Environment, SemanticError
def resolve_name(
    name: str,
    current_env: Environment,
    call_stack: list[Environment],
    mode: str,
) -> int:
    if mode not in ("static", "dynamic"):
        raise ValueError("mode must be 'static' or 'dynamic'")

    if mode == "static":
        return current_env.resolve(name)

    for env in reversed(call_stack):
        if name in env._names:
            return env._names[name]

    env = current_env
    while env.parent is not None:
        env = env.parent

    if name in env._names:
        return env._names[name]

    raise SemanticError(f"Use of undeclared variable '{name}'")
