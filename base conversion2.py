a, b = map(int, input().split())

digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

result = ""

while a > 0:
    result = digits[a % b] + result
    a //= b

print(result)