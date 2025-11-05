# summary: Math utility functions
# description: Provides mathematical operations using numpy

import numpy as np
from typing import List

def calculate_mean(numbers: List[float]) -> float:
    """Calculate mean using numpy"""
    return float(np.mean(numbers))

def calculate_std(numbers: List[float]) -> float:
    """Calculate standard deviation using numpy"""
    return float(np.std(numbers))

def matrix_multiply(matrix_a: List[List[float]], matrix_b: List[List[float]]):
    """Multiply two matrices"""
    a = np.array(matrix_a)
    b = np.array(matrix_b)
    result = np.matmul(a, b)
    return result.tolist()
