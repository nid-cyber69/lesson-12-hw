a=int(input("enter a number:"))

if a<100:
    print("sorry your number is too big")
else:
    print("okay here we go!")

print("your number times 100 is:")
while a>=100:
    a*100
    print(a)

print("your number divided by 50 is:")
while a>100:
    a/50
    print(a)

if a< 0:
    a = -a

if a == 0:
    count = 1
else:
    count = 0
    while a > 0:
        a = a// 10   
        count += 1

print("The number of digits is:", count)


