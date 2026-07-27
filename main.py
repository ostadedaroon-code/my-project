from calculator import add, subtract, multiply, divide
from helper import print_welcome


def main():
    print_welcome()

    a = 10
    b = 5

    print("a =", a)
    print("b =", b)
    print("add:", add(a, b))
    print("subtract:", subtract(a, b))
    print("multiply:", multiply(a, b))
    print("divide:", divide(a, b))


if __name__ == "__main__":
    main()
