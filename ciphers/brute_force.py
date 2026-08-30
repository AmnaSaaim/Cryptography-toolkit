from caeser import decrypt


COMMON_WORDS = [
    "the", "is", "and", "to", "of",
    "in", "a", "that", "hello", "you"
]


def score_text(text):
    score = 0

    words = text.lower().split()

    for word in words:
        if word in COMMON_WORDS:
            score += 1

    return score


def brute_force(ciphertext):
    results = []

    for shift in range(26):
        decrypted = decrypt(ciphertext, shift)
        score = score_text(decrypted)

        results.append((score, shift, decrypted))

    results.sort(reverse=True)

    print("\nPossible plaintexts:")
    print("-" * 50)

    for score, shift, decrypted in results:
        print(f"Shift {shift:2} | Score {score} | {decrypted}")


message = input("Enter encrypted message: ")

brute_force(message)