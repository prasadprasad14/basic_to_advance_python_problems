

#welcome to python
'''
name="prasad"
age=24


print("my name is: ", name)

print("my age is : ", age)

'''

#write a program for addtion of two vairable in the python program
"""
a=10
b=20
c=a+b
print(c)

"""
# operators in python
"""
Arithmetic -,+,*,/
logical !!,||,&& 
Relational >,<,=>,<=,!=,==
assigment +=,-=,

"""
'''

#Arithemtic operation
a=10
b=20
print(a+b)
print(a-b)
print(a*b)
print(a/b)

#Relational operation in python
print(a<b)
print(a>b)
print(a>=b)
print(a<=b)
print(a==b)

#Assigment operator in python a=a+1

d=40
d=d+5  #d+=5
print(d)

#Logical operators in python 

# ! not is reverse like true means it is false
# || or is two conditioin is false means then only gives false otherwise all true
# && AND is two condition are true then only given true otherwise all false 

print((5>13) or(3>8))

print((5>13) and(3>8))

'''

#operator precedence 

#type conversion
"""
ans1=int(5+10.0) #type casting 
ans=5+10.0        #type conversion
print(type(ans))

val =bool(10)
print(ans1,type(ans1))
print(val, type(val))

#converting values into string to integer

val=int("123")

print(type(val))

#converting values into  integer to boolen

val=bool(10)

print(val,type(val))
"""

#input() taking input in the screen in the python

"""
a = input("enter the value for the a: ")
print(a)

myname = input("enter your name :")
print("my name is: ", myname)

"""

#sum of two numbers with the input()
"""
v = int(input("enter the first number :"))
m = int(input("enter the second number: "))
sum= v + m
print(sum)

"""

#print the average of two numbers in python program
"""
v = int(input("enter the first number :"))
m = int(input("enter the second number: "))
average = (v + m)/2
print(average)

"""

#python fundamentals (Assigment 1)

#1. write program that asks the user for their name and age, then print a sentence

"""
name = "prasad"
age =23

print("Hello", name ,"your age ",age,"years old!" )

"""
#2. take two numbers as input from the user and print their sum,difference,product,quotient

"""
a =int(input("enter a number: "))
b =int(input("enter b number: "))

print(a+b)
print(a-b)
print(a*b)
print(a/b)

"""
#3.Ask the user to enter two integers and one float. convet them all to floats and print their average

"""
a =int(input("enter a number: "))
b =float(input("enter b number: "))

print(type(b))
average =(a+b)/2
print(average)

"""

#4.the user enters a string containing a number 45 convert it to integer, folat string 

"""
a =int(input("enter a number: "))

print(a,type(a))
b=float(a)
print(b,type(b))
c =str(b)
print(c,type(c))

"""

#5.evaluate and print the result of the following expression x=10+3*2**2

"""
x=10+3*2**2

print(x)

"""
#6.write a program to swap values of two numbers entered by the user.
"""
a = input("enter value a: ")
b =input("enter the value b: ")
print("before swaped element a and b: ",a,b)
c=a
a=b
b=c
print("after swaped elements b and a : ",a,b)

"""
#7.Ask the user for a temperature in celsius. convert it to folat, then calcuate and print
#temperate in fahrenheit.
"""
cel =int(input("enter the temperature in celsius: "))
b=float(cel)
f =(cel*(9/5))+32
print(f)

"""
#8. take the radius(r) as user input and print the area 

"""
r=int(input("enter the radius :"))
pi=3.14
area =pi*(r*r)
print(area)

"""
#9. Ask the user for: principal p,rate r, time t,covert all to cloat and compute simple interst 

"""
p=int(input("enter the principal: "))
r=int(input("enter the rate: "))
t=int(input("enter the time: "))
simpleinterst=(p*r*t)/100
print(simpleinterst)

"""
#10. Take a decimal number as input like 45,78 and output its integer part -45 ,fractioanl part - -78

a =int(input("enter the first number: "))
b = int(input("enter the first number: "))
print(a)
print(b)




























