def calc(s):
    s = s.replace(" ", "")
    while "(" in s:
        start = s.rfind("(")
        end = s.find(")", start)
        s = s[:start] + str(calc(s[start+1:end])) + s[end+1:]
        
    while "*" in s:
        parts = s.split("*", 1)
        left = parts[0]
        right = parts[1]
        
        i = len(left) - 1
        while i >= 0 and left[i].isdigit():
            i -= 1
        a = int(left[i+1:])
        left = left[:i+1]
        
        i = 0
        while i < len(right) and right[i].isdigit():
            i += 1
        b = int(right[:i])
        right = right[i:]
        s = left + str(a*b) + right
        
    s = s.replace("-", "+-")
    parts = s.split("+")
    total = 0
    for p in parts:
        if p:
            total += int(p)
    return total
print(calc(input()))
