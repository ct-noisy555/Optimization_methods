from scipy.optimize import minimize as scipy_minimize

def minimize(f, a, b, epsilon=0.05):

    result = scipy_minimize(lambda x: f(x[0]), x0= [(a + b) / 4], bounds=[(a, b)], tol=epsilon)

    x_opt = result.x[0]
    f_min = result.fun
    N = result.nit

    return x_opt, f_min, N