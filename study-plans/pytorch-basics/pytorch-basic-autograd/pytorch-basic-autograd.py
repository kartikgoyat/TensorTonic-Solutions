import torch

def compute_gradient(values: torch.Tensor) -> torch.Tensor:

    result = []
    for i in values:
        x = torch.tensor(i, dtype=torch.float32, requires_grad=True)
        y = x**3 + 2*x
        y.backward()
        result.append(x.grad)
    return torch.stack(result)
        
        