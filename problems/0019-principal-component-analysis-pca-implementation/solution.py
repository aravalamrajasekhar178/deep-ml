import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    mean=np.mean(data,axis=0)
    std=np.std(data,axis=0) 
    std[std==0]=1 
    x=(data-mean)/std 
    n=x.shape[0] 
    cov=(x.T@x)/(n-1) 
    eig_val,eig_vec=np.linalg.eigh(cov)
    indices=np.argsort(eig_val)[::-1]
    eig_val=eig_val[indices]
    eig_vec=eig_vec[:,indices]
    eig_vec=eig_vec[:,:k]
    for i in range(k):
        for j in range(eig_vec.shape[0]):
            if abs(eig_vec[j,i])>1e-10:
                if eig_vec[j,i]<0:
                    eig_vec[:,i]*=-1 
                break
    return np.round(eig_vec,4)     

    pass
