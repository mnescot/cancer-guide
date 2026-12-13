# Zero-shot classification: compare an image embedding with text prompts.
import numpy as np

rng = np.random.default_rng(14)


def unit(vectors):
    return vectors / np.linalg.norm(vectors, axis=-1, keepdims=True)


# Stand-ins for two trained encoders that share a 16-dimensional space.
# Each class has a direction; a text prompt lands near it, an image nearby.
labels = ["adenocarcinoma", "squamous cell carcinoma", "benign lung"]
direction = unit(rng.normal(size=(3, 16)))
prompts = unit(direction + 0.05 * rng.normal(size=(3, 16)))
truth = rng.integers(0, 3, size=300)
images = unit(direction[truth] + 0.25 * rng.normal(size=(300, 16)))


def softmax(logits):
    shifted = logits - logits.max(axis=-1, keepdims=True)
    weights = np.exp(shifted)
    return weights / weights.sum(axis=-1, keepdims=True)


def zero_shot(image_vectors, prompt_vectors, temperature=0.05):
    """Probability of each prompt, among these prompts only."""
    return softmax(image_vectors @ prompt_vectors.T / temperature)


prob = zero_shot(images, prompts)
accuracy = (prob.argmax(axis=1) == truth).mean()
print(f"zero-shot accuracy on 300 synthetic images: {accuracy:.3f}")
assert accuracy > 0.9

# The "probability" depends on the candidate list. Add a fourth prompt that
# sits between the first two classes and watch one image's scores move.
extra = unit(direction[0] + direction[1] + 0.05 * rng.normal(size=16))
wider = zero_shot(images, np.vstack([prompts, extra]))
i = int(wider[:, 3].argmax())                  # the image most affected
print("three prompts:", prob[i].round(3))
print("four prompts: ", wider[i].round(3))
assert wider[i, :3].sum() < 1 and np.isclose(prob[i].sum(), 1)

# A threshold on similarity gives the model a way to say "none of these".
out_of_scope = unit(rng.normal(size=(300, 16)))       # unrelated images
best_in = (images @ prompts.T).max(axis=1)
best_out = (out_of_scope @ prompts.T).max(axis=1)
print(f"median best similarity: in scope {np.median(best_in):.2f}, "
      f"out of scope {np.median(best_out):.2f}")
confident = zero_shot(out_of_scope, prompts).max(axis=1) > 0.9
print(f"out-of-scope images given >0.9 to some label: {confident.mean():.2f}")
