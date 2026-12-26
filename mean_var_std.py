import numpy as np


def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers).reshape(3, 3)

    functions = {
        'mean': np.mean,
        'variance': np.var,
        'standard deviation': np.std,
        'max': np.max,
        'min': np.min,
        'sum': np.sum
    }

    calculations = {}
    for name, func in functions.items():
        calculations[name] = [
            func(matrix, axis=0).tolist(),  # columns
            func(matrix, axis=1).tolist(),  # rows
            func(matrix).tolist()           # all elements
        ]

    return calculations
