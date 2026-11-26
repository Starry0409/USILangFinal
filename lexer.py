"""
PA 5 dependency: paste in YOUR OWN completed PA 2 lexer.py here.
(Needed transitively -- symtable.py imports from parser.py, which
imports from this file. PA 5's own new work doesn't touch lexing or
parsing directly.)

This is the same file from PA 2's repo -- copy your own working
tokenize() implementation over this stub before starting parser.py.
Every PA repo is independent (no shared filesystem across repos), so
each pipeline stage bundles its own copy of the prior stages.

Complete tokenize() below. See the assignment, Part B,
for the full requirements. Must use a single compiled master regex
with named groups -- not a hand-rolled character-by-character loop.
"""
import re
from dataclasses import dataclass
from typing import List

@dataclass
class Token:
    type: str
    lexeme: str
    line: int



class LexError(Exception):
    pass



_MASTER_RE = re.compile(
    r"(?P<WS>[ \t\r\n]+)"
    r"|(?P<COMMENT>\#[^\n]*)"
    r"|(?P<NUMBER>\d+)"
    r"|(?P<IDENT>[A-Za-z_]\w*)"
    r"|(?P<PLUS>\+)"
    r"|(?P<MINUS>-)"
    r"|(?P<STAR>\*)"
    r"|(?P<SLASH>/)"
    r"|(?P<LPAREN>\()"
    r"|(?P<RPAREN>\))"
    r"|(?P<ASSIGN>=)"
    r"|(?P<SEMI>;)"
)

_KEYWORDS = {
    "let": "LET",
    "twice": "TWICE",
}



def tokenize(source: str) -> List[Token]:
    tokens = []
    pos = 0
    line = 1

    while pos < len(source):
        match = _MASTER_RE.match(source, pos)

        if not match:
            raise LexError(
                f"Line {line}: unrecognized character {source[pos]!r}."
            )

        kind = match.lastgroup
        lexeme = match.group()

        if kind == "WS":
            line += lexeme.count("\n")
        elif kind == "COMMENT":
            line += lexeme.count("\n")
        elif kind == "NUMBER":
            tokens.append(Token("NUMBER", lexeme, line))
        elif kind == "IDENT":
            token_type = _KEYWORDS.get(lexeme, "IDENT")
            tokens.append(Token(token_type, lexeme, line))
        else:
            tokens.append(Token(kind, lexeme, line))

        pos = match.end()

    tokens.append(Token("EOF", "", line))
    return tokens
