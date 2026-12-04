import enum
import typing as t

__all__: tuple[str, ...] = (
    "PySachdevErrorTypes",
    "PySachdevException",
    "PySachdevRuntimeError",
    "PySachdevSyntaxError",
    "PySachdevNameError",
    "PySachdevTypeError",
    "PySachdevValueError",
    "PySachdevIndexError",
    "PySachdevKeyboardInterrupt",
    "PySachdevParseError",
    "PySachdevReturnError",
    "PySachdevBreakError",
    "PySachdevContinueError",
    "PySachdevResolutionError",
    "PySachdevAttributeError",
    "PySachdevFileNotFoundError",
)


class PySachdevErrorTypes(enum.IntEnum):
    EX_OK = 0
    EX_USAGE = 64
    EX_DATAERR = 65
    EX_NOINPUT = 66
    EX_NOUSER = 67
    EX_NOHOST = 68
    EX_UNAVAILABLE = 69
    EX_SOFTWARE = 70
    EX_OSERR = 71
    EX_OSFILE = 72
    EX_CANTCREAT = 73
    EX_IOERR = 74
    EX_TEMPFAIL = 75
    EX_PROTOCOL = 76
    EX_NOPERM = 77
    EX_CONFIG = 78


class PySachdevException(Exception):
    """Base class for exceptions in this module."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        self.message = message
        self.error_type = error_type
        super().__init__(self.message)

    def __str__(self) -> str:
        return f"{self.error_type.name}: {self.message}"


class PySachdevParseError(PySachdevException):
    """Exception raised for errors in the parse."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_USAGE) -> None:
        super().__init__(message, error_type)


class PySachdevKeyboardInterrupt(PySachdevException):
    """Exception raised for errors in the keyboard."""

    def __init__(self, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__("Keyboard Interrupt", error_type)


class PySachdevRuntimeError(PySachdevException, RuntimeError):
    """Exception raised for errors in the runtime."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_USAGE) -> None:
        super().__init__(message, error_type)


class PySachdevSyntaxError(PySachdevException):
    """Exception raised for errors in the syntax."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_USAGE) -> None:
        super().__init__(message, error_type)


class PySachdevNameError(PySachdevException):
    """Exception raised for errors in the name."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_USAGE) -> None:
        super().__init__(message, error_type)


class PySachdevTypeError(PySachdevException):
    """Exception raised for errors in the type."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_USAGE) -> None:
        super().__init__(message, error_type)


class PySachdevValueError(PySachdevException):
    """Exception raised for errors in the value."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_DATAERR) -> None:
        super().__init__(message, error_type)


class PySachdevIndexError(PySachdevException):
    """Exception raised for errors in the index."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_DATAERR) -> None:
        super().__init__(message, error_type)


class PySachdevReturnError(PySachdevRuntimeError):
    def __init__(self, message: str, value: t.Any, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        self.value = value
        super().__init__(message, error_type)


class PySachdevBreakError(PySachdevRuntimeError):
    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message, error_type)


class PySachdevContinueError(PySachdevRuntimeError):
    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message, error_type)


class PySachdevResolutionError(PySachdevException):
    """Exception raised for errors in the resolution."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message, error_type)


class PySachdevAttributeError(PySachdevException):
    """Exception raised for errors in the attribute."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message, error_type)


class PySachdevFileNotFoundError(PySachdevException):
    """Exception raised for errors in the file."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_NOINPUT) -> None:
        super().__init__(message, error_type)

class PySachdevError(PySachdevException):
    """General exception for Sachdev errors."""

    def __init__(self, message: str, error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message, error_type)

class BreakException(Exception):
    """Exception raised for break statements in loops."""

    def __init__(self, message: str = "Break statement encountered.", error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message)
        self.error_type = error_type

class ContinueException(Exception):
    """Exception raised for continue statements in loops."""

    def __init__(self, message: str = "Continue statement encountered.", error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message)
        self.error_type = error_type

class ReturnException(Exception):
    """Exception raised for return statements in functions."""

    def __init__(self, value: t.Any, message: str = "Return statement encountered.", error_type: PySachdevErrorTypes = PySachdevErrorTypes.EX_SOFTWARE) -> None:
        super().__init__(message)
        self.value = value
        self.error_type = error_type