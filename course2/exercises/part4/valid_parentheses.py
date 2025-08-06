"""
valid_parentheses("()") # True
valid_parentheses(")(()))") # False
valid_parentheses("(") # False
valid_parentheses("(())((()())())") # True
valid_parentheses('))((') # False
valid_parentheses('())(') # False
valid_parentheses('()()()()())()(') # False
"""

print("(".endswith("("))


def valid_parentheses(parentheses):
    if parentheses.startswith(")") or parentheses.endswith("("):
        return False
    else:
        return True
