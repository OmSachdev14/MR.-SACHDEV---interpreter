import dataclasses
import typing as t

from src.exceptions import PySachdevIndexError
from .callables import SachdevCallable

if t.TYPE_CHECKING:
    from src.interpreter.interpreter import Interpreter
    from src.lexer.tokens import Token

__all__: tuple[str, ...] = (
    "SachdevTable",
    "GetTable",
    "SetTable",
)


@dataclasses.dataclass
class SetTable(SachdevCallable):
    """Callable helper for index/field assignment: t[key] = val or t.key = val."""

    parent: "SachdevTable"
    token: "Token"

    @property
    def arity(self) -> int:
        return 2

    def call(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        if len(arguments) < 2:
            raise PySachdevIndexError(
                interpreter.error(self.token, "Expected key and value for table set.")
            )
        key, value = arguments[0], arguments[1]
        self.parent.set(key, value)
        return value

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        return self.call(interpreter, arguments)


@dataclasses.dataclass
class GetTable(SachdevCallable):
    """Callable helper for index/field access: t[key] or t.key."""

    parent: "SachdevTable"
    token: "Token"

    @property
    def arity(self) -> int:
        return 1

    def call(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        if not arguments:
            raise PySachdevIndexError(
                interpreter.error(self.token, "Expected key for table get.")
            )
        key = arguments[0]
        return self.parent.get(key)

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        return self.call(interpreter, arguments)


@dataclasses.dataclass
class SachdevTable:
    """Unified Sachdev Table structure combining hash map keys and 1-based array sequence indexing."""

    fields: dict[t.Any, t.Any] = dataclasses.field(default_factory=dict)

    def get(self, key: t.Any, /) -> t.Any:
        """Fetch a value by key. Returns None (nil) if key does not exist."""
        target_key = key.lexeme if hasattr(key, "lexeme") else key
        return self.fields.get(target_key, None)

    def set(self, key: t.Any, value: t.Any, /) -> None:
        """Set a value for a key. If value is None (nil), deletes the key from table."""
        target_key = key.lexeme if hasattr(key, "lexeme") else key
        if value is None:
            self.fields.pop(target_key, None)
        else:
            self.fields[target_key] = value

    def __len__(self) -> int:
        """Sachdev '#' length operator: returns contiguous 1-based array sequence length."""
        length = 0
        while (length + 1) in self.fields and self.fields[length + 1] is not None:
            length += 1
        return length

    def __getitem__(self, key: t.Any, /) -> t.Any:
        return self.get(key)

    def __setitem__(self, key: t.Any, value: t.Any, /) -> None:
        self.set(key, value)

    def __bool__(self) -> bool:
        # In Sachdev, tables are ALWAYS truthy (even empty ones: {})
        return True

    def __eq__(self, other: t.Any) -> bool:
        if isinstance(other, SachdevTable):
            return self.fields == other.fields
        return False

    def __str__(self) -> str:
        return f"table: {id(self):#x}"

    def __repr__(self) -> str:
        return f"SachdevTable({self.fields})"