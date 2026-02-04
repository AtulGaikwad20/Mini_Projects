words = [
    "stressed", "desserts",
    "evil", "olive",
    "diaper", "paid",
    "live", "god", "dog"
]

print("Palingram pairs found:\n")

for word in words:
    reversed_word = word[::-1]

    for i in range(1, len(word)):
        part1 = reversed_word[:i]
        part2 = reversed_word[i:]

        if part1 in words and part2 in words:
            print(word, "+", part1)
