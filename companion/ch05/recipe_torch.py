# Train a neural classifier on a new synthetic signal with independent rows.
import torch
from torch import nn

torch.manual_seed(23)
torch.set_num_threads(1)
features = torch.randn(512, 4)
labels = (features[:, 0] * features[:, 1] > 0).float()
net = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 1))
opt = torch.optim.Adam(net.parameters(), lr=.03)
criterion = nn.BCEWithLogitsLoss()
net.train()
for epoch in range(100):
    opt.zero_grad(set_to_none=True)
    logits = net(features[:400]).squeeze(-1)
    loss = criterion(logits, labels[:400])
    loss.backward()
    opt.step()
net.eval()
with torch.inference_mode():
    prob = net(features[400:]).squeeze(-1).sigmoid()
    acc = (prob.ge(.5) == labels[400:]).float().mean()
print(round(acc.item(), 3))
assert prob.shape == (112,) and acc.item() > .75
