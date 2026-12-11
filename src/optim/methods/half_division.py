def minimize(f, a, b, epsilon=0.05):

    N = 0
    x_opt = (a+b) / 2
    l_uncer = b - a
    f_min = f(x_opt)

    while (l_uncer / 2) > epsilon:
        x_left = a + l_uncer / 4
        x_right = b - l_uncer / 4

        if f(x_left) < f_min:
            b, x_opt = x_opt, x_left
        elif f(x_right) < f_min:
            a, x_opt = x_opt, x_right
        else:
            a, b = x_left, x_right

        l_uncer = b - a
        N += 1

    return x_opt, f_min, N


