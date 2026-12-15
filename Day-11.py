
n = int(input("Enter a number: "))

for num2 in range(1,n+1):

    print(num2**3)
    
for i in range(90,111,1):
    print(i)

for num in range(11,21,1):
    print(num*2)

n2=int(input("Enter a number: "))
total=0
for num3 in range(1,n2+1):
    total+=num3
print("Sum:",total)

#Factorial number
a=int(input("Enter a number: "))
factorial=1
for num4 in range(1,a+1):
    factorial*=num4
print("Factorial:", factorial)


#list numbers

numbers=[1,2,3,4,5]
for num in numbers:
    print(num, end=" ")


#Even numbers
total=0
for num in range(2,51,2):
    total+=num
print("Sum of even numbers:",total)

#Odd Numbers
total=0
for num in range(1,51,2):
    total+=num
print("Sum of odd numbers:",total)

#multiplication table of an user entered number
num=int(input("Enter a number: "))
for i in range(1,11):
    print(num,"x",i,"=",num*i)

#To find the average of numbers from 1 to 100
total=0
for num in range(1,101):
    total+=num
average=total/100
print("Average:",average)

#To find the sum of numbers divisible by 5 between 1 to 100
total=0
for num in range(5,101,5):
    total+=num
print("Sum:",total)
