import numpy as np
def softmax_derivative(x: list[float]) -> list[list[float]]:
    e_x = np.exp(x-np.max(x))
    s = e_x/np.sum(e_x)

    return np.diag(s) - np.outer(s, s)