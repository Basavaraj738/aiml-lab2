p_spam, p_ham = 0.4, 0.6
spam = {"offer": 0.7, "winner": 0.8, "free": 0.6, "meeting": 0.1}
ham = {"offer": 0.1, "winner": 0.05, "free": 0.1, "meeting": 0.6}
email = ["free", "winner", "offer"]
s, h = p_spam, p_ham
for word in email:
    s *= spam.get(word, 0.2)
    h *= ham.get(word, 0.2)
p = s / (s + h)
print(f"P(Spam | Email) = {p:.4f}")
print("Classification:", "SPAM" if p > 0.5 else "NOT SPAM")
