import math
import numpy as np
def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    features=np.array(features) 
    labels=np.array(labels) 
    weights=np.array(weights) 
    z=np.dot(features,weights)+bias 
    e=1/(1+np.exp(-z))
    mse=np.round(np.mean((e-labels)**2),4) 
    e=np.round(e,4).tolist()
    return e,mse