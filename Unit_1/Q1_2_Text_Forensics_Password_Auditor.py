# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 1 | Question: 1.2
"""Text forensics report and five-rule password strength checker."""

import re

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
counts = {
    "Uppercase": sum(ch.isupper() for ch in paragraph),
    "Lowercase": sum(ch.islower() for ch in paragraph),
    "Digits": sum(ch.isdigit() for ch in paragraph),
    "Special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
    "Spaces": sum(ch.isspace() for ch in paragraph),
}

palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]

def mask_text(text):
    if "@" in text:
        name, _, domain = text.partition("@")
        return (name[:1] + "*" * max(0, len(name) - 1) + "@" + domain) if name else text
    digits = re.sub(r"\D", "", text)
    if len(digits) >= 4:
        return "*" * (len(digits) - 4) + digits[-4:]
    return text

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password),
]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Character count:", len(paragraph))
for label, value in counts.items():
    print(f"{label}: {value}")
print("Palindrome words:", palindromes or "None")
print("Reversed words:", reversed_words)
print("Masked preview:", mask_text(paragraph))
print("\n--- PASSWORD AUDIT ---")
labels = ["At least 10 characters", "Mixed uppercase/lowercase", "Contains a digit",
          "Contains a symbol", "Contains no spaces"]
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
score = sum(rules)
print(f"Password strength: {score}/5")
