import math

def binomial_probability(n: int, k: int, p: float) -> float:
    return math.comb(n, k) * math.pow(p , k)* math.pow((1-p) , n-k)
    