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



#CONDITIONAL STATEMENTS
#=====IF ELSE AND ELIF ------
##to check whether adult or not
# IF ELIF ELSE LADDER
a = int(input("enter age : "))

if(a>=18):
    print("Adult")

elif(a<=0):
    print("invalid age")

else:
    print("teenager")  

print("end of program")



#MULTIPLE IF STATEMENTS
a = int(input("enter age : "))

if(a%2==0):
    print("a is even")


if(a>=18):
    print("Adult")

elif(a<=0):
    print("invalid age")

else:
    print("teenager")  

print("end of program")



#-------------FUNCTIONS----------------
# def func1(): #FUNCTION DEFINATION
#     print("hello")
# func1()  #FUNCTION CALL
# func1()    

#FIND THE AVERAGE OF 3 NUMBERS USING FUNCTIONS

#FUNCTION DEFINATION
def avg():
    a = int(input("enter a number =  "))
    b = int(input("enter a number =  "))
    c = int(input("enter a number =  "))

    average = (a+b+c)/3
    print(average)
avg()

#WAP TO GREET A USER WITH GOOD DAY USING FUNCTIONS
def goodDay():
    print("GOOD DAY")
goodDay()    

 

#FUNCTION WITH ARGUMENTS
def goodDAY(name, ending):
    print("GOOD DAY, " + name)
    print(ending)

goodDAY("manya", "Thankyou")
goodDAY("manyaa", "thanks") 

# #FUNCTION WITH ARGUMENT(RETURN VALUE)
def greet(name):
    gr = "hello" +name
    return gr
a = greet("manya")
print(a)

#DEAFULT PARAMETER VALUE
def greet(name = "stranger"):
    print("hello" +name)
greet()
greet("manya")


#----------RECURSION-----------

#factorial using recursion
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n*factorial(n-1)

n = int(input("enter a number =  "))
print(factorial(n))


#----------------------FUCNTIONS AND RECURSIONS PROBLEMS-------------------

# #1>>>>>WAP USING FUNCTIONS TO FIND GREATEST OF THREE NUMBERS.
def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>b and c>a):
        return c

a = int(input("enter a: "))
b = int(input("enter b: "))
c = int(input("enter c: "))

print(greatest(a,b,c))

#2>>>>>WAP USING FUNCTION TO CONVERT CELSIUS TO FAHRENHEIT
def convert(celsius):
    return (celsius*9/5)+32

celsius = int(input("enter value =  "))
print("fahrenheit is ",convert(celsius))


#3>>>HOW DO YOU PRREVENT A PYTHON PRINT() FUNCTION TO PRINT A NEW LINE AT THE END.
print("a")
print("b", end="")   #end prevents a new line
print("c", end="")

#4>>>WRITE A RECURSIVE FUNCTION TO CALCULATE THE SUM OF FIRST n NATURAL NUMBERS
def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n
print(sum(4))

#5>>>> WRITE A PYTHON FUCNTION TO PRINT FIRST n LINES OF THE PATTERN
# ***
# **
# *
def pattern(n):
    if(n==0):
        return
    print("*"*n)
    pattern(n-1)
pattern(3)

#6>>>>>> WRITE a PYTHON FUNCTION WHICH CONVERTS INCHES TO CMS.
def inc_cm(inches):
    return inches*2.54
inches = int(input("enter the value in inches =  "))
print(inc_cm(inches))


#7>>>>>>> WRITE A PYTHON FUNCTION TO REMOVE A GIVEN WORD FROM A LIST And STRIP IT AT THE SAME TIME.
def rem(l, word):
    n=[]
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n        

l = ["harry", "rohan", "shubham", "an"]

print(rem(l,"an"))

#8>>>>>>WRITE A PYTHON FUNCTION TO PRINT MULTIPLICATION TABLE OF A GIVEN NUMBERR.
def table(n):
    for i in range(1,11):
        print(f"{n} X {i}  = {n*i}")
table(5)       



#---------------------FILE IO-----------------------------
# reading a file
f = open("file.txt", "r" )
data = f.read()
print(data)
f.close()

# writing a file
st = "hello how are you? have a good day!!"

f = open("myfile.txt", "w")
f.write(st)
f.close()

# more method to read a file(readline())
f = open("file.txt")
lines = f.readlines() #lines returns the lines in a list
print(lines)
f.close

# example of readline()
f = open("file.txt")

line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)
line3 = f.readline()
print(line3)

f.close()

#printing lines using while loop
f = open("file.txt")
line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()
f.close()    


#with statement
with open("file.txt") as f:
    print(f.read())
