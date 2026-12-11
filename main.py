import argparse
from src.optim.functions import FUNCTIONS_DICT  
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

    for func_name, func in FUNCTIONS_DICT.items():
        print(f"\nАнализ функции {func_name}")
        
        N_summary = {}
        vis_points = []

        for method_name, method_func in METHODS.items():
            print(f"\nМетод: {method_name}")
            x_opt, f_min, N = method_func(func, a, b, eps)
            print(f"Оптимальная точка: {x_opt}, значение функции: {f_min}, количество шагов: {N}")
            N_summary[method_name] = N
            vis_points.append((method_name, x_opt, f_min))

        print("\n======Сравнительная статистика=======")
        for method_name, steps in sorted(N_summary.items(), key=lambda item: item[1]):
            print(f"Метод {method_name} завершил работу за {steps}")

        plot_function(f=func, a=a, b=b, results=vis_points, title="Минимум функции")