minus = False
a0 = 0
while True:
    num = int(input())
    if num == 999:
        break
    if num < 0:
        a0 += 1
    if num == 0:
        minus = True
print("отриц числ =", a0)
if minus == True:
    print("был 0")
else:
    print("не было 0")