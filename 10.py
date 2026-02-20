text = input()
s = text.lower().split()
if s:
    s1 = s[0]
    t = [s for s in s[1:] if s != s1 and len(s) == len(set(s))]
    print(t)
