import random

first = [
    "Crazy", "Funny", "Lazy",
    "Brave", "Lucky", "Mad"
]

last = [
    "Tiger", "Banana", "Monkey",
    "Dragon", "Robot", "Donkey"
]

random.shuffle(first)
random.shuffle(last)

print("Silly name: ", first[0], last[0])