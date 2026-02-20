a = input()
b = input()
c = input()
k = []
for i in a:
    for i1 in b:
        for i2 in c:
            if (i != i1 and i != i2):
                k.append(i)
            elif (i1 != i and i1 != i2):
                k.append(i1)
            elif (i2 != i and i2 != i1):
                k.append(i2)
print(k)
