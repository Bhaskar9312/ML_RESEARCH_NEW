# Remaining limitations
1. Single GPU (laptop RTX 2050, 4 GB) and a single architecture (VGG-16-style); results may not transfer. Need other GPUs (e.g. A100/RTX 40xx, different L2 sizes) and ResNet/MobileNet-style networks.
2. Tiny ImageNet subset at 64x64; absolute accuracies are not comparable to full ImageNet. Need full dataset / higher resolution.
3. L2 hit/miss counters need Nsight Compute with counter permission (admin on Windows); if unavailable the working-set rule is only a heuristic. Nsight Compute replays kernels, so it measures one cold-ish forward pass, not steady-state serving.
4. NVML power is whole-GPU, ~100 ms update, and on laptops may be unsupported or averaged; per-process energy needs an external power meter.
5. Only 3 seeds; std from 3 samples is a rough estimate. Use >=5 seeds and significance tests for firm claims.
6. Budget selection was done on the validation split of a small training subset; sweep is coarse (4 values) and a pruning-ratio sweep (e.g. 10/20/30/40%) is not included.
7. Pruned latency is bounded by memory-bound early layers and kernel-launch overhead at small batch; structured pruning of the late (small-feature-map) layers cannot speed those up much.
