import numpy as np
import matplotlib.pyplot as plt

def plot_function(f, a, b, results, title="График функции"):
    x_vals = np.linspace(a, b, 400)
    f_vals = np.vectorize(f)(x_vals)
    
    plt.figure(figsize=(10, 6))
    plt.plot(x_vals, f_vals, label='f(x)', color='black', linewidth=2)
    
    colors = ['red', 'blue', 'green', 'orange', 'purple', 'cyan']
    
    for i, (method_name, x_opt, f_min) in enumerate(results):
        color = colors[i % len(colors)]
        plt.scatter(x_opt, f_min, color=color, s=80, zorder=5, label=method_name)
        
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout() 
    
    plt.show()