text = input()
max_probel = 0
probel = 0

for s in text:
    if s == ' ':
        probel = probel + 1
        if probel > max_probel:
            max_probel = probel
    else:
        probel = 0

print(max_probel)
