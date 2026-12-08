from __future__ import annotations

import sys
import typing as t
from collections.abc import MutableMapping

from src.exceptions import (
    BreakException,
    ContinueException,
    PySachdevError,
    PySachdevRuntimeError,
    ReturnException,
)
from src.interpreter.environment import Environment
from src.interpreter.resolver import Resolver
from src.internals.callables import SachdevCallable, SachdevFunction
from src.internals.table import SachdevTable
from src.lexer.lexer import Lexer
from src.lexer.tokens import (
    ComplexTokenType,
    KeywordTokenType,
    SimpleTokenType,
    Token,
)
from src.parser.ast import (
    Assign,
    Binary,
    Block,
    Break,
    Call,
    Continue,
    Expr,
    Expression,
    For,
    Function,
    Get,
    Grouping,
    If,
    Index,
    Literal,
    Logical,
    Return,
    Set,
    SetIndex,
    Stmt,
    Table,
    Unary,
    Var,
    Variable,
    While,
)
from src.parser.parser import Parser


class PySachdev:
    """Front-end runner for the PySachdev interpreter."""

    def __init__(self) -> None:
        # Keep one interpreter instance so globals persist between REPL inputs.
        self.interpreter = Interpreter()

    def run(self, source: str) -> None:
        """Tokenize, parse, resolve, and execute Sachdev source code."""
        try:
            lexer = Lexer(source)
            tokens = lexer.scan_tokens()

            parser = Parser(tokens=tokens, source=source)
            statements = parser.parse()

            resolver = Resolver(self.interpreter)
            resolver.resolve_statements(statements)

            self.interpreter.interpret(statements)

        except PySachdevError as error:
            print(f"[PySachdev Error]: {error}", file=sys.stderr)

    def run_file(self, path: str) -> None:
        """Read and execute a Sachdev source file."""
        try:
            with open(path, "r", encoding="utf-8") as file:
                source = file.read()
        except FileNotFoundError:
            print(f"Error: Could not open file '{path}'.", file=sys.stderr)
            sys.exit(66)
        except OSError as error:
            print(f"Error: Could not read file '{path}': {error}", file=sys.stderr)
            sys.exit(66)

        self.run(source)

    def run_prompt(self) -> None:
        """Run the interactive REPL."""
        print("PySachdev Interactive REPL")
        print("Press Ctrl+C or Ctrl+D to exit.\n")

        while True:
            try:
                line = input("pySachdev > ")
                if not line.strip():
                    continue
                self.run(line)
            except (KeyboardInterrupt, EOFError):
                print("\nExiting PySachdev.")
                break


