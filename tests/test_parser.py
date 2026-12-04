from src.lexer.tokens import *
from src.parser.parser import Parser

def test_expression_precedence():
 

    tokens = [
        # --- SimpleTokenType ---
        Token(SimpleTokenType.LEFT_PAREN, "(", None, 1, 1),
        Token(SimpleTokenType.RIGHT_PAREN, ")", None, 1, 2),
        Token(SimpleTokenType.LEFT_BRACE, "{", None, 1, 3),
        Token(SimpleTokenType.RIGHT_BRACE, "}", None, 1, 4),
        Token(SimpleTokenType.LEFT_BRACKET, "[", None, 1, 5),
        Token(SimpleTokenType.RIGHT_BRACKET, "]", None, 1, 6),
        Token(SimpleTokenType.COMMA, ",", None, 1, 7),
        Token(SimpleTokenType.DOT, ".", None, 1, 8),
        Token(SimpleTokenType.SEMICOLON, ";", None, 1, 9),
        Token(SimpleTokenType.COLON, ":", None, 1, 10),
        Token(SimpleTokenType.PLUS, "+", None, 1, 11),
        Token(SimpleTokenType.MINUS, "-", None, 1, 12),
        Token(SimpleTokenType.STAR, "*", None, 1, 13),
        Token(SimpleTokenType.SLASH, "/", None, 1, 14),
        Token(SimpleTokenType.MODULO, "%", None, 1, 15),
        Token(SimpleTokenType.CARET, "^", None, 1, 16),
        
        # --- ComplexTokenType ---
        Token(ComplexTokenType.EQUAL, "=", None, 1, 17),
        Token(ComplexTokenType.EQUAL_EQUAL, "==", None, 1, 18),
        Token(ComplexTokenType.NOT_EQUAL, "~=", None, 1, 19),
        Token(ComplexTokenType.LESS, "<", None, 1, 20),
        Token(ComplexTokenType.LESS_EQUAL, "<=", None, 1, 21),
        Token(ComplexTokenType.GREATER, ">", None, 1, 22),
        Token(ComplexTokenType.GREATER_EQUAL, ">=", None, 1, 23),
        Token(ComplexTokenType.CONCAT, "..", None, 1, 24),
        Token(ComplexTokenType.AND_BITWISE, "&", None, 1, 25),
        Token(ComplexTokenType.OR_BITWISE, "|", None, 1, 26),
        Token(ComplexTokenType.XOR_BITWISE, "~", None, 1, 27),
        Token(ComplexTokenType.SHIFT_LEFT, "<<", None, 1, 28),
        Token(ComplexTokenType.SHIFT_RIGHT, ">>", None, 1, 29),
        
        # --- LiteralTokenType ---
        Token(LiteralTokenType.SINGLE_QUOTE, "'", None, 1, 30),
        Token(LiteralTokenType.DOUBLE_QUOTE, '"', None, 1, 31),
        Token(LiteralTokenType.IDENTIFIER, "my_var", "my_var", 1, 32),
        Token(LiteralTokenType.STRING, '"hello"', "hello", 1, 33),
        Token(LiteralTokenType.NUMBER, "42", 42.0, 1, 34),
        
        # --- KeywordTokenType ---
        Token(KeywordTokenType.AND, "and", None, 1, 35),
        Token(KeywordTokenType.BREAK, "break", None, 1, 36),
        Token(KeywordTokenType.DO, "do", None, 1, 37),
        Token(KeywordTokenType.ELSE, "else", None, 1, 38),
        Token(KeywordTokenType.ELSEIF, "elseif", None, 1, 39),
        Token(KeywordTokenType.END, "end", None, 1, 40),
        Token(KeywordTokenType.FALSE, "false", False, 1, 41),
        Token(KeywordTokenType.FOR, "for", None, 1, 42),
        Token(KeywordTokenType.FUNCTION, "function", None, 1, 43),
        Token(KeywordTokenType.GOTO, "goto", None, 1, 44),
        Token(KeywordTokenType.IF, "if", None, 1, 45),
        Token(KeywordTokenType.IN, "in", None, 1, 46),
        Token(KeywordTokenType.LOCAL, "local", None, 1, 47),
        Token(KeywordTokenType.NIL, "nil", None, 1, 48),
        Token(KeywordTokenType.NOT, "not", None, 1, 49),
        Token(KeywordTokenType.OR, "or", None, 1, 50),
        Token(KeywordTokenType.REPEAT, "repeat", None, 1, 51),
        Token(KeywordTokenType.RETURN, "return", None, 1, 52),
        Token(KeywordTokenType.TRUE, "true", True, 1, 54),
        Token(KeywordTokenType.UNTIL, "until", None, 1, 55),
        Token(KeywordTokenType.WHILE, "while", None, 1, 56),
        
        # --- EOFTokenType ---
        Token(EOFTokenType.EOF, "", None, 1, 57),]
    parser = Parser(tokens=tokens)
    print(parser)

if __name__ == '__main__':
    test_expression_precedence()