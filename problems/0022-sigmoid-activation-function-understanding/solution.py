import math

def sigmoid(z: float) -> float:
    #Your code here
    e=math.exp(-z)
    y=1/(1+e)
    result=round(y,4)
    return result