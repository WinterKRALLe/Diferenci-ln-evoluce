import numpy as np

def sphere(x: np.ndarray) -> float:
    return np.sum(x**2)

def rastrigin(x: np.ndarray) -> float:
    n = len(x)
    return 10 * n + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))

def rosenbrock(x: np.ndarray) -> float:
    return np.sum(100 * (x[1:] - x[:-1]**2)**2 + (1 - x[:-1])**2)