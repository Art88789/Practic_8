s = input().split()
for i in range(1, len(s)):
    if s[i-1][-1].lower() != s[i][0].lower():
        if i % 2 == 1:
            print("Петя")
        else:
            print("Вася")
        break
else:
    if len(s) % 2 == 1:
        print("Петя")
    else:
        print("Вася")
