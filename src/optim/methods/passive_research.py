import math

def minimize(f, a, b, epsilon=0.05):

    N = math.ceil(((b-a) / epsilon) - 1)
    steps = (b-a) / (N+1)

    points = []
    for k in range(1, N+1):
        x_k = a + k * steps
        points.append(x_k)

    f_values = []
    for point in points:
        f_values.append(f(point))

    f_min = min(f_values)
    x_opt = points[f_values.index(f_min)]

    return x_opt, f_min, N
