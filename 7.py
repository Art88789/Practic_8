text = input()
h = text.split()
k = []
minn = len(h[0])
for i in h:
    if len(i) < minn:
        minn=len(i)
print(minn)
