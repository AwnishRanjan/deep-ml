import numpy as np
import math

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    def information_content(p):
        if p <= 0 or p > 1:
            return 0.0
        return -math.log(p)
    e = 0
    cs = 0
    for p , q in zip(P ,Q):
        e += p * information_content(p)
        cs += p* information_content(q)
    
    return (e , cs)
    
    

    

    