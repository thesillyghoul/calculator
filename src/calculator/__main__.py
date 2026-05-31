from .source import Calculator


def main():
  calc = Calculator()

  while True:
    try:
      calc.calculate(input("\nExpression: "))
      print(f"Answer: {calc.prev_ans:,}")

    except KeyboardInterrupt:
      print("\nStatus: calculator exited!")
      exit()

    except Exception as error:
      print(f"Error: {error}!")


if __name__ == "__main__":
  main()
