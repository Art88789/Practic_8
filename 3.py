text = input("Введите текст: ")
b = []
for s in text:
    if s.isalpha():
        s_lower = s.lower() 
        if s_lower not in b:
            b.append(s_lower)
print(len(b))
