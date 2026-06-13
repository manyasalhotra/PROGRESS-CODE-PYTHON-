#average of two numbers taken by user
a = int(input("enter a number: "))
b = int(input("enter a number: "))

print("average of two numbers:  ",(a+b)//2)


#sum of two numbers taken from the user
a = int(input("enter the first number: "))    #typecasting the input to integer
b = int(input("enter the second number: "))

print("number a is:",a)
print("number b is:",b)

print("the sum of a and b is: ", a+b)


#WAP to calculate the square of a number
a = int(input("enter a number: "))
print(a)

print("square of a is :  ", a**2)


#wap to store 7 fruits in a list entered by the user
fruits = []
f1 = input("enter fruits name:  ")
fruits.append(f1)
f2 = input("enter fruits name:  ")
fruits.append(f2)
f3 = input("enter fruits name:  ")
fruits.append(f3)
f4 = input("enter fruits name:  ")
fruits.append(f4)
f5 = input("enter fruits name:  ")
fruits.append(f5)
f6 = input("enter fruits name:  ")
fruits.append(f6)
f7 = input("enter fruits name:  ")
fruits.append(f7)

print(fruits)

#wap to accept the marks of 6 students and display them in sorted manner
marks = []

f1 = int(input("enter marks here:  "))
marks.append(f1)
f2 = int(input("enter marks here:  "))
marks.append(f2)
f3 = int(input("enter marks here:  "))
marks.append(f3)
f4 = int(input("enter marks here:  "))
marks.append(f4)
f5 = int(input("enter marks here:  "))
marks.append(f5)
f6 = int(input("enter marks here:  "))
marks.append(f6)


marks.sort()
print(marks)
 
#tuple>>>>>>
#WAP to sum a list with 4 numbers
l = [2,1,5]
print(sum(l))

#WAP to program to count the numbers in zero in the tuple
a= (7,0,8,0,0,9)
no = a.count(0)
print(no)

#>>>> class : it is a blueprint or design

# class Student:     #student is class
#     name = "manya"

# #>>>>> object: it is the real thing created from the class

# s1 = Student()   #s1 is the object
# print(s1.name)


#>>>> constructor: constructor runs automatically when an object is created
#__init__
class Student:
    def __init__(self):
        print("constructor called")
s1 = Student()


#>>>self:used to access the variables of current object
class Student:
    def __init__(self,name):
        self.name = name
s1 = Student("Manya")
print(s1.name)


#>>encapsulation:wrapping data and functions together inside one class
class Bank:
    def __init__(self):
        self.balance = 5000
    def show_balance(self):
        print(self.balance)  
b1 = Bank()
b1.show_balance()  


#>>>inheritance: one class can use the properties and functions of another class.
class Animal:
    def sound(self):
        print("animals make sound")
class dog(Animal):   
    pass
d1= dog()
d1.sound()     

#>>polymorphism: one thing behaves differently in different situations
class bird:
    def sound(self):
        print("bird sound")
class dog:
    def sound(self):
        print("bark")
b1 = bird()
d1 = dog()

b1.sound()
d1.sound()

#>>>abstraction: shows only imp details and hiding extra deatils
from abc import ABC , abstractmethod

class Animal(ABC):
    def sound(self):
        pass
class dog(Animal):
    def sound(self):
        print("dog barks")
d1 = dog()
d1.sound()  


array = []
print(array)

# inital values 
array_1 = [1, 2, 3, 4, 5]
print(array_1)

# using list comprehension to create an array of squares of numbers from 1 to 5
array_2 = [x*2 for x in range(1, 6)]
print(array_2)

# using range to create an array of numbers from 1 to 10
array_3 = list(range(1, 11))
print(array_3)

# for repeatation of values
array_4 = [0] * 5
print(array_4)


print(array_3[0])  # accessing the first element
print(array_3[4])  # accessing the fifth element
print(array_3[-1]) # accessing the last element

print(array_3[-3::2])  # accessing the first five elements with a step of 2



#>>>for loop and while loop

# Given a number n, print the multiplication table from 1 to 10 for n in a single line, separated by spaces.
n = int(input())
for i in range(1,11):
  print(n*i, end=" ") 

# You are given a String S, you need to print its characters at even indices(index starts at 0).
def utility(s):
    #code here
    for i in range(0,len(s),2):
        print(s[i], end="")


# Given a number x, the task is to print the numbers from x to 0 in decreasing order in a single line.
def printInDecreasing(x):
    while (x >= 0):
        print(x,end=" ")
        x -= 1


# Given a positive integer x, the task is to print the numbers from 1 to x in the order as 12, 22, 32, 42, 52, ... (in increasing order)
def printIncreasingPower(x):
    i = 1
    while(i*i<=x):
        print (i*i , end = " ")
        i=i+1


# You have to take an interger input a, and then use the if statement to print "Big" (without quotes) if the given number is greater than 100, and use the else statement to print "Small" (without quotes) when the number is smaller than or equal to 100.
a = int(input())
if(a>100):
    print("Big")
else:
    print("Small")


# Given three numbers a, b and c. Find the greatest number among them
a = int(input())
b = int(input())
c = int(input())

if a > b and a > c:
    print(a)

elif b > a and b > c:
    print(b)

else:
    print(c)



# Given an integer year. Print "True" (without quotes) if it can represent a leap year, otherwise print "False" (without quotes).
year = int(input())

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("True")
else:
    print("False")
