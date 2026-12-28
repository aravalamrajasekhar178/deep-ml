import numpy as np

def conv3d_forward_pass(
    input_volume: np.ndarray,
    kernel: np.ndarray,
    stride: tuple[int, int, int] = (1, 1, 1),
    padding: tuple[int, int, int] = (0, 0, 0)
) -> np.ndarray:
    """
    Perform 3D convolution forward pass.
    
    Slide a 3D kernel over input volume, computing dot products.
    
    Args:
        input_volume: Shape (C, D, H, W)
          C = channels, D = depth/time, H = height, W = width
        kernel: Shape (C, kD, kH, kW)
          Must match input channels
        stride: (stride_d, stride_h, stride_w)
          Step size in each dimension
        padding: (pad_d, pad_h, pad_w)
          Zero-padding in each dimension
    
    Returns:
        Output volume: Shape (1, D_out, H_out, W_out)
          Single output channel
        
    Process:
        1. Apply padding to input
        2. Calculate output dimensions
        3. For each output position:
           - Extract 3D patch from input
           - Compute element-wise product with kernel
           - Sum all products -> single output value
    """
    
    c,d,h,w=input_volume.shape 
    _,kd,kh,kw=kernel.shape 
    sd,sh,sw=stride 
    p_d,ph,pw=padding 
    padded=np.pad(input_volume,((0,0),(p_d,p_d),(ph,ph),(pw,pw)),mode='constant') 
    od=(d+2*p_d-kd)//sd+1 
    oh=(h+2*ph-kh)//sh+1 
    ow=(w+2*pw-kw)//sw+1 
    output=np.zeros((1,od,oh,ow))
    for i in range(od):
      for j in range(oh):
        for k in range(ow):
          patch=padded[:,i*sd:i*sd+kd,j*sh:j*sh+kh,k*sw:k*sw+kw]
          output[0,i,j,k]=np.sum(patch*kernel)
    return output 
