import keyword
name = input()
if name.isidentifier() and not keyword.iskeyword(name):
#keyword.iskeyword(name) - проверяет является ли ключевым словом или нет (for и т.д)
    print("да")
else:
    print("нет")