class Interpreter:
    """Tree-walk interpreter for the PySachdev AST."""

    def __init__(self) -> None:
        self.globals: Environment = Environment()
        self.environment: Environment = self.globals

        # Maps each resolved expression node to its lexical scope distance.
        self.locals: dict[Expr, int] = {}

    # =========================================================================
    # Entry point and resolver integration
    # =========================================================================

    def interpret(self, statements: list[Stmt]) -> t.Any:
        """Execute a sequence of statements."""
        try:
            for statement in statements:
                self.execute(statement)
        except ReturnException as ret:
            return ret.value
        except PySachdevRuntimeError as error:
            print(f"[PySachdev Runtime Error]: {error}", file=sys.stderr)
        return None
    
    def resolve(self, expr: Expr, depth: int) -> None:
        """Save the lexical distance calculated by the Resolver."""
        self.locals[expr] = depth

    # =========================================================================
    # Statement execution
    # =========================================================================

    def execute(self, stmt: Stmt) -> None:
        """Execute one statement node."""
        match stmt:
            case Expression(expression=expr):
                self.evaSachdevte(expr)

            case Var(name=name_tok, initializer=initializer):
                value = None
                if initializer is not None:
                    value = self.evaSachdevte(initializer)
                self.environment.define(name_tok, value)

            case Function(name=name_tok):
                # A function captures the environment in which it is declared.
                function = SachdevFunction(
                    declaration=stmt,
                    closure=self.environment,
                )
                self.environment.define(name_tok, function)

            case Block(statements=statements):
                self.execute_block(
                    statements,
                    Environment(enclosing=self.environment),
                )

            case If(
                condition=condition,
                then_branch=then_branch,
                else_branch=else_branch,
            ):
                if self.is_truthy(self.evaSachdevte(condition)):
                    self.execute(then_branch)
                elif else_branch is not None:
                    self.execute(else_branch)
            case For(initializer=init, condition=cond, increment=inc, body=body):
                # 1. Create a new lexical environment for loop-scoped variables (e.g., local i = 1)
                previous_env = self.environment
                self.environment = Environment(self.environment)

                try:
                    # 2. Run initializer
                    if init is not None:
                        self.execute(init) if isinstance(init, Stmt) else self.evaSachdevte(init)

                    # 3. Loop while condition holds
                    while cond is None or self.is_truthy(self.evaSachdevte(cond)):
                        try:
                            self.execute(body)
                        except ContinueException:
                            pass  # Catch continue so execution falls through to increment below!
                        except BreakException:
                            break

                        # 4. Increment MUST run after body (even if continue was raised)
                        if inc is not None:
                            self.execute(inc) if isinstance(inc, Stmt) else self.evaSachdevte(inc)
                finally:
                    self.environment = previous_env

            case While(condition=condition, body=body):
                while self.is_truthy(self.evaSachdevte(condition)):
                    try:
                        self.execute(body)
                    except BreakException:
                        break
                    except ContinueException:
                        continue

            case Break():
                raise BreakException()

            case Continue():
                raise ContinueException()

            case Return(value=return_expr):
                value = None
                if return_expr is not None:
                    value = self.evaSachdevte(return_expr)
                raise ReturnException(value)

            case _:
                raise NotImplementedError(
                    "Execution is not implemented for statement node: "
                    f"{type(stmt).__name__}"
                )

    def execute_block(
        self,
        statements: list[Stmt],
        environment: Environment,
    ) -> None:
        """Execute statements in a new environment and restore the old one."""
        previous_environment = self.environment

        try:
            self.environment = environment

            for statement in statements:
                self.execute(statement)
        finally:
            # Always restore the previous environment, including on return/break.
            self.environment = previous_environment

    # =========================================================================
    # Expression evaSachdevtion
    # =========================================================================

    def evaSachdevte(self, expr: Expr) -> t.Any:
        """EvaSachdevte an expression node and return its value."""
        match expr:
            case Literal(value=value):
                return value

            case Grouping(expression=inner_expr):
                return self.evaSachdevte(inner_expr)

            case Unary(operator=operator, right=right_expr):
                right_value = self.evaSachdevte(right_expr)
                return self.evaSachdevte_unary(operator, right_value)

            case Binary(left=left_expr, operator=operator, right=right_expr):
                left_value = self.evaSachdevte(left_expr)
                right_value = self.evaSachdevte(right_expr)
                return self.evaSachdevte_binary(operator, left_value, right_value)

            case Logical(left=left_expr, operator=operator, right=right_expr):
                left_value = self.evaSachdevte(left_expr)

                # Sachdev's 'and' and 'or' return operands, not necessarily booleans.
                if operator.token_type == KeywordTokenType.OR:
                    if self.is_truthy(left_value):
                        return left_value

                elif operator.token_type == KeywordTokenType.AND:
                    if not self.is_truthy(left_value):
                        return left_value

                return self.evaSachdevte(right_expr)

            case Variable(name=name_tok):
                return self.lookup_variable(name_tok, expr)

            case Assign(token=name_tok, value=value_expr):
                value = self.evaSachdevte(value_expr)
                self.assign_variable(name_tok, expr, value)
                return value

            case Call(callee=callee_expr, arguments=arguments):
                callee = self.evaSachdevte(callee_expr)
                evaSachdevted_arguments = [
                    self.evaSachdevte(argument) for argument in arguments
                ]

                if not isinstance(callee, SachdevCallable):
                    raise PySachdevRuntimeError(
                        "Can only call functions and callables, "
                        f"got {type(callee).__name__}."
                    )

                return callee.call(self, evaSachdevted_arguments)

            case Get(object=object_expr, name=name_tok):
                object_value = self.evaSachdevte(object_expr)
                property_name = name_tok.lexeme

                if isinstance(object_value, SachdevTable):
                    return object_value.get(property_name)

                if isinstance(object_value, MutableMapping):
                    return object_value.get(property_name)

                raise PySachdevRuntimeError(
                    f"Cannot access property '{property_name}' on a non-table object."
                )

            case Set(object=object_expr, name=name_tok, value=value_expr):
                object_value = self.evaSachdevte(object_expr)
                value = self.evaSachdevte(value_expr)
                property_name = name_tok.lexeme

                if isinstance(object_value, SachdevTable):
                    object_value.set(property_name, value)
                    return value

                if isinstance(object_value, MutableMapping):
                    object_value[property_name] = value
                    return value

                raise PySachdevRuntimeError(
                    f"Cannot set property '{property_name}' on a non-table object."
                )

            case Index(object=object_expr, index=index_expr):
                object_value = self.evaSachdevte(object_expr)
                index_value = self.evaSachdevte(index_expr)

                if isinstance(object_value, SachdevTable):
                    return object_value.get(index_value)

                if isinstance(object_value, t.Mapping):
                    return object_value.get(index_value)

                raise PySachdevRuntimeError(
                    f"Cannot read index from non-table object of type '{type(object_value).__name__}'."
                )

            case SetIndex(object=object_expr, index=index_expr, value=value_expr):
                object_value = self.evaSachdevte(object_expr)
                index_value = self.evaSachdevte(index_expr)
                value = self.evaSachdevte(value_expr)

                if isinstance(object_value, SachdevTable):
                    object_value.set(index_value, value)
                    return value

                if isinstance(object_value, MutableMapping):
                    object_value[index_value] = value
                    return value

                raise PySachdevRuntimeError(
                    f"Cannot set index on non-table object of type '{type(object_value).__name__}'."
                )

            case Table(keys=keys, values=values):
                # Create a new table instance (SachdevTable or dict depending on your project)
                table = SachdevTable()  # Or {} if using python dicts directly

                for k_expr, v_expr in zip(keys, values):
                    key = self.evaSachdevte(k_expr)
                    val = self.evaSachdevte(v_expr)
                    if isinstance(table, SachdevTable):
                        table.set(key, val)
                    else:
                        table[key] = val

                return table

            case _:
                raise NotImplementedError(
                    "EvaSachdevtion is not implemented for expression node: "
                    f"{type(expr).__name__}"
                )

    # =========================================================================
    # Variable lookup and assignment
    # =========================================================================

    def lookup_variable(self, name: Token, expr: Expr) -> t.Any:
        """Look up a variable using its statically resolved lexical distance."""
        distance = self.locals.get(expr)

        if distance is not None:
            return self.environment.get_at(distance, name)

        # Expressions not recorded by the resolver are treated as globals.
        return self.globals.get(name)

    def assign_variable(
        self,
        name: Token,
        expr: Expr,
        value: t.Any,
    ) -> None:
        """Assign a variable in its resolved environment."""
        distance = self.locals.get(expr)

        if distance is not None:
            self.environment.assign_at(distance, name, value)
        else:
            self.globals.assign(name, value)

    # =========================================================================
    # Unary operators
    # =========================================================================

    def evaSachdevte_unary(self, operator: Token, operand: t.Any) -> t.Any:
        token_type = operator.token_type

        if token_type == SimpleTokenType.MINUS:
            self.check_number_operand(operator, operand)
            return -operand

        if token_type == KeywordTokenType.NOT:
            return not self.is_truthy(operand)

        if token_type == SimpleTokenType.HASH:
            if isinstance(operand, (str, SachdevTable, list, tuple)):
                return len(operand)

            raise PySachdevRuntimeError(
                "Length operator '#' can only be applied to strings or tables."
            )

        raise PySachdevRuntimeError(
            f"Unknown unary operator '{operator.lexeme}'."
        )

    # =========================================================================
    # Binary operators
    # =========================================================================

    def evaSachdevte_binary(
        self,
        operator: Token,
        left: t.Any,
        right: t.Any,
    ) -> t.Any:
        token_type = operator.token_type
        lexeme = operator.lexeme

        try:
            # Arithmetic operators
            if token_type == SimpleTokenType.PLUS:
                self.check_number_operands(operator, left, right)
                return left + right

            if token_type == SimpleTokenType.MINUS:
                self.check_number_operands(operator, left, right)
                return left - right

            if token_type == SimpleTokenType.STAR:
                self.check_number_operands(operator, left, right)
                return left * right

            if token_type == SimpleTokenType.SLASH:
                self.check_number_operands(operator, left, right)
                if right == 0:
                    raise PySachdevRuntimeError("Division by zero.")
                return left / right

            if token_type == SimpleTokenType.MODULO:
                self.check_number_operands(operator, left, right)
                if right == 0:
                    raise PySachdevRuntimeError("Modulo by zero.")
                return left % right

            if token_type == SimpleTokenType.CARET:
                self.check_number_operands(operator, left, right)
                return left**right

            # Sachdev string concatenation operator: ..
            if token_type == ComplexTokenType.CONCAT:
                return str(left) + str(right)

            # Comparisons use lexemes to avoid depending on which token enum
            # contains the single-character or multi-character variant.
            if lexeme == ">":
                return left > right
            if lexeme == ">=":
                return left >= right
            if lexeme == "<":
                return left < right
            if lexeme == "<=":
                return left <= right
            if lexeme == "==":
                return left == right
            if lexeme in ("~=", "!="):
                return left != right

        except PySachdevRuntimeError:
            raise
        except (TypeError, ValueError, OverflowError, ZeroDivisionError) as error:
            raise PySachdevRuntimeError(
                f"Invalid operation '{lexeme}' for "
                f"{type(left).__name__} and {type(right).__name__}: {error}"
            ) from error

        raise PySachdevRuntimeError(
            f"Unknown binary operator '{operator.lexeme}'."
        )

    # =========================================================================
    # Sachdev truthiness and type checking
    # =========================================================================

    @staticmethod
    def is_truthy(value: t.Any) -> bool:
        """
        Sachdev truthiness:
        Only nil (represented by None) and false are falsey.
        Zero and the empty string are truthy.
        """
        return value is not None and value is not False

    @staticmethod
    def check_number_operand(operator: Token, operand: t.Any) -> None:
        # bool is a subclass of int in Python, but is not a Sachdev number here.
        if isinstance(operand, bool) or not isinstance(operand, (int, float)):
            raise PySachdevRuntimeError(
                f"Operand for '{operator.lexeme}' must be a number."
            )

    @staticmethod
    def check_number_operands(
        operator: Token,
        left: t.Any,
        right: t.Any,
    ) -> None:
        if (
            isinstance(left, bool)
            or not isinstance(left, (int, float))
            or isinstance(right, bool)
            or not isinstance(right, (int, float))
        ):
            raise PySachdevRuntimeError(
                f"Operands for '{operator.lexeme}' must be numbers."
            )


def main() -> None:
    runner = PySachdev()

    if len(sys.argv) > 2:
        print(
            "Usage: python pySachdev.py [script.Sachdev]",
            file=sys.stderr,
        )
        sys.exit(64)

    if len(sys.argv) == 2:
        runner.run_file(sys.argv[1])
    else:
        runner.run_prompt()


if __name__ == "__main__":
    main()
