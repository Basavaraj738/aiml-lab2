import numpy as np
X = np.array([
    [.9, .85, .9, .8],
    [.4, .35, .5, .4],
    [.8, .75, .8, .7],
    [.3, .4, .3, .35]
])
y = np.array([[1], [0], [1], [0]])
np.random.seed(1)
W1 = np.random.randn(4, 3)
W2 = np.random.randn(3, 1)
sig = lambda z: 1 / (1 + np.exp(-z))
for epoch in range(2000):
    h = sig(X @ W1)
    out = sig(h @ W2)
    d = (y-out) * out * (1-out)
    dh = (d @ W2.T) * h * (1-h)
    W2 += .5 * (h.T @ d)
    W1 += .5 * (X.T @ dh)
out = sig(sig(X @ W1) @ W2)
pred = (out > .5).astype(int)
print(f"Final Training Error (MAE): {np.abs(y-out).mean():.4f}")
print(f"Training Accuracy: {(pred == y).mean()*100:.1f}%")
print("Predictions:", pred.ravel())
