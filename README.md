```markdown
# MR. SACHDEV Interpreter

A custom **Tree-Walk Interpreter** written in Python for a dynamically typed, Lua-inspired scripting language. Built from scratch without external parser generators to implement the full language pipeline—from lexical scanning and recursive descent parsing to static semantic resolution and runtime execution.

---

## Architecture Pipeline

```text
Source Code ──▶ Lexer ──▶ Tokens ──▶ Recursive Descent Parser ──▶ AST
                                                                 │
Runtime Output ◀── Interpreter ◀── Environment ◀── Static Resolver

```
###Demo
https://github.com/OmSachdev14/MR.-SACHDEV---interpreter/blob/main/Screencast%20from%202026-12-08%2023-42-46.webm

### Core Components

* **Lexer / Scanner:** Converts raw source strings into immutable `Token` objects with `TokenType` categories, literal values, and line/column tracking for diagnostics.
* **AST & Structural Pattern Matching:** Represents expressions (`Expr`) and statements (`Stmt`) using frozen dataclasses, traversed cleanly via Python `match` / `case` statements.
* **Recursive Descent Parser:** Enforces operator precedence and associativity across arithmetic, bitwise (`&`, `|`, `<<`, `>>`), logical, comparison, concatenation (`..`), and table indexing expressions.
* **Static Resolver Pass:** Walks the AST prior to execution to compute lexical scope distances for $O(d)$ variable resolution, enable closures, and statically validate control-flow invariants (e.g., preventing `break` outside loops).
* **Runtime & Closures:** Uses linked `Environment` symbol tables and `SachdevCallable` / `SachdevFunction` / `NativeFunction` abstractions to support recursion, closures, and native host functions.
* **Unified Dynamic Tables:** Implements Lua-style heterogeneous tables that function seamlessly as both sequential arrays and key-value hash maps with pass-by-reference semantics.

---

## Project Structure

```text
MR.-SACHDEV---interpreter/
├── algorithms/         # DSA implementations written in the language
├── examples/           # Sample scripts demonstrating language features
├── src/                # Core interpreter source (lexer, parser, resolver, interpreter)
├── tests/              # Unit and integration test suites (e.g., test_interpreter.py)
├── __main__.py         # Entry point for running the interpreter
├── pyproject.toml      # Project configuration
└── README.md

```

---

## Getting Started

### Prerequisites

* **Python 3.10+** (uses structural pattern matching `match` / `case`)

### Installation

```bash
git clone [https://github.com/](https://github.com/)<your-username>/MR.-SACHDEV---interpreter.git
cd MR.-SACHDEV---interpreter

```

### Running the Interpreter & Tests

Run the interpreter entry point:

```bash
python3 __main__.py

```

Run the test suite:

```bash
python3 -m tests.test_interpreter

```

---

## Language Example: In-Place Bubble Sort

```lua
function bubble_sort(arr, n) {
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

```

---

## Language Features

* **Data Types:** Numbers, Strings, Booleans, `nil`, Functions (first-class & closures), and Dynamic Tables.
* **Control Flow:** `if` / `else`, `while`, `for`, `break`, and `return`.
* **Scoping:** Lexical scoping via `local` declarations and static scope resolution.
* **Truthiness:** Lua-inspired semantics where only `nil` and `false` are falsy (`0` and `""` evaluate to truthy).
* **Operators:** Arithmetic, relational, logical, bitwise, and string concatenation (`..`).

---

## Inspirations & Roadmap

* **Design Inspirations:** *Crafting Interpreters* (Robert Nystrom) and the Lua 5.1 language specification.
* **Roadmap:**
* [ ] Expand built-in native functions (`len`, math helpers, `push`/`pop`, `clock`) via `NativeFunction`.
* [ ] Complete `for` and `print` AST node handling across all passes.
* [ ] Explore a bytecode Virtual Machine backend for faster execution.
