hint = input()
word = input()
print("\n" * 25)
hidden = "*" * len(word)
attempts = 10
print(hint)
print(hidden)
while attempts > 0:
    choice = input("Буква или слово (0 - буква, 1 - слово)?")
    if choice == "0":
        letter = input()
        new_hidden = ""
        for i in range(len(word)):
            if word[i] == letter:
                new_hidden += letter
            else:
                new_hidden += hidden[i]
        hidden = new_hidden
        print(hidden)

        if hidden == word:
            print("Победа!")
            break

        attempts -= 1
    elif choice == "1": 
        guess = input()
        if guess == word:
            print("Победа!")
        else:
            print("Проигрыш!")
        break

else:
    print("Проигрыш!")
