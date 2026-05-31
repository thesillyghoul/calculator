from re import finditer

from mpmath import mp, mpf

from .engine import evaluate
from .library import calc_func, e_num, operators, pi_val
from .patterns import functions, implict_multi, negation, num_theory, operand, pseudo_num, symbols, unary_minus


class Calculator:
  def __init__(self):
    self._prev_ans = None
    self._prev_exp = None

  @property
  def prev_ans(self):
    return self._prev_ans

  @property
  def prev_exp(self):
    return self._prev_exp

  def calculate(self, expression: str) -> mpf:
    expression = "".join(symbols.findall(expression))
    self._prev_exp = expression

    if "ans" in expression and self._prev_ans is None:
      raise Exception("ans : no previous calculation")

    for num in pseudo_num.findall(expression):
      if num.count(".") > 1 or num == ".":
        raise Exception(f"{num} : invalid number format")

    stack = []
    for char in expression:
      if char == "(":
        stack.append(char)
      elif char == ")":
        if not stack or stack[-1] != "(":
          raise Exception("( : missing parenthesis")
        stack.pop()
    if stack:
      raise Exception(") : missing parenthesis")

    expression = negation.sub("-1*", implict_multi.sub(r"\g<0>*", f"({expression})".replace("//", "d")))
    expression = expression.replace("e", e_num).replace("pi", pi_val).replace("ans", mp.nstr(self._prev_ans, mp.dps))

    temp_exp = num_theory.sub("69", unary_minus.sub("", expression))

    if "lcm" in temp_exp:
      raise Exception("lcm() : invalid arguments")

    if "gcd" in temp_exp:
      raise Exception("gcd() : invalid arguments")

    if len(operand.findall(temp_exp)) - 1 != sum(1 for char in temp_exp if char in operators):
      raise Exception("ops : operators and operands inbalance")

    matches = list(finditer(functions, expression))
    while matches:
      m = matches.pop()
      s = m.end()
      fn = m.group()

      i = s + 1
      c = 1
      while c != 0:
        ch = expression[i]
        c += (ch == "(") - (ch == ")")
        i += 1

      raw_arg = expression[s:i]
      res_arg = raw_arg[1:-1].split(",") if fn in ("gcd", "lcm") else evaluate(raw_arg)

      res = calc_func[fn](res_arg)
      if isinstance(res, str):
        raise Exception(res)

      expression = negation.sub("-1*", expression.replace(f"{fn}{raw_arg}", mp.nstr(res, mp.dps)))
      matches = list(finditer(functions, expression))

    self._prev_ans = evaluate(expression)
    return self._prev_ans
