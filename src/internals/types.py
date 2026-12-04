import dataclasses
import typing as t

from src.exceptions import PySachdevAttributeError, PySachdevIndexError, PySachdevTypeError

from .callables import SachdevCallable

if t.TYPE_CHECKING:
    from src.interpreter.interpreter import Interpreter
    from src.lexer.tokens import Token

__all__: tuple[str, ...] = (
    "SachdevContainer",
    "GetContainer",
    "SetContainer",
)


@dataclasses.dataclass
class SetContainer(SachdevCallable):
    parent: "SachdevContainer"
    token: "Token"

    @property
    def arity(self) -> int:
        return 2

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        idx, value = arguments
        try:
            self.parent.fields[idx] = value
        except (IndexError, KeyError, TypeError):
            raise PySachdevIndexError(
                interpreter.error(self.token, "Index out of range or invalid key.")
            )


@dataclasses.dataclass
class GetContainer(SachdevCallable):
    parent: "SachdevContainer"
    token: "Token"

    @property
    def arity(self) -> int:
        return 1

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        # Note: arguments is passed as a list; unpack the single index argument
        idx = arguments[0]
        try:
            return self.parent.fields[idx]
        except (IndexError, KeyError, TypeError):
            raise PySachdevIndexError(
                interpreter.error(self.token, "Index out of range or key not found.")
            )


@dataclasses.dataclass
class SachdevContainer:
    # 1. Defined fields properly on dataclass
    fields: t.Union[list[t.Any], dict[t.Any, t.Any]] = dataclasses.field(
        default_factory=list
    )

    def __len__(self) -> int:
        return len(self.fields)

    def __getitem__(self, index: int, /) -> t.Any:
        return self.fields[index]

    def __setitem__(self, index: int, value: t.Any, /) -> None:
        self.fields[index] = value

    def __gt__(self, other: t.Any) -> bool:
        if isinstance(other, SachdevContainer):
            try:
                return self.fields > other.fields  # type: ignore
            except TypeError:
                raise PySachdevTypeError(
                    f"Cannot compare {self.__class__.__name__} and {other.__class__.__name__}."
                )
        return False

    def __ge__(self, other: t.Any) -> bool:
        if isinstance(other, SachdevContainer):
            try:
                # 2. Fixed missing return statement
                return self.fields >= other.fields  # type: ignore
            except TypeError:
                raise PySachdevTypeError(
                    f"Cannot compare {self.__class__.__name__} and {other.__class__.__name__}."
                )
        return False

    def __lt__(self, other: t.Any) -> bool:
        if isinstance(other, SachdevContainer):
            try:
                return self.fields < other.fields  # type: ignore
            except TypeError:
                raise PySachdevTypeError(
                    f"Cannot compare {self.__class__.__name__} and {other.__class__.__name__}."
                )
        return False

    def __le__(self, other: t.Any) -> bool:
        if isinstance(other, SachdevContainer):
            try:
                return self.fields <= other.fields  # type: ignore
            except TypeError:
                raise PySachdevTypeError(
                    f"Cannot compare {self.__class__.__name__} and {other.__class__.__name__}."
                )
        return False

    def __bool__(self) -> bool:
        # 3. In Sachdev, containers/tables are always truthy, even when empty
        return True

    def __eq__(self, other: t.Any) -> bool:
        if isinstance(other, SachdevContainer):
            return self.fields == other.fields
        return False

    def __str__(self) -> str:
        return f"{self.__class__.__name__}({self.fields})"

    def get(self, name: "Token", /) -> t.Any:
        match name.lexeme:
            case "get":
                return GetContainer(self, name)
            case "set":
                return SetContainer(self, name)
            case _:
                raise PySachdevAttributeError(f"Unknown attribute '{name.lexeme}'.")

    def set(self, name: "Token", value: t.Any, /) -> None:
        raise PySachdevAttributeError(
            f"Cannot set attribute '{name.lexeme}' on {self.__class__.__name__}."
        )