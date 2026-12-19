# Check one step on CPU

This synthetic CPU check exercises shape, loss, gradient flow and validation mode. It measures no predictive quality.

```python
import torch
from torch import nn

torch.manual_seed(7)
model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 3))
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
x = torch.randn(5, 4)
y = torch.tensor([0, 1, 2, 1, 0])

model.train()
optimizer.zero_grad(set_to_none=True)
logits = model(x)
assert logits.shape == (5, 3)
loss = nn.CrossEntropyLoss()(logits, y)
assert torch.isfinite(loss)
loss.backward()
assert all(p.grad is not None and torch.isfinite(p.grad).all()
           for p in model.parameters())
optimizer.step()

model.eval()
with torch.inference_mode():
    assert model(x[:1]).shape == (1, 3)
```
