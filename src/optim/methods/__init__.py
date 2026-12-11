import pkgutil
import importlib

METHODS = {}

for _, module_name, _ in pkgutil.iter_modules(__path__):
    if module_name.startswith("__"):
        continue

    module = importlib.import_module(f"{__name__}.{module_name}")

    if hasattr(module, "minimize"):
        METHODS[module_name] = module.minimize
        