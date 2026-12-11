import math

def minimize(f, a, b, epsilon=0.05, delta=None):
    
    if delta is None:
        delta = epsilon / 2.0
    
    N = 0

    while ((b-a) / 2) > epsilon:
        x_left = ((a+b) / 2) - delta
        x_right = ((a+b) / 2) + delta
        f_left = f(x_left)
        f_right = f(x_right)

        if f_left > f_right:
            a = x_left
        else:
            b = x_right
        N += 1

    x_opt = (a+b) / 2
    f_min = f(x_opt)

    return x_opt, f_min, N