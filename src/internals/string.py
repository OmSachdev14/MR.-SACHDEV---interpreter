import dataclasses
import typing as t

from src.exceptions import PySachdevAttributeError

from .array import SachdevArray
from .callables import SachdevFunction
from .types import LoxContainer

if t.TYPE_CHECKING:
    from src.interpreter.interpreter import Interpreter
    from src.lexer.tokens import Token



@dataclasses.dataclass
class StringCallable(SachdevFunction):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        raise NotImplementedError

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        raise NotImplementedError


@dataclasses.dataclass
class Lower(StringCallable):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        return 0

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> str:
        return self.parent.fields.lower()


@dataclasses.dataclass
class Upper(StringCallable):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        return 0

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> str:
        return self.parent.fields.upper()


@dataclasses.dataclass
class Replace(StringCallable):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        return 2

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> str:
        self.parent.fields = self.parent.fields.replace(str(arguments[0]), str(arguments[1]))
        return self.parent.fields


@dataclasses.dataclass
class Split(StringCallable):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        return 1

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> SachdevArray:
        return SachdevArray([SachdevString(s) for s in self.parent.fields.split(str(arguments[0]))])


@dataclasses.dataclass
class Check(StringCallable):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        return 0

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> bool:
        check = getattr(self.parent.fields, self.token.lexeme)
        if check is None:
            raise PySachdevAttributeError(interpreter.error(self.token, f"String has no attribute {self.token.lexeme!r}."))
        return check()


@dataclasses.dataclass
class Contains(StringCallable):
    parent: "SachdevString"
    token: "Token"

    @property
    def arity(self) -> int:
        return 1

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> bool:
        return str(arguments[0]) in str(self.parent.fields)


class SachdevString(LoxContainer):
    parent: t.Type["SachdevString"]
    fields: str
    methods: dict[str, t.Type[StringCallable]] = {
        "lower": Lower,
        "upper": Upper,
        "replace": Replace,
        "split": Split,
        "isalnum": Check,
        "isalpha": Check,
        "isdecimal": Check,
        "isdigit": Check,
        "isidentifier": Check,
        "islower": Check,
        "isnumeric": Check,
        "isprintable": Check,
        "isspace": Check,
        "istitle": Check,
        "isupper": Check,
        "isascii": Check,
        "contains": Contains,
    }

    def __init__(self, fields: str, /) -> None:
        self.fields = str(fields)
        self.parent = SachdevString

    def __str__(self) -> str:
        return str(self.fields)

    def __repr__(self) -> str:
        return f"SachdevString({self.fields!r})"

    def __int__(self) -> int:
        return int(self.fields)

    def __float__(self) -> float:
        return float(self.fields)

    def __mul__(self, other: int) -> "SachdevString":
        return SachdevString(self.fields * other)

    def __hash__(self) -> int:
        return hash(self.fields)

    def get(self, name: "Token", /) -> t.Any:
        try:
            return super().get(name)
        except PySachdevAttributeError:
            pass
        try:
            return self.methods[name.lexeme](self, name)  # type: ignore
        except KeyError:
            raise PySachdevAttributeError(f"String has no method '{name.lexeme}'.")