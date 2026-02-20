text = input()
s = text.split()
for i in range(len(s)):
    for j in range(i + 1, len(s)):
        if len(s[i]) > len(s[j]):
            t = s[i]
            s[i] = s[j]
            s[j] = t
for s1 in s:
    print(s1)
