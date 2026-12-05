# Findings (auto-generated from this run)

- Test set: WARNING: official val/ unavailable (Missing Tiny ImageNet validation images or val_annotations.txt.); test == validation split (optimistic). Selected cache budget: 1 MB (chosen on validation data; detected L2 = 1.00 MB).
- baseline: test top-1 75.59 +/- 2.29 % over 3 seed(s).
- cache_aware_pruned: test top-1 78.91 +/- 2.51 % over 3 seed(s).
- conventional_pruned: test top-1 77.09 +/- 1.54 % over 3 seed(s).
- Cache-aware vs conventional accuracy difference: +1.82 pts (within seed std 2.51).
- Parameters: baseline 15,088,392; conventional 9,714,536 (35.6% fewer); cache-aware 6,395,368 (57.6% fewer). MACs: conventional -36.3%, cache-aware -38.3%.
- Latency (bs32 fp32, CUDA events): conventional 26.32 ms vs baseline 35.60 ms (-26.1% -> FASTER).
- Latency (bs32 fp32, CUDA events): cache-aware 27.04 ms vs baseline 35.60 ms (-24.1% -> FASTER).
- Cache-aware vs conventional latency: +2.7%.
- Isolated peak allocated GPU memory (bs32): baseline 172 MB, conventional 127 MB, cache-aware 135 MB (parameters: 58/37/25 MB; early-layer activations dominate runtime memory, so parameter pruning alone saves little).
- Energy: UNAVAILABLE (unavailable: pynvml not installed (pip install nvidia-ml-py)). No energy savings are claimed.
- L2 counters: UNAVAILABLE (unavailable: Nsight Compute (ncu) not found or no CUDA). The working-set rule remains an unvalidated heuristic.
