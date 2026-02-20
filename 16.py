s = input()
while "()" in s:
    s = s.replace("()", "")
if "(" in s or ")" in s:
    print("Неправильно")
else:
    print("Правильно")
