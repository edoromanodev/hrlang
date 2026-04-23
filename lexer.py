import re

TOKEN_SPEC = [
    ("NUMBER", r"\d+"),
    ("ID", r"[a-zA-Z_]+"),
    ("PLUS", r"\+"),
    ("EQ", r"="),
    ("SKIP", r"[ \t]+"),
    ("NEWLINE", r"\n"),
]

def lexer(code):
    tokens = []
    i = 0

    while i < len(code):
        match = None

        for tok_type, pattern in TOKEN_SPEC:
            regex = re.compile(pattern)
            match = regex.match(code, i)

            if match:
                text = match.group(0)

                if tok_type != "SKIP":
                    tokens.append((tok_type, text))

                i = match.end()
                break

        if not match:
            raise Exception(f"Unknown char: {code[i]}")

    return tokens