from concurrent.futures import interpreter


class PyLuaPrint:
    def arity(self):
        return 1

    def call(self, interpreter, arguments):
        print(arguments[0])
        return None


# Inside Interpreter.__init__ (or before interpreter.interpret(ast)):
interpreter.globals.define("print", PyLuaPrint())
# Note: if interpreter.globals is a plain Python dict, use:
# interpreter.globals["print"] = PyLuaPrint()