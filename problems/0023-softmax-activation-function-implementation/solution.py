import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    maxi=max(scores) 
    n=len(scores) 
    for i in range(n):
        scores[i]=scores[i]-maxi 
    t=0 
    for i in scores:
        t+=math.exp(i) 
    l1=[]
    for i in scores:
        e=math.exp(i) 
        l1.append(e/t)
    return l1
    pass