text = input()
k = []
for i in text:
    for s in text:
        if s == i:
            k.append(i)
    if len(k) == 3:
        print(k[0])
