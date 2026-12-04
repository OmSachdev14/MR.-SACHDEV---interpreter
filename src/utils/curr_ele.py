import dataclasses


@dataclasses.dataclass
class CurrEle:
    
    curr: int = 0
    start: int = 0
    source: str = ""
    line: int = 1
    col: int = 1

    def advance(self) -> str:
        self.curr += 1
        self.col += 1
        return self.source[self.curr - 1]

    def bump_line(self) -> None:
        self.line += 1
        self.col = 1

    def match(self, expected: str) -> bool:
        if self.at_end():
            return False
        if self.source[self.curr] != expected:
            return False
        self.curr += 1
        self.col += 1
        return True

    def peek(self, offset: int = 0) -> str:
        if self.curr + offset >= len(self.source):
            return "\0"
        return self.source[self.curr + offset]

    def error_highlight(self, message: str) -> str:
        error  = f"Line {self.line}, Col {self.col}:\n"
        c_line = self.source.splitlines()[self.line - 1]
        return f"{error}\n{c_line}\n{' ' * (self.col - 1)}^\n{message}"

    def at_end(self) -> bool:
        return self.curr >= len(self.source)