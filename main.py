import argparse
from src.optim.functions import task_function
from src.optim.methods import METHODS
from src.optim.visualization import plot_function 

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="function minimum research")
    parser.add_argument("--a", type=float, help="левая часть отрезка")
    parser.add_argument("--b", type=float, help="правая часть отрезка")
    parser.add_argument("--eps", type=float, help="Точность")

    args = parser.parse_args()
    a = args.a
    b = args.b
    eps = args.eps

    print(f"Отрезок [{a},{b}] с точностью {eps}")

    for method_name, method_func in METHODS.items():
        print(f"Метод: {method_name}")
        x_opt, f_min, N = method_func(task_function, a, b, eps)
        print(f"Оптимальная точка: {x_opt}, значение функции: {f_min}, количество шагов: {N}")

        plot_function(f=task_function, a=a, b=b, x_opt=x_opt, f_min=f_min, title=method_name)