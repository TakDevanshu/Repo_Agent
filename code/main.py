from utils import add, multiply, divide

def calculate():
    x = 10
    y = 5

    return {
        "sum": add(x, y),
        "product": multiply(x, y),
        "division": divide(x, y)
    }


if __name__ == "__main__":
    print(calculate())
