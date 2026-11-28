import numpy as np
def cross_entropy_derivative(logits: list[float], target: int) -> list[float]:
    """
    Compute the derivative of cross-entropy loss with respect to logits.
    
    Args:
        logits: Raw model outputs (before softmax)
        target: Index of the true class (0-indexed)
        
    Returns:
        Gradient vector where gradient[i] = dL/d(logits[i])
    """
    e_x = np.exp(logits - np.max(logits))
    p = e_x / np.sum(e_x)
    p[target]-=1
    return p.tolist()