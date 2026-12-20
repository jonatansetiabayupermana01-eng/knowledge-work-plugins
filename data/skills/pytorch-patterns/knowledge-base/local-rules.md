---
name: pytorch-patterns
description: Implement or debug PyTorch modules, tensor shapes, datasets, training loops, evaluation mode and checkpoints. Use for explicit PyTorch work or existing torch code. Leave general tabular baselines to machine-learning and independent performance audits to validate-model.
---

# PyTorch implementation

Start with the user's code, input shapes, objective and execution environment. Limit changes to the failing operation or requested feature.

Adapt [ECC’s PyTorch examples](../references/ecc-pytorch-patterns.md) for modules, loaders, loops or checkpoints to the installed runtime and the rules below.

## Establish the batch contract

- Record axes, dtypes, devices and expected output shape at the input, model and loss. For single-label classification use floating logits shaped `[N, C]` and integer targets shaped `[N]` with class IDs from zero through `C - 1`. Pass logits directly to cross-entropy.
- Split data before fitting transforms. Keep random augmentations in training. For varying lengths, collate padded batches and propagate masks through attention and loss as needed.
- Set seeds before creating the model and loaders. Record library versions, device and randomness settings. Do not promise identical results across different runtimes.
- Choose an available device, move the model before constructing its optimizer and transfer each batch once. Keep a CPU path available.

## Check one step before scaling

Check shape, finite loss and finite gradients for trainable paths. Take one optimizer step and test single-example inference. See the [synthetic CPU check](cpu-step.md).

For actual validation, use the held-out development loader with evaluation mode and gradients disabled. Keep the final partial batch. Weight each batch mean by its loss denominator, even when batch sizes differ. Compute non-additive metrics such as macro F1 from aligned predictions and labels. Restore training mode before the next training step.

## Preserve a reproducible result

For inference save the model state dictionary, architecture settings, feature transforms and label map. For resumption also retain optimizer, scheduler, precision scaler when used, training position and random states. Save the selected checkpoint at selection time. Reload trusted artifacts in a fresh instance and compare outputs on a fixed batch within the agreed tolerance.

Profile first. Test one optimization at a time, such as loader workers, mixed precision on supported hardware or activation checkpointing. Measure warm and cold execution separately, verify numerical behavior, and report peak memory and throughput alongside quality. Report executed checks separately from suggested checks.

## Correction to the upstream validation loop

An unweighted average of batch means gives the wrong per-example loss when the final batch is smaller. The local denominator rule overrides that example. For four losses of 1 followed by one loss of 3, use (4 × 1 + 1 × 3) / 5 = 1.4. Averaging the batch means gives 2.0. For masked or weighted losses use the effective denominator of the criterion.
