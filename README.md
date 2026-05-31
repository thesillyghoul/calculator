# Simple Calculator

A lightweight command-line frontend for mpmath. This tool uses Regex Parsing & Tokenization and
Shunting-Yard Algorithm (Postfix Evaluation) to evaluate complex mathematical expressions with ease.

## Features

- Basic Arithmetic (`+`, `-`, `*`, `/`, `^`, `%`, `//`)
- Scientific Notation Support (`E`)
- Previous Answer Reference (`ans`)
- Common Mathematical Constants (`pi`, `e`)
- Common Mathematical Functions
- Implicit Multiplication Handling
- Error Handling for Invalid Expressions

### Important Notes

- Ignores Unknown Characters
- Deals With Real Numbers Only
- Respects Global `mp` Context
- Returns `mpf` Object as Result

## Mathematical Functions

| Category              | Functions                       |
| :-------------------- | :------------------------------ |
| Logarithmic           | `ln()`, `log()`                 |
| Number Theory         | `lcm()`, `gcd()`                |
| Arithmetic            | `sqrt()`, `fact()`              |
| Trigonometric         | `sin()`, `cos()`, `tan()`       |
| Inverse Trigonometric | `asin()`, `acos()`, `atan()`    |
| Hyperbolic            | `sinh()`, `cosh()`, `tanh()`    |
| Inverse Hyperbolic    | `asinh()`, `acosh()`, `atanh()` |

## Installation

```bash
# Clone the Repository
git clone https://github.com/thesillyghoul/calculator.git
cd calculator

# Install Dependencies
uv sync
```

## Usage

### CLI Tool

Run the REPL

```bash
cd path/to/calculator
uv run poe dev
```

Example Session

```bash
Expression: (5 * 2) / 2(2.25 + 2.75)
Answer: 25.0

Expression: tan(270)
Error: tan(270.0) : undefined at x = 90 + 180n!

Expression: ans
Answer: 25.0

Expression: pie
Answer: 8.53973422267357

Expression: ^C
Status: calculator exited!
```

### Python API

Add as Dependency

```bash
cd path/to/project
uv add "calculator @ path/to/calculator"
```

Import the Package

```python
from calculator import Calculator

calc = Calculator()

result = calc.calculate("sin(23)^2 + cos(23)^2")

print(f"Result: {result}")
print(f"Last Calculation: {calc.prev_exp} = {calc.prev_ans}")
```
