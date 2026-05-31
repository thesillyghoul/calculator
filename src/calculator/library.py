from math import gcd, lcm

from mpmath import (
  acos,
  acosh,
  asin,
  asinh,
  atan,
  atanh,
  cos,
  cosh,
  degrees,
  e,
  eps,
  factorial,
  floor,
  log,
  log10,
  mp,
  pi,
  power,
  radians,
  sin,
  sinh,
  sqrt,
  tan,
  tanh,
)

e_num = mp.nstr(e, mp.dps)
pi_val = mp.nstr(pi, mp.dps)

operators = {"+", "-", "*", "/", "^", "d", "%"}
all_chars = {"(", ")", *operators}
precedence = {"(": 0, "+": 1, "-": 1, "*": 2, "/": 2, "d": 2, "%": 2, "^": 3}

calc_func = {
  "ln": lambda x: log(x) if x > 0 else "ln(x): expected x > 0",
  "log": lambda x: log10(x) if x > 0 else "log(x): expected x > 0",
  "lcm": lambda x: lcm(*map(int, x)),
  "gcd": lambda x: gcd(*map(int, x)),
  "sin": lambda x: sin(radians(x)),
  "cos": lambda x: cos(radians(x)) if abs(x % 180 - 90) > eps else 0,
  "tan": lambda x: tan(radians(x)) if abs(x % 180 - 90) > eps else "tan(x): undefined at x = 90 + 180n",
  "sqrt": lambda x: sqrt(x) if x >= 0 else "sqrt(x): expected x >= 0",
  "fact": lambda x: factorial(x) if x >= 0 else "fact(x): expected x >= 0",
  "asin": lambda x: degrees(asin(x)) if -1 <= x <= 1 else "asin(x): expected -1 <= x <= 1",
  "acos": lambda x: degrees(acos(x)) if -1 <= x <= 1 else "acos(x): expected -1 <= x <= 1",
  "atan": lambda x: degrees(atan(x)),
  "sinh": lambda x: sinh(x),
  "cosh": lambda x: cosh(x),
  "tanh": lambda x: tanh(x),
  "asinh": lambda x: asinh(x),
  "acosh": lambda x: acosh(x) if x >= 1 else "acosh(x): expected x >= 1",
  "atanh": lambda x: atanh(x) if -1 < x < 1 else "atanh(x): expected -1 < x < 1",
}

calc_nums = {
  "+": lambda a, b: a + b,
  "-": lambda a, b: a - b,
  "*": lambda a, b: a * b,
  "/": lambda a, b: a / b if b != 0 else "/ : division by zero",
  "%": lambda a, b: a % b if b != 0 else "% : division by zero",
  "^": lambda a, b: power(a, b),
  "d": lambda a, b: floor(a / b) if b != 0 else "// : division by zero",
}
