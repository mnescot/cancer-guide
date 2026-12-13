# Train a small convolutional segmenter on noisy circles.
import torch
from torch import nn

torch.manual_seed(55)
torch.set_num_threads(1)
x, y = torch.meshgrid(torch.arange(24), torch.arange(24),
                      indexing="xy")
cx, cy = torch.randint(6, 18, (2, 96, 1, 1))
mask = ((x-cx)**2 + (y-cy)**2 < 25).float()[:, None]
scan = mask + .55 * torch.randn_like(mask)
net = nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(),
                    nn.Conv2d(8, 1, 3, padding=1))
opt = torch.optim.Adam(net.parameters(), lr=.04)
for _ in range(45):
    opt.zero_grad()
    loss = nn.BCEWithLogitsLoss()(net(scan[:80]), mask[:80])
    loss.backward()
    opt.step()
with torch.inference_mode():
    pred = net.eval()(scan[80:]) > 0
    ref = mask[80:].bool()
    score = 2*(pred & ref).sum() / (pred.sum() + ref.sum())
print(round(score.item(), 3))
assert score > .75
