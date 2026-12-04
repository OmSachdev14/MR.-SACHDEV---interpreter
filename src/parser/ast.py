import dataclasses
import typing as t
from abc import ABC, abstractmethod
import typing as t
if t.TYPE_CHECKING:
    from src.lexer.tokens import Token

class Expr(ABC):
    """Base class for expressions."""


class Stmt(ABC):
    """Base class for statements."""


@dataclasses.dataclass(frozen=True)
class Assign(Expr):
    """An assignment expression."""

    token: "Token"
    value: Expr

@dataclasses.dataclass(frozen=True)
class Binary(Expr):
    """A binary expression."""

    left: Expr
    operator: "Token"
    right: Expr

@dataclasses.dataclass(frozen=True)
class Call(Expr):
    """A call expression."""

    callee: Expr
    paren: "Token"
    arguments: t.Sequence[Expr]

@dataclasses.dataclass(frozen=True)
class Get(Expr):
    """A get expression."""

    object: Expr
    name: "Token"

@dataclasses.dataclass(frozen=True)
class Grouping(Expr):
    """A grouping expression."""

    expression: Expr

@dataclasses.dataclass(frozen=True)
class Literal(Expr):
    """A literal expression."""

    value: t.Any

@dataclasses.dataclass(frozen=True)
class Logical(Expr):
    """A logical expression."""

    left: Expr
    operator: "Token"
    right: Expr

@dataclasses.dataclass(frozen=True)
class Set(Expr):
    """A set expression."""

    object: Expr
    name: "Token"
    value: Expr

@dataclasses.dataclass(frozen=True)
class Unary(Expr):
    """A unary expression."""

    operator: "Token"
    right: Expr

@dataclasses.dataclass(frozen=True)
class Variable(Expr):
    """A variable expression."""

    name: "Token"

@dataclasses.dataclass(frozen=True)
class Block(Stmt):
    """A block expression."""

    statements: list[Stmt]

@dataclasses.dataclass(frozen=True)
class Break(Stmt):
    """A break statement."""

    keyword: "Token"
@dataclasses.dataclass(frozen=True)
class Continue(Stmt):
    """A continue statement."""

    keyword: "Token"

@dataclasses.dataclass(frozen=True)
class Expression(Stmt):
    """An expression statement."""

    expression: Expr

@dataclasses.dataclass(frozen=True)
class For(Stmt):
    """A for statement."""

    initializer: t.Optional[Expr]
    condition: t.Optional[Expr]
    increment: t.Optional[Expr]
    body: Stmt

@dataclasses.dataclass(frozen=True)
class Function(Stmt):
    """A function expression."""

    name: "Token"
    params: list["Token"]
    body: list[Stmt]

@dataclasses.dataclass(frozen=True)
class If(Stmt):
    """An if expression."""

    condition: Expr
    then_branch: Stmt
    else_branch: t.Optional[Stmt]


@dataclasses.dataclass(frozen=True)
class Print(Stmt):
    """A print statement."""

    expression: Expr

@dataclasses.dataclass(frozen=True)
class Return(Stmt):
    """A return statement."""

    keyword: "Token"
    value: t.Optional[Expr]

@dataclasses.dataclass(frozen=True)
class Var(Stmt):
    """A variable expression."""

    name: "Token"
    initializer: t.Optional[Expr]

@dataclasses.dataclass(frozen=True)
class While(Stmt):
    """A while statement."""

    condition: Expr
    body: Stmt
    for_transformed: bool = False

@dataclasses.dataclass(frozen=True)
class Table(Expr):
    keys: list[Expr] = dataclasses.field(default_factory=list)
    values: list[Expr] = dataclasses.field(default_factory=list)

@dataclasses.dataclass(frozen=True)
class Index(Expr):
    """An index expression for table access."""

    object: Expr
    index: Expr

@dataclasses.dataclass(frozen=True) 
class SetIndex(Expr): 
    object: Expr 
    index: Expr 
    value: Expr