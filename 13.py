count = 0
while True:
    ticket = input()
    count += 1
    if len(ticket) % 2 == 0:
        half = len(ticket) // 2
        first = ticket[:half]
        second = ticket[half:]
        if sum(map(int, first)) == sum(map(int, second)):
            print(count)
            break
