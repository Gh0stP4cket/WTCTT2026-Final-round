import ast
import math
import operator
import re
from pwn import *

host = "10.62.1.10"
port = 9481
io = remote(host, port)

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

# Whitelist allowed functions
FUNCTIONS = {
    "sqrt": math.sqrt,
    "isqrt": math.isqrt,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
}

def safe_eval(node):
    if isinstance(node, ast.Constant):
        return node.value
    elif isinstance(node, ast.BinOp):
        return OPERATORS[type(node.op)](
            safe_eval(node.left), safe_eval(node.right)
        )
    elif isinstance(node, ast.UnaryOp):
        return OPERATORS[type(node.op)](safe_eval(node.operand))
    elif isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id in FUNCTIONS:
            args = [safe_eval(arg) for arg in node.args]
            return FUNCTIONS[node.func.id](*args)
        raise ValueError(f"Unsupported function: {ast.dump(node.func)}")
    else:
        raise ValueError(f"Unsupported expression: {ast.dump(node)}")

def solve_math(expr):
    expr = expr.replace("^", "**")
    tree = ast.parse(expr, mode="eval")
    result = safe_eval(tree.body)
    return str(int(round(result)))

while True:
    try:
        prompt = io.recvline(timeout=1).decode(errors="ignore")
        
        if not prompt:
            prompt = io.recv(timeout=1).decode(errors="ignore")
            if not prompt:
                break

        print(prompt, end="")

        if "Human" in prompt:
            if "gender" in prompt.lower():
                io.sendline("woman".encode())
                print(" -> woman")
            continue
        
        math_match = re.search(r"Q\d+:\s*(.*?)\s*=", prompt)
        if math_match:
            question = math_match.group(1)
            answer = solve_math(question)
            print(f" -> {answer}")
            io.sendline(answer.encode())
            continue

    except EOFError:
        print("\n[*] Connection closed by server.")
        break
    except Exception as e:
        print(f"\n[!] Error: {e}")
        print(io.recvall(timeout=1).decode(errors="ignore"))
        break

print(io.recvall(timeout=2).decode(errors="ignore"))
