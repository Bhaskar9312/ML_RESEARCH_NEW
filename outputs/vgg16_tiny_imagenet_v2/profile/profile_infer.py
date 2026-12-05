import sys, torch
path, bs, size = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
torch.manual_seed(0); torch.backends.cudnn.benchmark = False
m = torch.jit.load(path, map_location='cuda').eval(); x = torch.randn(bs, 3, size, size, device='cuda')
with torch.inference_mode():
    for _ in range(5): m(x)
    torch.cuda.synchronize(); torch.cuda.profiler.start(); m(x); torch.cuda.synchronize(); torch.cuda.profiler.stop()
