#Assignment Operator.
x = 10          # Basic assignment (=)
print("=  :", x)  # 10

x = 10
x += 5          # Add and assign (x = x + 5)
print("+= :", x)  # 15

x = 10
x -= 3          # Subtract and assign (x = x - 3)
print("-= :", x)  # 7

x = 10
x *= 4          # Multiply and assign (x = x * 4)
print("*= :", x)  # 40

x = 10
x /= 4          # Divide and assign (x = x / 4)
print("/= :", x)  # 2.5

x = 10
x %= 3          # Modulus/remainder and assign (x = x % 3)
print("%= :", x)  # 1

x = 10
x //= 3         # Floor division and assign (x = x // 3)
print("//=:", x)  # 3

x = 10
x **= 2         # Exponent/power and assign (x = x ** 2)
print("**=:", x)  # 100





#Membership Operator.
fruits = ["apple", "banana", "cherry"]
print("in (list)     :", "banana" in fruits)        # True
print("not in (list) :", "mango" not in fruits)     # True

# 2. With a String (checks substrings, case-sensitive)
text = "Hello Python"
A = "KUMAR"
print("in (str) :","KUMAR" in A)             #True
print("in (str)      :", "Python" in text)    # True
print("in (str case) :", "python" in text)      # False
print("not in (str)  :", "Java" not in text)     # True

# 3. With a Tuple
numbers = (10, 20, 30)
print("in (tuple)    :", 20 in numbers)    # True
print("not in (tuple):", 50 not in numbers)     # True




#Identy Operators:


# 1. Lists 
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x  # z points to the exact same list object as x
print("x is z      :", x is z)       # True  (same object in memory)
print("x is y      :", x is y)       # False (different objects in memory)
print("x == y      :", x == y)       # True  (values are equal, even if objects differ)
print("x is not y  :", x is not y)   # True  (they are not the same object)



data = None
print("is None     :", data is None)      # True
print("is not None :", data is not None)  # False

# 3. Small Integers & Strings (Python caches/reuses them in memory)
a = 10
b = 10
print("int is      :", a is b)# True  (Python reuses small integers)
s1 = "hello"
s2 = "hello"
print("str is      :", s1 is s2)# True  (Python reuses identical short strings)



#1

x = "python"
print("a" in x)
print("a" not in x)
print(("a" in x) is True)
print(("a" in x) is not True)
print("a" in x and "p" in x)
print("a" in x or "p" in x)
print(not ("a" in x))

#2,3,4
nums=[1,3,5,7,9]
langs=["python","c","c++"]
tup=(5,10,15,20)
print(5 in nums)
print("java" not in langs)
print(10 in tup)


#5,6,7,8
colors=["blue","green","yellow"]
print("red" in colors)
a=10
b=10
print(a is b)
list1=[1,2,3]
list2=list1
print(list1 is list2)

#9,10
num=25
print(num>10 or num<50)
age=30
print(age>=18 and age<60)

