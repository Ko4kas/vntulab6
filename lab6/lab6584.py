numbers = list(map(int, input().split()))
seen = set()
repeated = set()

for number in numbers:
    if number in seen:
        repeated.add(number)
    seen.add(number)

print(*sorted(repeated))