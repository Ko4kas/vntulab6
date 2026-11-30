first_numbers = set(map(int, input().split()))
second_numbers = set(map(int, input().split()))

print(len(first_numbers & second_numbers))