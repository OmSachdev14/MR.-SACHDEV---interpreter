'''
this is a test file for the interpreter. It reads a source file, and interprets it, 
printing the result. It also formats the result to unwrap any table objects and 
format 1-based arrays as clean Python lists.
'''


import sys
from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.interpreter.resolver import Resolver
from src.interpreter.interpreter import Interpreter

sys.setrecursionlimit(10000)


def _format_pylua_value(val):
    """Unwrap PyLua table objects and format 1-based arrays as clean Python lists."""
    # Unwrap custom table wrapper (check your table class attribute: .fields, .data, .entries, or .table)
    raw_dict = None
    if isinstance(val, dict):
        raw_dict = val
    else:
        for attr in ("fields", "data", "entries", "elements", "_data", "_fields"):
            if hasattr(val, attr) and isinstance(getattr(val, attr), dict):
                raw_dict = getattr(val, attr)
                break

    if raw_dict is not None:
        n = len(raw_dict)
        if n > 0 and all((i in raw_dict) for i in range(1, n + 1)):
            return [_format_pylua_value(raw_dict[i]) for i in range(1, n + 1)]
        return {k: _format_pylua_value(v) for k, v in raw_dict.items()}

    return val

def run(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        source = file.read()

    tokens = Lexer(source).scan_tokens()
    ast = Parser(tokens=tokens, source=source).parse()

    interpreter = Interpreter()
    Resolver(interpreter).resolve_statements(ast)
    raw_result = interpreter.interpret(ast)

    result = _format_pylua_value(raw_result)
    if result is not None:
        print("Result:", result)
    return result


if __name__ == "__main__":
    file_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "/home/om-sachdev/Desktop/Project X-FACTOR/MR. SACHDEV - interpreter/algorithms/dijkstra.txt"
    )
    run(file_path)