def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    centroids=[] 
    for i in initial_centroids:
        l1=[]
        for j in i:
            l1.append(j) 
        centroids.append(l1[:])
    pts=[]
    for point in points:
        l1=[]
        for i in point:
            l1.append(i) 
        pts.append(l1[:])
    points=pts
    for i in range(max_iterations):
        clusters=[[] for _ in range(k)] 
        for point in points:
            dist=[]
            for c in centroids:
                dist.append(sum((c[j]-point[j])**2 for j in range(len(c))))
            mini=min(dist) 
            idx=dist.index(mini)
            clusters[idx].append(point) 
        dim=len(points[0]) 
        new_centroids=[[] for i in range(k)]

        #print(clusters)
        for j in range(k):
            if len(clusters[j])==0:
                new_centroids[j]=centroids[j] 
                continue 
            l1=[]
            for x in range(dim):
                sum1=0
                for y in range(len(clusters[j])):
                    sum1+=clusters[j][y][x] 
                avg=sum1/len(clusters[j]) 
                l1.append(avg) 
            new_centroids[j]=l1[:] 
        if new_centroids==centroids:
            break 
        centroids=new_centroids
    return [tuple(round(x,4) for x in c) for c in centroids]
        

            


    return final_centroids