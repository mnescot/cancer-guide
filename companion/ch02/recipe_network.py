# A small neural network learns a pattern that a linear model cannot.
import torch
from torch import nn

torch.manual_seed(5)
torch.set_num_threads(1)
# The event depends on an interaction: risk is high when both features agree.
Xi = rng.normal(size=(3000, 2))
yi = (Xi[:, 0] * Xi[:, 1] > 0).astype(float)
linear = LogisticRegression().fit(Xi[:2000], yi[:2000])
print("logistic regression accuracy:",
      round(linear.score(Xi[2000:], yi[2000:]), 3))

features = torch.tensor(Xi, dtype=torch.float32)
labels = torch.tensor(yi, dtype=torch.float32)
net = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 1))
optimizer = torch.optim.Adam(net.parameters(), lr=0.02)
loss_fn = nn.BCEWithLogitsLoss()             # sigmoid + log loss in one step
for step in range(300):
    optimizer.zero_grad()                    # forget the previous gradients
    logits = net(features[:2000]).squeeze(-1)
    loss = loss_fn(logits, labels[:2000])
    loss.backward()                          # backpropagation
    optimizer.step()                         # one gradient step
net.eval()
with torch.inference_mode():
    predicted = net(features[2000:]).squeeze(-1) > 0
accuracy = (predicted == labels[2000:].bool()).float().mean().item()
print("two-layer network accuracy:  ", round(accuracy, 3))
assert linear.score(Xi[2000:], yi[2000:]) < 0.6 < 0.9 < accuracy
