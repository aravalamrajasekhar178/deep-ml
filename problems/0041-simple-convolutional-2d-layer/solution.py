import numpy as np

def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    h,w=input_matrix.shape
    kh,kw=kernel.shape 
    oh=(h+2*padding-kh)//stride+1 
    ow=(w+2*padding-kw)//stride+1 
    padded=np.pad(input_matrix,((padding,padding),(padding,padding)),mode='constant',constant_values=0)
    output=np.zeros((oh,ow),dtype=float) 
    for i in range(oh):
        for j in range(ow):
            mat1=padded[i*stride:i*stride+kh,j*stride:j*stride+kw] 
            output[i,j]=np.sum(np.multiply(mat1,kernel)) 
    return output
    
