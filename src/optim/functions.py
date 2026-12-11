import inspect
import math 

def exponential(x):
    return x * math.exp(x)

def quadro(x):
    return (x ** 4) - x

FUNCTIONS_DICT = {
    name: obj
    for name, obj in globals().items()
    if inspect.isfunction(obj)               
    and obj.__module__ == __name__
    and not name.startswith("__")
}

BOUNDS_DICT = {
    "exponential": (-2.0, 0.0),
    "quadro": (0.0, 1.0)
}