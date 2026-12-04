import dataclasses
import enum
from src.utils.curr_ele import CurrEle


class TokenType(enum.StrEnum):
    @classmethod
    def as_dict(cls) -> dict[str, str]:
        """Return a dictionary of the enum values."""
        return {key: str(value) for key, value in cls.__members__.items()}

class SimpleTokenType(TokenType):
    LEFT_PAREN = "("
    RIGHT_PAREN = ")"

    LEFT_BRACE = "{"
    RIGHT_BRACE = "}"

    LEFT_BRACKET = "["
    RIGHT_BRACKET = "]"

    COMMA = ","
    DOT = "."
    SEMICOLON = ";"
    COLON = ":"

    PLUS = "+"
    MINUS = "-"
    STAR = "*"
    SLASH = "/"
    MODULO = "%"
    CARET = "^"
    NOT = "!"

class ComplexTokenType(TokenType):
    EQUAL = "="
    EQUAL_EQUAL = "=="

    NOT_EQUAL = "~="

    LESS = "<"
    LESS_EQUAL = "<="

    GREATER = ">"
    GREATER_EQUAL = ">="

    CONCAT = ".."

    BACKSLASH = '\\'
    AND_BITWISE = "&"
    OR_BITWISE = "|"
    XOR_BITWISE = "~"

    SHIFT_LEFT = "<<"
    SHIFT_RIGHT = ">>"

class LiteralTokenType(TokenType):
    SINGLE_QUOTE = "'"
    DOUBLE_QUOTE = '"'
    IDENTIFIER = enum.auto()
    STRING = enum.auto()
    NUMBER = enum.auto()

class KeywordTokenType(TokenType):
    CONTINUE = "continue"
    NOT = "!"

    FUN = 'fun'
    PRINT = "print"
    AND = "and"
    BREAK = "break"
    DO = "do"
    ELSE = "else"
    ELSEIF = "elseif"
    END = "end"
    FALSE = "false"
    FOR = "for"
    FUNCTION = "function"
    GOTO = "goto"
    IF = "if"
    IN = "in"
    LOCAL = "local"
    NIL = "nil"
    OR = "or"
    REPEAT = "repeat"
    RETURN = "return"
    THEN = "then"
    TRUE = "true"
    UNTIL = "until"
    WHILE = "while"

class EOFTokenType(TokenType):
    EOF = enum.auto()

@dataclasses.dataclass(frozen=True)
class Token:
    token_type: TokenType
    lexeme: str
    literal: object | None
    line: int
    column: int

    def __repr__(self) -> str:
        return f"Token({self.token_type}, {self.lexeme}, {self.literal}, {self.line}, {self.column})"

    @classmethod
    def from_raw(cls, token: TokenType, CurrEle: "CurrEle", literal: object | None = None) -> "Token":
        """Create a token from a raw character."""
        return cls(
            token_type=token,
            lexeme=CurrEle.source[CurrEle.start : CurrEle.curr],
            literal=literal,
            line=CurrEle.line,
            column=CurrEle.col,
        )
    