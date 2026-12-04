from .tokens import *
from ..exceptions import *
from ..utils.curr_ele import *

class Lexer:
    def __init__(self,source: str):
        self.source = source
        self.tokens: list[Token] = []
        self.curr_ele = CurrEle(source=self.source)

    def _add_token(self, token_type: TokenType, literal: object | None = None) -> None:
        """Add a token to the list of tokens."""
        self.tokens.append(Token.from_raw(token_type, self.curr_ele, literal))
        
    def _read_string(self, terminator: str = '"') -> None:
        while self.curr_ele.peek() != terminator and not self.curr_ele.at_end():
            if self.curr_ele.peek() == "\n":
                self.curr_ele.bump_line()
            self.curr_ele.advance()
        if self.curr_ele.at_end():
            raise PySachdevValueError(self.curr_ele.error_highlight("Unterminated string."))
        self.curr_ele.advance()
        value = self.curr_ele.source[self.curr_ele.start + 1 : self.curr_ele.curr - 1]
        self._add_token(LiteralTokenType.STRING, value)

    def _read_identifier(self) -> None:
        '''Read an identifier or keyword from the source code.'''
        while self.curr_ele.peek().isalnum() or self.curr_ele.peek() == "_":
            self.curr_ele.advance()
        value = self.curr_ele.source[self.curr_ele.start : self.curr_ele.curr]
        _ids = [i.lexeme for i in self.tokens if i.token_type == LiteralTokenType.IDENTIFIER]
        if value in KeywordTokenType.as_dict().values():
            self._add_token(KeywordTokenType(value))
        else:
            self._add_token(LiteralTokenType.IDENTIFIER, value)

    def _read_number(self) -> None:
        '''Read a number literal from the source code.'''
        while self.curr_ele.peek().isdigit():
            self.curr_ele.advance()
        is_float = False
        if self.curr_ele.peek() == "." and self.curr_ele.peek_next(offset=1).isdigit():
            is_float = True
            self.curr_ele.advance()
            while self.curr_ele.peek().isdigit():
                self.curr_ele.advance()
        value = self.curr_ele.source[self.curr_ele.start : self.curr_ele.curr]
        self._add_token(LiteralTokenType.NUMBER, float(value) if is_float else int(value))

    def _read_complex(self, char:str) -> None:
        '''Read a complex token from the source code.'''
        if self.curr_ele.match(str(ComplexTokenType.EQUAL)):
            self._add_token(ComplexTokenType(f"{char}{str(ComplexTokenType.EQUAL)}"))
        else:
            self._add_token(ComplexTokenType(char))
    
    def _scan_token(self) -> None:
        '''Scan a single token from the source code.'''
        char = self.curr_ele.advance()
        if char in ComplexTokenType.as_dict().values():
            self._read_complex(char)
        elif char in SimpleTokenType.as_dict().values():
            self._add_token(SimpleTokenType(char))
        elif char in (" ", "\t", "\r"):
            pass
        elif char == "\n":
            self.curr_ele.bump_line()
        elif char in (str(LiteralTokenType.SINGLE_QUOTE), str(LiteralTokenType.DOUBLE_QUOTE)):
            self._read_string(LiteralTokenType(char))
        elif char.isalpha() or char == "_":
            self._read_identifier()
        elif char.isdigit():
            self._read_number()
        else:
            raise PySachdevException(self.curr_ele.error_highlight(f"Unexpected character '{char}'."))

    def scan_tokens(self) -> list[Token]:
        '''scan the source file for tokens'''
        while not self.curr_ele.at_end():
            self.curr_ele.start = self.curr_ele.curr
            self._scan_token()  
        eof = Token(
            token_type=EOFTokenType.EOF,
            lexeme="",
            literal=None,
            line=self.curr_ele.line,
            column=self.curr_ele.col,
        )
        self.tokens.append(eof)
        return self.tokens
    



