# Train mean-pooling and attention-pooling classifiers on synthetic bags.
import torch
from sklearn.metrics import roc_auc_score
from torch import nn

torch.manual_seed(12)
torch.set_num_threads(1)
N_BAGS, MAX_TILES, DIM = 400, 60, 8

# Each bag is one slide: 20 to 60 tile embeddings, padded to MAX_TILES.
lengths = torch.randint(20, MAX_TILES + 1, (N_BAGS,))
mask = torch.arange(MAX_TILES)[None, :] < lengths[:, None]   # real tiles
tiles = torch.randn(N_BAGS, MAX_TILES, DIM)                  # benign tissue
label = (torch.arange(N_BAGS) % 2).float()                   # slide label
tumor = torch.zeros(N_BAGS, MAX_TILES, dtype=torch.bool)
for b in torch.nonzero(label).flatten():                     # 1-3 tumor tiles
    where = torch.randperm(int(lengths[b]))[:torch.randint(1, 4, (1,))]
    tumor[b, where] = True
tiles[tumor] += torch.tensor([3.0, 3.0] + [0.0] * (DIM - 2))
train, test = slice(0, 300), slice(300, N_BAGS)


class MeanPool(nn.Module):
    def __init__(self):
        super().__init__()
        self.head = nn.Linear(DIM, 1)

    def forward(self, h, m):
        weights = m / m.sum(1, keepdim=True)                 # equal shares
        return self.head((weights[..., None] * h).sum(1))[:, 0], weights


class AttentionPool(nn.Module):
    def __init__(self, hidden=16):
        super().__init__()
        self.V = nn.Linear(DIM, hidden)
        self.w = nn.Linear(hidden, 1, bias=False)
        self.head = nn.Linear(DIM, 1)

    def forward(self, h, m):
        scores = self.w(torch.tanh(self.V(h)))[..., 0]       # one per tile
        scores = scores.masked_fill(~m, -torch.inf)          # hide padding
        weights = torch.softmax(scores, dim=1)               # sum to 1
        return self.head((weights[..., None] * h).sum(1))[:, 0], weights


def fit(model, steps=300):
    opt = torch.optim.Adam(model.parameters(), lr=0.02)
    for _ in range(steps):
        opt.zero_grad()
        logit, _ = model(tiles[train], mask[train])
        nn.functional.binary_cross_entropy_with_logits(
            logit, label[train]).backward()
        opt.step()
    with torch.inference_mode():
        logit, weights = model(tiles[test], mask[test])
    auc = roc_auc_score(label[test].numpy(), logit.numpy())
    positive = label[test] == 1
    on_tumor = (weights * tumor[test])[positive].sum(1).mean().item()
    return round(float(auc), 2), round(on_tumor, 2)


share = (tumor[test].sum(1) / lengths[test])[label[test] == 1].mean().item()
mean_auc, mean_mass = fit(MeanPool())
attn_auc, attn_mass = fit(AttentionPool())
print(f"tumor tiles are {share:.0%} of a positive bag on average")
print(f"mean pooling:      AUC {mean_auc:.2f}  weight on tumor {mean_mass:.2f}")
print(f"attention pooling: AUC {attn_auc:.2f}  weight on tumor {attn_mass:.2f}")
assert attn_auc > mean_auc + 0.05 and attn_mass > 0.5
