import dataclasses
import typing as t

from src.exceptions import PySachdevRuntimeError

if t.TYPE_CHECKING:
    from src.lexer.tokens import Token


@dataclasses.dataclass
class Environment:
    enclosing: t.Optional["Environment"] = None
    values: t.Dict[str, t.Any] = dataclasses.field(default_factory=dict)

    @staticmethod
    def _extract_key(name: t.Union[str, "Token"]) -> str:
        """Extract string key whether passed a Token object or a raw string."""
        return name.lexeme if hasattr(name, "lexeme") else name  # type: ignore

    def define(self, name: t.Union[str, "Token"], value: t.Any, /) -> None:
        key = self._extract_key(name)
        self.values[key] = value

    def assign(self, name: t.Union[str, "Token"], value: t.Any, /) -> None:
        key = self._extract_key(name)
        if key in self.values:
            self.values[key] = value
            return
        if self.enclosing:
            self.enclosing.assign(name, value)
            return
        raise PySachdevRuntimeError(f"Undefined variable '{key}'.")

    def assign_at(
        self, distance: int, name: t.Union[str, "Token"], value: t.Any, /
    ) -> None:
        key = self._extract_key(name)
        self.ancestor(distance).values[key] = value

    def get(self, name: t.Union[str, "Token"], /) -> t.Any:
        key = self._extract_key(name)
        if key in self.values:
            return self.values[key]
        if self.enclosing:
            return self.enclosing.get(name)
        raise PySachdevRuntimeError(f"Undefined variable '{key}'.")

    def get_str(self, name: str) -> t.Any:
        return self.get(name)

    def get_at(self, distance: int, name: t.Union[str, "Token"], /) -> t.Any:
        key = self._extract_key(name)
        return self.ancestor(distance).values[key]

    def ancestor(self, distance: int, /) -> "Environment":
        environment: "Environment" = self
        for _ in range(distance):
            assert environment.enclosing is not None
            environment = environment.enclosing
        return environment