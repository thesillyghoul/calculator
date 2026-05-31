from mpmath import mpf

from .library import all_chars, calc_nums, precedence
from .patterns import tokens


def evaluate(expression: str) -> mpf:
  infix = [char if char in all_chars else mpf(char) for char in tokens.findall(expression)]
  stack = []
  postfix = []

  for char in infix:
    if char == "(":
      stack.append(char)
    elif char == ")":
      while stack[-1] != "(":
        postfix.append(stack.pop())
      stack.pop()
    elif isinstance(char, mpf):
      postfix.append(char)
    else:
      while precedence[stack[-1]] > precedence[char] or (
        stack[-1] != "^" and precedence[stack[-1]] == precedence[char]
      ):
        postfix.append(stack.pop())
      stack.append(char)

  for char in postfix:
    if isinstance(char, mpf):
      stack.append(char)
    else:
      op2 = stack.pop()
      res = calc_nums[char](stack.pop(), op2)
      if isinstance(res, str):
        raise Exception(res)
      stack.append(res)

  return stack.pop()
