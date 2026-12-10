import argparse
from src.optim.functions import task_function
from src.optim.methods.passive_research import minimize as passive_research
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

    x_opt, f_min, N = passive_research(task_function, a, b, eps)

    print("Поиск минимума функции методом пассивного поиска")
    print(f"Минимальное значение х = {x_opt}")
    print(f"Значение функции f(x) = {f_min}")
    print(f"Количество шагов N = {N}\n")

    plot_function(f=task_function,
        a=a, b=b, x_opt=x_opt, f_min=f_min, title="Пассивный поиск")
