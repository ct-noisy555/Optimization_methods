def minimize(f, a, b, epsilon=0.05, delta=None):
    if delta is None:
        delta = epsilon * 0.01

    N = 0

    fib = [1, 1]
    while fib[-1] < (b - a) / (2 * epsilon):
        fib.append(fib[-1] + fib[-2])

    n = len(fib) - 1

    if n < 2:
        x_opt = (a + b) / 2
        f_min = f(x_opt)
        return x_opt, f_min, N

    x_left = a + (fib[n - 2] / fib[n]) * (b - a)
    x_right = a + (fib[n - 1] / fib[n]) * (b - a)
    f_left = f(x_left)
    f_right = f(x_right)

    for k in range(1, n - 1):
        if f_left > f_right:
            a, x_left, f_left = x_left, x_right, f_right
            x_right = a + (fib[n - k - 1] / fib[n - k]) * (b - a)
            if k < n - 2:
                f_right = f(x_right)
        else:
            b, x_right, f_right = x_right, x_left, f_left
            x_left = a + (fib[n - k - 2] / fib[n - k]) * (b - a)
            if k < n - 2:
                f_left = f(x_left)

        N += 1

    x_right = x_left + delta
    f_right = f(x_right)

    if f_left > f_right:
        a = x_left
    else:
        b = x_right

    N += 1

    x_opt = (a + b) / 2
    f_min = f(x_opt)

    return x_opt, f_min, N
