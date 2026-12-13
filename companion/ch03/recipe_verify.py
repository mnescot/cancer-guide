# Test the loss boundary independently of optimization.
import math

pair = torch.tensor([0., 1.])
binary = nn.BCEWithLogitsLoss(reduction="none")
base = binary(torch.zeros(2), pair)
assert torch.allclose(base, torch.full_like(pair, math.log(2)))
changed = binary(torch.tensor([0., 10.]), pair)
assert changed[0] == base[0] and changed[1] < .00005
assert binary(torch.tensor([10.]), pair[1:]).shape == (1,)
