questions = [
    {"q": "What keyword starts a function in Python? ", "ans": "def"},
    {"q": "Which loop runs while a condition is true? ", "ans": "while"},
    {"q": "What data type stores key-value pairs? ", "ans": "dict"},
]

score = 0
for item in questions:
    guess = input(item["q"]).strip().lower()
    if guess == item["ans"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong — answer: {item['ans']}")

print(f"\nFinal Score: {score}/{len(questions)}")