from re import compile as compile_regex

negation = compile_regex(r"-(?=\(|\-)")
pseudo_num = compile_regex(r"[\d.]+")
operand = compile_regex(r"\d*\.?\d+(?:E-?\d+)?")
num_theory = compile_regex(r"(?:lcm|gcd)\(-?\d+(?:,-?\d+)*\)")
unary_minus = compile_regex(r"(?<=[-+*^/%(dE])-(?=[\d.sctlgf])")
functions = compile_regex(r"a?(?:sin|cos|tan)h?|fact|gcd|lcm|ln|log|sqrt")
tokens = compile_regex(r"(?:(?<=[-+*^/%d()])-)?\d*\.?\d+(?:[eE][-+]?\d+)?|[-+*^/%()d]")
implict_multi = compile_regex(r"(?:ns|[ie)])(?=[\d.(peasctlgf])|[)\d](?=[peasctlgf(])")
symbols = compile_regex(r"[-+*^/%()\d,.eE]+|pi|ans|(?:a?(?:sin|cos|tan)h?|fact|gcd|lcm|ln|log|sqrt)\(")
