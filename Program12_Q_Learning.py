import numpy as np
rng = np.random.default_rng(42)
# Start = 0, Obstacle = 4, Goal = 8
Q = np.zeros((9, 4))
actions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def move(s, a):
    r, c = divmod(s, 3)
    dr, dc = actions[a]
    r, c = r+dr, c+dc
    if not (0 <= r < 3 and 0 <= c < 3) or 3*r+c == 4:
        return s, -5
    n = 3*r+c
    return n, 10 if n == 8 else -1

for _ in range(1000):
    s = 0
    for step in range(100):
        a = rng.integers(4) if rng.random() < .2 else Q[s].argmax()
        n, r = move(s, a)
        target = r if n == 8 else r + .9*Q[n].max()
        Q[s, a] += .5 * (target-Q[s, a])
        s = n
        if s == 8:
            break
print("Q-table (U,D,L,R):\n", Q.round(2))
s, path = 0, [0]
for _ in range(9):
    s, _ = move(s, Q[s].argmax())
    path.append(s)
    if s == 8:
        break
print("Learned Optimal Path:", path)
assert s == 8 and 4 not in path and len(path) == 5
