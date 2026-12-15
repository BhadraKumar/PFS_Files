text = "my name is Bhadra Kumar A"
print("Original:", text)
print("upper():", text.upper())
print("lower():", text.lower())
print("capitalize():", text.capitalize())
print("title():", text.title())
print("swapcase():", text.swapcase())
print("find('Bhadra'):", text.find("Bhadra"))
print("rfind('a'):", text.rfind("a"))
print("count('a'):", text.count("a"))
print("replace():", text.replace("Bhadra Kumar A", "Bhadra"))
print("startswith('my'):", text.startswith("my"))
print("endswith('A'):", text.endswith("A"))

words = text.split()
x=input()
print("split():", words)
print(x.split(','))
print("join() with '-':", "-".join(words))
print("partition('is'):", text.partition("is"))



text= "   my name is Bhadra Kumar A   "
print("strip():", repr(text.strip()))
a="   hello   "
b=a.lstrip()
c=a.rstrip()
d=a.strip()  
print("removeprefix():", text.removeprefix("my name is "))
print("removesuffix():", text.removesuffix(" A"))
print("center(35, '*'):", text.center(35, "*"))
print("ljust(30, '.'):", text.ljust(30, "."))
print("rjust(30, '.'):", text.rjust(30, "."))


name_part = "Bhadra"
print("'Bhadra'.isalpha():", name_part.isalpha())
print("'Bhadra Kumar A'.istitle():", "Bhadra Kumar A".istitle())
print("text.islower():", text.islower())
print("text.isupper():", text.isupper())
print("text.isspace():", text.isspace())



text = "my name is Bhadra Kumar A"
print(text.count("a"))
print(text.replace("m","M"))
print(text.finf("i"))
print("Original:", text)
print("len():", len(text))
print("min() with spaces:", repr(min(text)))
print("min() without spaces:", min(text.replace(" ", "")))
print("max():", max(text))



text="Bhadra Kumar"
chars=list(text)
chars.sort()
sorted_text="".join(chars)

print(sorted_text) 





a="Bhadra"
b=sorted(a)
print(b)
c=''
for i in b:
    c=c+i
print(c)






#1
s=input("Enter a string: ")
print(s.isalpha())
#2
s=input("Enter a string: ")
print(s.isdigit())
#3
s=input("Enter a string: ")
print(s.isalnum())
#4
s=input("Enter a string: ")
print(s.isspace())
#5
s=" Python Programming "
print(s.strip())
#6
s="Data Analytics"
print(s.lstrip())
#7
s="Python Programming "
print(s.rstrip())
#8
s=input()
print(s.lower())
