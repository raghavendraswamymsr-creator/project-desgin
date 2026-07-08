print("sum of digits")
print("-------------")
num=int(input("enter a number:"))
original=num
total=0
count=0
print("\n digits entracted:")
while num>0:
    digit=num%10
    print("digit:",digit)
    total=total+digit
    count=count+1
    num=num//10
    print("---------------")
    print("original number:",original)
    print("number of digits:",count)
    print("sum of digits:",total)
    



