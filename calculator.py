import argparse
import math
from typing import Callable


def add(a: float, b: float) -> float:
    return a + b


def sub(a: float, b: float) -> float:
    return a - b


def mul(a: float, b: float) -> float:
    return a * b


def div(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Division por cero")
    return a / b


def pow_(a: float, b: float) -> float:
    return math.pow(a, b)


def sqrt_(x: float) -> float:
    if x < 0:
        raise ValueError("Raiz de numero negativo")
    return math.sqrt(x)


OPS: dict[str, Callable[..., float]] = {
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div,
    "pow": pow_,
    "sqrt": sqrt_,
}


def run_cli() -> None:
    parser = argparse.ArgumentParser(prog="calculadora", description="Calculadora virtual en Python")
    parser.add_argument("--op", choices=list(OPS.keys()))
    parser.add_argument("--a", type=float)
    parser.add_argument("--b", type=float)
    parser.add_argument("--x", type=float)
    args = parser.parse_args()

    if args.op:
        try:
            if args.op == "sqrt":
                if args.x is None:
                    raise SystemExit("Falta argumento --x para sqrt")
                print(sqrt_(args.x))
                return
            if args.a is None or args.b is None:
                raise SystemExit("Faltan argumentos --a y/o --b")
            fn = OPS[args.op]
            print(fn(args.a, args.b))
            return
        except Exception as e:
            print(f"Error: {e}")
            raise SystemExit(1)

    while True:
        print("\nCalculadora")
        print("1) Sumar")
        print("2) Restar")
        print("3) Multiplicar")
        print("4) Dividir")
        print("5) Potencia")
        print("6) Raiz cuadrada")
        print("0) Salir")
        print("9) Saltar")
        choice = input("Elige opcion: ").strip()
        if choice == "0":
            break
        try:
            if choice == "6":
                x = float(input("x: "))
                print(sqrt_(x))
                continue
            a = float(input("a: "))
            b = float(input("b: "))
            if choice == "1":
                print(add(a, b))
            elif choice == "2":
                print(sub(a, b))
            elif choice == "3":
                print(mul(a, b))
            elif choice == "4":
                print(div(a, b))
            elif choice == "5":
                print(pow_(a, b))
            else:
                print("Opcion invalida")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run_cli()
