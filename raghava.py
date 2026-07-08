print("natural numbers and sum")
print("-----------------------")
n=int(input("enter the values of n:"))
total=0
print("\n natural numbers are:")
for i in range(1,n+1):
    print(i,end="")
    total=total+1
    print("\n")
    print("number of terms:",n)
    print("first number:",i)
    print("last number:",n)
    print("sum of numbers:",total)
    average=total/n
    print("average:",average)