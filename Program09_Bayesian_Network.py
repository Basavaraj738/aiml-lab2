from itertools import product
priors = [0.7, 0.6, 0.65, 0.8]
CPT = {
    x: 0.1 + 0.2 * sum(x)
    for x in product([0, 1], repeat=4)
}
evidence = (1, 0, 1, 1)
p_pass = CPT[evidence]
p_fail = 1 - p_pass
print("Evidence (Attendance, Study, Previous, Assignment):")
print(evidence)
print(f"P(Pass | Evidence) = {p_pass:.2f}")
print(f"P(Fail | Evidence) = {p_fail:.2f}")
print("Prediction:", "Pass" if p_pass >= 0.5 else "Fail")
