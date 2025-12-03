from collections import deque

class ExprNode:
    def __init__(self, value, left=None, right=None):
        self.value = value   
        self.left = left
        self.right = right


class ExpressionTreeCalculator:
    def __init__(self):

        self.history = deque(maxlen=10)

    def tokenize(self, expr: str):
        tokens = []
        i = 0
        while i < len(expr):
            c = expr[i]
            if c.isspace():
                i += 1
                continue
            if c.isdigit() or c == '.':
                num = c
                i += 1
                while i < len(expr) and (expr[i].isdigit() or expr[i] == '.'):
                    num += expr[i]
                    i += 1
                tokens.append(num)
            elif c in "+-*/^()":
                tokens.append(c)
                i += 1
            else:
                raise ValueError(f"Símbolo no válido: {c}")
        return tokens

    def infix_to_postfix(self, tokens):
        output = []
        stack = []

        prec = {'^': 4, '*': 3, '/': 3, '+': 2, '-': 2}
        right_assoc = {'^'}

        for t in tokens:
            if self.is_number(t):
                output.append(t)
            elif t in prec:
                while (stack and stack[-1] in prec and
                       ((stack[-1] not in right_assoc and prec[stack[-1]] >= prec[t]) or
                        (stack[-1] in right_assoc and prec[stack[-1]] > prec[t]))):
                    output.append(stack.pop())
                stack.append(t)
            elif t == '(':
                stack.append(t)
            elif t == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                if not stack:
                    raise ValueError("Paréntesis desbalanceados.")
                stack.pop()  
        while stack:
            top = stack.pop()
            if top in '()':
                raise ValueError("Paréntesis desbalanceados.")
            output.append(top)
        return output


    def build_tree(self, postfix):
        stack = []
        for token in postfix:
            if self.is_number(token):
                stack.append(ExprNode(float(token)))
            else:
                if len(stack) < 2:
                    raise ValueError("Expresión inválida.")
                right = stack.pop()
                left = stack.pop()
                stack.append(ExprNode(token, left, right))
        if len(stack) != 1:
            raise ValueError("Expresión inválida.")
        return stack[0]


    def evaluate(self, node: ExprNode):
        if node.left is None and node.right is None:
            return node.value

        a = self.evaluate(node.left)
        b = self.evaluate(node.right)
        op = node.value

        if op == '+':
            return a + b
        if op == '-':
            return a - b
        if op == '*':
            return a * b
        if op == '/':
            if b == 0:
                raise ZeroDivisionError("División por cero.")
            return a / b
        if op == '^':
            return a ** b

        raise ValueError(f"Operador desconocido: {op}")


    def inorder(self, node: ExprNode):
        if node.left is None and node.right is None:
            return str(node.value)
        return f"({self.inorder(node.left)} {node.value} {self.inorder(node.right)})"

    def postorder(self, node: ExprNode):
        if node.left is None and node.right is None:
            return str(node.value)
        return f"{self.postorder(node.left)} {self.postorder(node.right)} {node.value}"

 
    def is_number(self, token: str):
        try:
            float(token)
            return True
        except ValueError:
            return False

    def process(self, expr: str):
        tokens = self.tokenize(expr)
        postfix = self.infix_to_postfix(tokens)
        tree = self.build_tree(postfix)
        result = self.evaluate(tree)
        self.history.append((expr, result))
        return tree, result, postfix


def main():
    calc = ExpressionTreeCalculator()

    while True:
        print("\n=== CALCULADORA CON ÁRBOL DE EXPRESIÓN ===")
        print("1. Evaluar expresión")
        print("2. Ver historial")
        print("0. Salir")
        op = input("Opción: ").strip()

        if op == "1":
            expr = input("Ingresa expresión (ej: 3 + 4 * 2): ")
            try:
                tree, result, postfix = calc.process(expr)
                print("\nPostfija :", " ".join(postfix))
                print("Inorder  :", calc.inorder(tree))
                print("Postorder:", calc.postorder(tree))
                print("Resultado:", result)
            except Exception as e:
                print("Error:", e)

        elif op == "2":
            if not calc.history:
                print("Historial vacío.")
            else:
                print("\nHistorial:")
                for i, (e, r) in enumerate(calc.history, start=1):
                    print(f"{i}. {e} = {r}")

        elif op == "0":
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
