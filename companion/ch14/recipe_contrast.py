# Learn a projection that aligns two paired synthetic feature spaces.
import torch
from torch.nn.functional import cross_entropy, normalize

torch.manual_seed(25)
torch.set_num_threads(1)
u = normalize(torch.randn(96, 8))
rotation, _ = torch.linalg.qr(torch.randn(8, 8))
v = normalize(u @ rotation + .03*torch.randn_like(u))
project = torch.nn.Linear(8, 8, bias=False)
opt = torch.optim.Adam(project.parameters(), lr=.05)
target = torch.arange(64)
for _ in range(80):
    opt.zero_grad()
    z = normalize(project(u[:64])) @ v[:64].T / .08
    obj = (cross_entropy(z, target) + cross_entropy(z.T, target))/2
    obj.backward()
    opt.step()
with torch.inference_mode():
    scores = normalize(project(u[64:])) @ v[64:].T
    rank1 = (scores.argmax(1) == torch.arange(32)).float().mean()
print(rank1.item())
assert rank1.item() > .8
