import torch

def create_tensor(method: str, shape: list, value: float = 0.0) -> torch.Tensor:
    if method == "zeros":
        return torch.zeros(shape, dtype=torch.float32)

    elif method == "ones":
        return torch.ones(shape, dtype=torch.float32)
    
    elif method == "full":
        return torch.full(shape, value,dtype=torch.float32)
    
# method = input()
# shape = list(input())
# value = float(input())
# create_tensor(method,shape,value)