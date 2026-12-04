from ast import For
import enum
import typing as t
from unittest import case

from src.exceptions import PySachdevRuntimeError
from src.lexer.tokens import Token
from src.parser.ast import (
    Assign,
    Binary,
    Block,
    Break,
    Call,
    Continue,
    Expr,
    Expression,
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

if t.TYPE_CHECKING:
    from src.interpreter.interpreter import Interpreter


class FunctionType(enum.Enum):
    NONE = enum.auto()
    FUNCTION = enum.auto()


class LoopType(enum.Enum):
    NONE = enum.auto()
    LOOP = enum.auto()


class Resolver:
    def __init__(self, interpreter: "Interpreter") -> None:
        self.interpreter: "Interpreter" = interpreter
        self.scopes: list[dict[str, bool]] = []
        self.current_function: FunctionType = FunctionType.NONE
        self.current_loop: LoopType = LoopType.NONE

    # =========================================================================
    # Entry Point
    # =========================================================================

    def resolve_statements(self, statements: list[Stmt]) -> None:
        """Resolve a list of AST statements."""
        for statement in statements:
            self.resolve_stmt(statement)

    # =========================================================================
    # Statement Resolution
    # =========================================================================

    def resolve_stmt(self, stmt: Stmt) -> None:
        """Resolve scope binding for a statement node."""
        match stmt:
            case Block(statements=stmts):
                self.begin_scope()
                self.resolve_statements(stmts)
                self.end_scope()

            case Var(name=name_tok, initializer=init):
                self.declare(name_tok)
                if init is not None:
                    self.resolve_expr(init)
                self.define(name_tok)

            case Function() as fn_stmt:
                self.declare(fn_stmt.name)
                self.define(fn_stmt.name)
                self.resolve_function(fn_stmt, FunctionType.FUNCTION)

            case Expression(expression=expr):
                self.resolve_expr(expr)

            case If(condition=cond, then_branch=then_b, else_branch=else_b):
                self.resolve_expr(cond)
                self.resolve_stmt(then_b)
                if else_b is not None:
                    self.resolve_stmt(else_b)

            case While(condition=cond, body=body_stmt):
                self.resolve_expr(cond)
                enclosing_loop = self.current_loop
                self.current_loop = LoopType.LOOP
                try:
                    self.resolve_stmt(body_stmt)
                finally:
                    self.current_loop = enclosing_loop

            case Return(value=ret_val):
                if self.current_function == FunctionType.NONE:
                    raise PySachdevRuntimeError("Cannot return from top-level code.")
                if ret_val is not None:
                    self.resolve_expr(ret_val)

            case Break():
                if self.current_loop == LoopType.NONE:
                    raise PySachdevRuntimeError("Cannot use 'break' outside of a loop.")

            case Continue():
                if self.current_loop == LoopType.NONE:
                    raise PySachdevRuntimeError("Cannot use 'continue' outside of a loop.")
            case For(initializer=init, condition=cond, increment=inc, body=body):
                enclosing_loop = self.current_loop
                self.current_loop = (
                    LoopType.FOR
                )  # Ensures break/continue know they are inside a loop

                # Begin a new scope for loop-scoped variables (e.g., local i = 1)
                self._begin_scope()

                if init is not None:
                    if isinstance(init, Stmt):
                        self.resolve_stmt(init)
                    else:
                        self.resolve_expr(init)

                if cond is not None:
                    self.resolve_expr(cond)

                if inc is not None:
                    self.resolve_expr(inc)

                self.resolve_stmt(body)

                self._end_scope()
                self.current_loop = enclosing_loop

            case _:
                raise NotImplementedError(
                    f"Resolver not implemented for statement node: {type(stmt).__name__}"
                )

    # =========================================================================
    # Expression Resolution
    # =========================================================================

    def resolve_expr(self, expr: Expr) -> None:
        """Resolve scope distance for an expression node."""
        match expr:
            case Variable(name=name_tok):
                if (
                    self.scopes
                    and self.scopes[-1].get(name_tok.lexeme) is False
                ):
                    raise PySachdevRuntimeError(
                        f"Cannot read local variable '{name_tok.lexeme}' in its own initializer."
                    )
                self.resolve_local(expr, name_tok)

            case Assign(token=name_tok, value=val_expr):
                self.resolve_expr(val_expr)
                self.resolve_local(expr, name_tok)

            case Binary(left=left_e, right=right_e):
                self.resolve_expr(left_e)
                self.resolve_expr(right_e)

            case Logical(left=left_e, right=right_e):
                self.resolve_expr(left_e)
                self.resolve_expr(right_e)

            case Unary(right=right_e):
                self.resolve_expr(right_e)

            case Grouping(expression=inner_expr):
                self.resolve_expr(inner_expr)

            case Call(callee=callee_e, arguments=args):
                self.resolve_expr(callee_e)
                for arg in args:
                    self.resolve_expr(arg)

            case Get(object=obj_e):
                self.resolve_expr(obj_e)

            case Set(object=obj_e, value=val_e):
                self.resolve_expr(obj_e)
                self.resolve_expr(val_e)

            case Literal():
                pass

            
            case Table(keys=keys, values=values):
                for k in keys:
                    self.resolve_expr(k)
                for v in values:
                    self.resolve_expr(v)

            case Index(object=obj_expr, index=idx_expr):
                self.resolve_expr(obj_expr)
                self.resolve_expr(idx_expr)

            case SetIndex(object=obj_expr, index=idx_expr, value=val_expr):
                self.resolve_expr(obj_expr)
                self.resolve_expr(idx_expr)
                self.resolve_expr(val_expr)
            case _:
                raise NotImplementedError(
                    f"Resolver not implemented for expression node: {type(expr).__name__}"
                    )
    # =========================================================================
    # Helper Resolution Methods
    # =========================================================================

    def resolve_function(self, stmt: Function, fn_type: FunctionType) -> None:
        enclosing_function = self.current_function
        self.current_function = fn_type
        self.begin_scope()
        for param in stmt.params:
            self.declare(param)
            self.define(param)
        self.resolve_statements(stmt.body)
        self.end_scope()
        self.current_function = enclosing_function

    def resolve_local(self, expr: Expr, name: Token) -> None:
        """Search stack of scopes from innermost to outermost to find static depth."""
        for i in range(len(self.scopes) - 1, -1, -1):
            if name.lexeme in self.scopes[i]:
                distance = len(self.scopes) - 1 - i
                self.interpreter.resolve(expr, distance)
                return

    def begin_scope(self) -> None:
        self.scopes.append({})

    def end_scope(self) -> None:
        self.scopes.pop()

    def declare(self, name: Token) -> None:
        if not self.scopes:
            return
        scope = self.scopes[-1]
        scope[name.lexeme] = False  # Declared but not yet defined/initialized

    def define(self, name: Token) -> None:
        if not self.scopes:
            return
        self.scopes[-1][name.lexeme] = True