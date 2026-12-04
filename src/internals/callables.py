import abc
import dataclasses
import typing as t

from src.interpreter.environment import Environment
from src.exceptions import ReturnException

if t.TYPE_CHECKING:
    from src.interpreter.interpreter import Interpreter
    from src.lexer.tokens import Token
    from src.parser.ast import Function as FunctionStmt

__all__: tuple[str, ...] = (
    "SachdevCallable",
    "SachdevFunction",
    "NativeFunction",
)


class SachdevCallable(abc.ABC):
    """Abstract base class for all callable objects in PySachdev."""

    @property
    @abc.abstractmethod
    def arity(self) -> int:
        """Return the number of expected parameters."""
        pass

    @abc.abstractmethod
    def call(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        """Execute the callable with the provided arguments."""
        pass

    def __call__(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        """Alias __call__ to call for convenience."""
        return self.call(interpreter, arguments)


@dataclasses.dataclass
class SachdevFunction(SachdevCallable):
    """Represents a user-defined Sachdev function with closure support."""

    declaration: "FunctionStmt"
    closure: Environment

    @property
    def arity(self) -> int:
        return len(self.declaration.params)

    def call(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        # 1. Create a local environment enclosed by the environment where the function was defined
        environment = Environment(enclosing=self.closure)

        # 2. Bind parameter tokens to arguments (pad missing arguments with None for Sachdev semantics)
        for i, param_token in enumerate(self.declaration.params):
            arg_val = arguments[i] if i < len(arguments) else None
            environment.define(param_token, arg_val)

        # 3. Execute function body inside the local environment
        try:
            interpreter.execute_block(self.declaration.body, environment)
        except ReturnException as return_signal:
            return return_signal.value

        # Sachdev functions return None (nil) if no explicit return statement is hit
        return None

    def __repr__(self) -> str:
        return f"<fn {self.declaration.name.lexeme}>"


@dataclasses.dataclass
class NativeFunction(SachdevCallable):
    """Represents standard library / built-in functions (e.g. print, type, clock)."""

    fn: t.Callable[[list[t.Any]], t.Any]
    _arity: int = 0

    @property
    def arity(self) -> int:
        return self._arity

    def call(self, interpreter: "Interpreter", arguments: list[t.Any], /) -> t.Any:
        return self.fn(arguments)

    def __repr__(self) -> str:
        return "<native fn>"