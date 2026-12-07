n = int(input("enter a last number for square: "))
a = 1
count = 0
for i in range(a, n + 1):
    sq = i ** 2
    count = count + sq
print("the total after all is :", count)