import numpy as np

def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> tuple[float, ...]:
    ans = ()
    if func_name =='poly2d':
        x , y = point[0] , point[1]
        return (2 *x * y + y**2  , x**2 + 2*x*y)
    elif func_name =='exp_sum':
        x , y = point[0] , point[1]
        return (np.exp(x+y) , np.exp(x+y))

    elif func_name =='product_sin':
        x , y = point[0] , point[1]
        return (np.sin(y) , x * np.cos(y))

    elif func_name =='poly3d':
        x , y,z = point[0] , point[1], point[2]
        return (2*x*y , x**2+z**2 , 2* z *y)
    elif func_name =='squared_error':
        x , y = point[0] , point[1]
        return(2*x-2*y , 2*y-2*x)
    



 