secret = input()
print("\n" * 25)
attempts = 10
for _ in range(attempts):
    guess = input()
    if len(guess) != 4:
        print("Введите четырехзначное число")
        continue
    bulls = 0
    cows = 0

    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1

    for i in range(4):
        if guess[i] in secret and guess[i] != secret[i]:
            cows += 1
    print(f"Быков: {bulls} Коров: {cows}")

    if bulls == 4:
        print("Победа!")
        break
else:
    print("Проигрыш!")
