text = input()
s = text.split()
for i in range(len(s)):
    for j in range(i+1, len(s)):
        if s[i] == s[j]:
            print(s[i])
