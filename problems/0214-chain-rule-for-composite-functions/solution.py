import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    functions = reversed(functions)
    ans = 1
    current_val = x
    for f in functions:
        if f == 'square':
            ans = ans * 2 * current_val
            current_val = current_val**2
        if f =='sin':
            ans = ans * np.cos(current_val)
            current_val = np.sin(current_val)
            
        if f == 'exp':
            ans = ans* np.exp(current_val)
            current_val = np.exp(current_val)
        if f =='log':
            ans= ans* (1/current_val)
            current_val =np.log(current_val)
    
    return ans
            

    
        

   