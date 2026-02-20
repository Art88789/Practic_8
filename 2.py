text = input()
max_podryd = 0
podryd = 1
for i in range(1, len(text)):
    if text[i] == text[i-1]:
        podryd = podryd + 1
        if podryd > max_podryd:
            max_podryd = podryd
    else:
        podryd = 1
if len(text) == 1:
    max_podryd = 1
print(max_podryd)
