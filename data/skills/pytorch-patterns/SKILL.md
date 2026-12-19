---
name: pytorch-patterns
description: Implement or debug PyTorch modules, tensor shapes, datasets, training loops, evaluation mode and checkpoints. Use for explicit PyTorch work or existing torch code. Leave general tabular baselines to machine-learning and independent performance audits to validate-model.
---

# PyTorch implementation

Start with the user's code, input shapes, objective and execution environment. Limit changes to the failing operation or requested feature.

## Establish the batch contract

- Record axes, dtypes, devices and expected output shape at the input, model and loss. For single-label classification use floating logits shaped `[N, C]` and integer targets shaped `[N]` with class IDs from zero through `C - 1`. Pass logits directly to cross-entropy.
- Split data before fitting transforms. Keep random augmentations in training. For varying lengths, collate padded batches and propagate masks through attention and loss as needed.
- Set seeds before creating the model and loaders. Record library versions, device and randomness settings. Do not promise identical results across different runtimes.
- Choose an available device, move the model before constructing its optimizer and transfer each batch once. Keep a CPU path available.

## Check one step before scaling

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

For actual validation, use the held-out development loader with evaluation mode and gradients disabled. Weight batch means by the correct denominator. Compute non-additive metrics such as macro F1 from aligned predictions and labels. Restore training mode before the next training step.

## Preserve a reproducible result

For inference save the model state dictionary, architecture settings, feature transforms and label map. For resumption also retain optimizer, scheduler, precision scaler when used, training position and random states. Save the selected checkpoint at selection time. Reload trusted artifacts in a fresh instance and compare outputs on a fixed batch within the agreed tolerance.

Profile first. Test one optimization at a time, such as loader workers, mixed precision on supported hardware or activation checkpointing. Measure warm and cold execution separately, verify numerical behavior, and report peak memory and throughput alongside quality. Report executed checks separately from suggested checks.
