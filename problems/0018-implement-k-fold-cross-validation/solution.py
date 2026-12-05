import numpy as np
from typing import List, Tuple

def k_fold_cross_validation(n_samples: int, k: int = 5, shuffle: bool = True) -> List[Tuple[List[int], List[int]]]:
    """
    Generate train/test index splits for k-fold cross-validation.
    
    Args:
        n_samples: Total number of samples in the dataset
        k: Number of folds (default 5)
        shuffle: Whether to shuffle indices before splitting (default True)
    
    Returns:
        List of (train_indices, test_indices) tuples
    """
    # Your code here
    indices=np.arange(n_samples) 
    if shuffle:
        np.random.shuffle(indices) 
    fold_size=[n_samples//k]*k 
    for i in range(n_samples%k):
        fold_size[i]+=1 
    folds=[] 
    st=0 
    for i in fold_size:
        en=st+i 
        folds.append(indices[st:en].tolist()) 
        st=en 
    results=[]
    for i in range(k):
        test_data=folds[i] 
        train_data=[]
        for j in range(k):
            if j!=i:
                train_data+=folds[j] 
        results.append((train_data[:],test_data[:]))
    return results

    pass