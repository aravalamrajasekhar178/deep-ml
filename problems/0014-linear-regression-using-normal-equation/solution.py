import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    x=np.array(X) 
    y=np.array(y) 
    xt=x.T 
    a=xt@x 
    a=np.linalg.inv(a) 
    b=xt@y 
    theta=a@b 
    return theta