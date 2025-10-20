n = int(input())
mn = 9
mx = 0
while n > 0:
    if n % 10 > mx:
        mx = n % 10
    if n % 10 < mn:
        mn = n % 10
    n //= 10
print('max', mx)
print('min', mn)