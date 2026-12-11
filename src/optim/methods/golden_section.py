import math

def minimize(f, a, b, epsilon=0.05):

    N = 0

    tetta = (math.sqrt(5) - 1) / 2 
    x_left = a + (1 - tetta) * (b - a)
    x_right = a + tetta * (b - a)
    f_left = f(x_left)
    f_right = f(x_right)

    while ((b - a) / 2) > epsilon:
        if f_left > f_right:
            a, x_left, f_left = x_left, x_right, f_right
            x_right = a + tetta * (b - a)
            f_right = f(x_right)
        else:
            b, x_right, f_right = x_right, x_left, f_left
            x_left = a + (1 - tetta) * (b - a)
            f_left = f(x_left)

        N += 1 

    x_opt = (a + b) / 2
    f_min = f(x_opt)

    return x_opt, f_min, N