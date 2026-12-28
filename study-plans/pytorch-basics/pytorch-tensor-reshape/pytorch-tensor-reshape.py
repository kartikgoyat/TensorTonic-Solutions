import torch

def reshape_tensor(x: torch.Tensor, op: str) -> torch.Tensor:
    if op =="flatten":
        return x.flatten()

    elif op =="squeeze":
        return x.squeeze()

    if op =="transpose":
        return x.T
    
