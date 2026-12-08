import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    maxi=max(scores) 
    n=len(scores) 
    for i in range(n):
        scores[i]-=maxi 
    l1=[]
    t=0 
    for i in scores:
        t+=math.exp(i) 
    for i in scores:
        l1.append(math.exp(i)/t)
    return l1
    pass