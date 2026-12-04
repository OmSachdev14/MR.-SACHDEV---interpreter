from src.lexer.lexer import Lexer 
from src.parser.parser import Parser 
from src.interpreter.resolver import Resolver 
from src.interpreter.interpreter import Interpreter 
def test_basic_variable_assignment():
    source = """ local a = 10 ;
    local b = 20 ;
    local c = a + b ;"""
    # 1\. Lexer 
    lexer = Lexer(source) 
    tokens = lexer.scan_tokens() 
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()
    interpreter = Interpreter() 
    resolver = Resolver(interpreter) 
    resolver.resolve_statements(ast)
    interpreter.interpret(ast)
    assert interpreter.globals.get("a") == 10 
    assert interpreter .globals.get("b") == 20 
    assert interpreter.globals.get("c") == 30 
    print("✓ Basic variable assignment test passed!") 

def test_if_else_conditionals():
    source = """
    local num = 15; 
    local result = ""; 
    if (num > 20) { result = "greater"; }
    elseif (num == 15) { result = "equal";  }
    else { result = "lesser"; }
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    # print("AST:", ast)  # Debug: Print the AST
    # print("Tokens:", tokens)  # Debug: Print the tokens
    resolver.resolve_statements(ast)
    # print('resolver:', interpreter.locals)  # Debug: Print the resolver
    
    # 4. Interpreter
    interpreter.interpret(ast)

    # Assertions
    assert interpreter.globals.get("result") == "equal"
    print("✓ Conditionals (if-elseif-else) test passed!")

def test_while_loop_with_break_and_continue():
    source = """
    local i = 0;
    local sum = 0;

    while (i < 10) {
        i = i + 1;

        if (i == 3) {
            continue;
        }

        if (i == 7) {
            break;
        }

        sum = sum + i;
    }
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    # Added numbers: 1 + 2 + 4 + 5 + 6 = 18 (skips 3, breaks at 7)
    assert interpreter.globals.get("i") == 7
    assert interpreter.globals.get("sum") == 18
    print("✓ While loop with break and continue test passed!")

def test_functions_and_closures():
    source = """
    function make_counter() {
        local count = 0;
        function counter() {
            count = count + 1;
            return count;
        }
        return counter;
    }

    local c1 = make_counter();
    local val1 = c1();
    local val2 = c1();
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    assert interpreter.globals.get("val1") == 1
    assert interpreter.globals.get("val2") == 2
    print("✓ Functions and lexical closures test passed!")

def test_recursion():
    source = """
    function factorial(n) {
        if (n <= 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }

    local result = factorial(5);
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    # 5! = 5 * 4 * 3 * 2 * 1 = 120
    assert interpreter.globals.get("result") == 120
    print("✓ Recursion test passed!")

def test_tables_and_indexing():
    source = """
    local t = {};
    t["name"] = "PySachdev";
    t["version"] = 1;

    local name = t["name"];
    local ver = t["version"];
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    assert interpreter.globals.get("name") == "PySachdev"
    assert interpreter.globals.get("ver") == 1

    print("✓ Tables and indexing test passed!")

def test_table_methods_and_nested_tables():
    source = """
    local game = {};
    game["player"] = {};
    game["player"]["health"] = 100;

    function heal(player_tbl, amount) {
        player_tbl["health"] = player_tbl["health"] + amount;
        return player_tbl["health"];
    }

    game["player"]["heal"] = heal;

    local hp = game["player"]["heal"](game["player"], 25);
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    assert interpreter.globals.get("hp") == 125

    print("✓ Table methods and nested tables test passed!")

def test_mixed_table_keys():
    source = """
    local t = {};

    t[1] = "apple";
    t[2] = "banana";

    t["count"] = 2;
    t["category"] = "fruit";

    local first_item = t[1];
    local second_item = t[2];
    local total = t["count"];
    local cat = t["category"];
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    assert interpreter.globals.get("first_item") == "apple"
    assert interpreter.globals.get("second_item") == "banana"
    assert interpreter.globals.get("total") == 2
    assert interpreter.globals.get("cat") == "fruit"

    print("✓ Mixed array and dictionary keys test passed!")

def test_for_loop():
    source = """
    local sum = 0;

    for (local i = 1; i <= 5; i = i + 1) {
        sum = sum + i;
    }
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    # 1 + 2 + 3 + 4 + 5 = 15
    assert interpreter.globals.get("sum") == 15

    print("✓ For loop test passed!")

def test_break_continue():
    source = """
    local sum_with_continue = 0;
    for (local i = 1; i <= 5; i = i + 1) {
        if (i == 3) {
            continue;       
        }
        sum_with_continue = sum_with_continue + i;
    }

    local last_val = 0;
    for (local i = 1; i <= 10; i = i + 1) {
        if (i == 4) {
            break;
        }
        last_val = i;
    }
    """

    # 1. Lexer
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()

    # 2. Parser
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()

    # 3. Resolver
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)

    # 4. Interpreter Execution
    interpreter.interpret(ast)

    # Assertions
    # sum_with_continue = 1 + 2 + 4 + 5 = 12 (skipped 3)
    assert interpreter.globals.get("sum_with_continue") == 12

    # last_val = 3 (loop breaks when i reaches 4)
    assert interpreter.globals.get("last_val") == 3

    print("✓ Break and continue test passed!")

def test_bubble_sort():
    source = """function bubble_sort(arr, n) {
    local i = 1;
    while (i <= n - 1) {
        local j = 1;
        while (j <= n - i) {
            if (arr[j] > arr[j + 1]) {
                local temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
            j = j + 1;
        }
        i = i + 1;
    }
}

local arr = {};
arr[1] = 64;
arr[2] = 34;
arr[3] = 25;
arr[4] = 12;
arr[5] = 22;
arr[6] = 11;
arr[7] = 90;

local n = 7;
bubble_sort(arr, n);

local first = arr[1];
local middle = arr[4];
local last = arr[7];
"""
    lexer = Lexer(source)
    tokens = lexer.scan_tokens()
    parser = Parser(tokens=tokens, source=source)
    ast = parser.parse()
    interpreter = Interpreter()
    resolver = Resolver(interpreter)
    resolver.resolve_statements(ast)
    interpreter.interpret(ast)

    assert interpreter.globals.get("first") == 11
    assert interpreter.globals.get("middle") == 25
    assert interpreter.globals.get("last") == 90
    print("✓ Bubble sort test passed!")
if __name__ == "__main__": 
    test_bubble_sort()

# if __name__ == "__main__":
#     test_for_loop()

if __name__ == "__main__":
    test_mixed_table_keys()

if __name__ == "__main__":
    test_table_methods_and_nested_tables()

if __name__ == "__main__":
    test_tables_and_indexing()

if __name__ == "__main__":
    test_recursion()

if __name__ == "__main__":
    test_functions_and_closures()

if __name__ == "__main__":
    test_while_loop_with_break_and_continue()

if __name__ == "__main__":
    test_if_else_conditionals()
if __name__ == "__main__":
    test_basic_variable_assignment()