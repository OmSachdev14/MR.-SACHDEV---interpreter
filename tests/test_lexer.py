from src.lexer.lexer import Lexer
from src.parser.parser import *
from src.interpreter.interpreter import *
import pprint
source = """
local x = 10+20*3
local y = 20
"""


lexer = Lexer(source)
tokens = lexer.scan_tokens()

parser = Parser(tokens=tokens,source=source,lox=PySachdev)
# ast = parser.parse()
print(parser)