import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    return recursive(functions , x)[1]
    
def recursive(fun, x):
    if len(fun) == 0: return x , 1
    current_val , ans = recursive(fun[1:] ,x )
    if fun[0] == 'square':
        ans = ans * 2 * current_val
        current_val = current_val**2
        return current_val , ans 
    if fun[0] =='sin':
        ans = ans * np.cos(current_val)
        current_val = np.sin(current_val)
        return current_val , ans 
        
    if fun[0] == 'exp':
        ans = ans* np.exp(current_val)
        current_val = np.exp(current_val)
        return current_val , ans 
    if fun[0]=='log':
        ans= ans* (1/current_val)
        current_val =np.log(current_val)
        return current_val , ans

        

   