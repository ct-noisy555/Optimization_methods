import numpy as np
import matplotlib.pyplot as plt

def plot_function(f, a, b, x_opt=None, f_min=None, title=None):
    x_vals = np.linspace(a, b, 400)
    f_vals = np.vectorize(f)(x_vals)

    plt.figure(figsize=(8,5))
    plt.plot(x_vals, f_vals, label="График f(x)", color='blue')
    plt.axvline(x=a, color='red', linestyle='--', label=f'a={a}')
    plt.axvline(x=b, color='red', linestyle='--', label=f'b={b}')

    if x_opt is not None and f_min is not None:
        plt.scatter(x=x_opt, y=f_min, color='black', s=60, label=f"min ({x_opt}, {f_min})")

    plt.title(title if title else "График функции")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()

    plt.show()