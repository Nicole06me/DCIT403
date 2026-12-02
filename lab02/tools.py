import ast
import operator
import urllib.parse
import urllib.request
import json


def calculator(expression):
    """Safely calculate a basic arithmetic expression."""
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operators:
            return operators[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp) and type(node.op) in operators:
            return operators[type(node.op)](evaluate(node.operand))

        raise ValueError("Unsupported expression")

    try:
        tree = ast.parse(expression, mode="eval")
        return str(evaluate(tree.body))
    except Exception as error:
        return f"Error: {error}"


def wiki_lookup(topic):
    """Look up a short summary of a topic on Wikipedia."""
    try:
        encoded_topic = urllib.parse.quote(topic.replace(" ", "_"))
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_topic}"

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "DCIT403-Lab2/1.0"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        return data.get("extract", "No summary found.")
    except Exception as error:
        return f"Error: {error}"


if __name__ == "__main__":
    print("Calculator test:", calculator("12 * (3 + 2)"))
    print("Unsafe input test:", calculator("__import__('os')"))
    print("Wikipedia test:", wiki_lookup("University of Ghana"))