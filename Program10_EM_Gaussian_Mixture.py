import numpy as np
from sklearn.mixture import GaussianMixture
X = np.array([
    [45, 35],
    [50, 40],
    [72, 68],
    [75, 70],
    [92, 90],
    [95, 94]
])
gmm = GaussianMixture(
    n_components=3,
    random_state=42
).fit(X)
order = np.argsort(gmm.means_.mean(axis=1))
names = np.array(["Low", "Medium", "High"])
probs = gmm.predict_proba(X)[:, order]
print("Probability order: Low, Medium, High")
for x, p in zip(X, probs):
    print(x, "->", names[p.argmax()], "|", np.round(p, 2))
