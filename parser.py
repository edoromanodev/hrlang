class AST:
    pass


class Assign(AST):
    def __init__(self, name, value):
        self.name = name
        self.value = value


class Print(AST):
    def __init__(self, value):
        self.value = value


def parse(tokens):
    ast = []
    i = 0

    while i < len(tokens):

        tok = tokens[i]

        
        if tok[0] == "ID" and tok[1] == "set":
            name = tokens[i+1][1]
            value = int(tokens[i+3][1])

            ast.append(Assign(name, value))
            i += 4

        
        elif tok[0] == "ID" and tok[1] == "print":
            value = tokens[i+1][1]
            ast.append(Print(value))
            i += 2

        else:
            i += 1

    return ast