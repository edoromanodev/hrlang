class Interpreter:
    def __init__(self):
        self.env = {}

    def run(self, ast):
        for node in ast:

            if node.__class__.__name__ == "Assign":
                self.env[node.name] = node.value

            elif node.__class__.__name__ == "Print":
                val = self.env.get(node.value, node.value)
                print(val)