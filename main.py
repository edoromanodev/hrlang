from lexer import lexer
from parser import parse
from interpreter import Interpreter

code = open("example.hr").read()

tokens = lexer(code)
ast = parse(tokens)

vm = Interpreter()
vm.run(ast)