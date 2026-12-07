
#conditional statement if, else, elif

#1.problem
'''
age =18
if age >18:
    print("you can vote")
elif age ==18:
    print("you can vote next year")
else :
    print("you can't vote")

'''


#2.problem
"""
age=int(input("enter the age: "))
if age<13:
  print("cild")
elif age >=13 and age<18:#13-18
  print("teenager")
elif age >=18:
  print("adult")

"""
#3.problem
"""
username=input("enter the user name: ")
password=input("enter the user name: ")

if username == "admin" and password =="pass":
   print("login successfully:) ")
elif username !="admin":
   print("wrong user name")
else:
   print("worng password") 
"""
#4.problem
"""
n=int(input("enter the number: "))

if(n % 5==0):
    print("multiply with number.")
else:
    print("not multiply with number")

"""

#5.problem print if any number is odd or even
"""
n=int(input("enter the number: "))

if(n%2==0):
    print("it's event number ")
else:
    print("it's odd number")

"""


#loop in python program

"""
#1.print 1 to 5 numbers
count=1
while (count<=5):
    print(count)
    count+=1 #count=count+1;
      
#2,print 5 to 1 numbers 
count=5
while (count>=1):
    print(count)
    count-=1 #count=count+1;


"""

"""
#3.print multiplication table of any number n
n=int(input("enter the n table of multiplication: "))
i=1
while(i<=10):
    print(n*i)
    i+=1

"""

#using break and continue statementsin python
"""
#Break statement
i=1
while(i<=10): 
    if(i%6==0):
        break
print(i)
i+=1

print("now it's outside of the loop")

#continue statement
i=1
while(i<=10): 
    if(i%6==0):
        continue
print(i)
i+=1

print("now it's outside of the loop")

"""
#for loop in the python
"""

#print 1 to 5 numbers
for i in range(5):
    print(i)
"""
"""

#2.count the numbers in a word
word="hello prasad"
count=0
for i in word:
    count+=1

print(count) 

"""
"""

#count the numbers of voles in the word 

words="artificial inteligents"
count=0

for i in words:
    if(i=='a' or i=='e'or  i=='i' or i=='o' or i=='u'):
        count+=1

print(count)
"""


#range(start value , stop value, step value) function
"""
for i in range(5):
    print(i)
print("range start from 0 to 4:")

for i in range(1,6):
    print(i)
   
print("range start from 1 to 5")

for i in range(1,10,2):
    print(i)

print("range look like 1,3,5,7,9")

"""
"""
#print sum of first n natureal number in python program
n=int(input("enter the number :"))
count=0
for i in range(1,n+1):
    count+=i
print(count)
"""

#Function in python function definition and function call
"""
def hello(): #funtion defination for writing logic program
    print("hello prasad")
    print("how are you prasad")

hello() #funtion call is for calling the defination 
hello()
hello()
"""

#using the  function def and call sum of two numbers 
"""
#fun"ction defination
def sum(a,b):
    c=a+b
    return c

#function call
#ans=sum(4,6)
#print(ans)
print(sum(4,6))
"""

#find the average of 3 variables 
"""
def ave(a,b,c):
    sum=a+b+c
    return sum/3

#function call
print(ave(2,2,2))
"""
#Types of function in pyhton


#Lamda function in python
"""
sum= lambda a,b: a+b
print(sum(4,5))
"""

#calculate the factorial of n numbers in python 
"""
#function definaiton
def cal_fact(n):
     count=1
     for i in range(1, n+1):
       count=count*i

     return count
    
#function call
n= int(input("enter the n number: "))
print(cal_fact(n))

"""

# python fundamentals assignment part 2

#1.write a program that takes salsry as input. using conditional statents, calcuate
#the final tax based on these rules.


"""
salary = int(input("enter the salary: "))

if(salary<30000):
    print("5% tax is added to your salary")

elif(salary<30000 or salary<=70000):
    print("15% tax is added to your salary")

else:
 print("25% of tax is added to your salary")
"""



##Revise these problem
#2.write a function that takes two integers a and b and prints all even number them.
"""
def num(a,b):
    for a in range(b):
        if(a%2==0):
            print(a) 

print(num(1,10))
"""
#3.write a function that prints the digits of a number,n for eg: n=312,
#there are 3 digits in it 3, 1 and 2 & we need to print them.

"""
def digits(n):
     
     while(n>0):   #n=312
      digit=n%10   #digit=2
      print(digit)  #print(2)
      n=n//10       # then 2 is delete from the n=312 means now n=31
    
print(digits(312))

"""


#4.write a function to return the count the number of digits in a numbers, n
"""
def count(n):
    c=0
    while(n>0):
        c+=1
        n=n//10
    return c
    
print(count(321))
"""


#5. write a function to return the sum of digits of a number, n.
"""
def sum(n):
    s=0
    while(n>0):
        d=n%10
        s+=d
        n=n//10
    return s
        
print(sum(545))
"""

#6.write a program to print all numbers from 1 to 100 that are divisible by both 3 and 5.

"""
def divisible(n):
    for i in range(1,100):
        if(i%3==0 or i%5==0):
            print(i)
   
      
print(divisible(100))
"""

#7.design a program to continuously input a number n from user & print if its is 
#positive or negaitve until the user enter "quit"


while (True):
    n=input("enter the number: ")
    if(n=="quit"):
        print("stoped due to quit option")
        break
    elif(int(n) <0):
        print("negitive number")
    elif(int(n)>=0):
        print("positive number")
    


#8.Lets creat simle calsulator and operation +, -, *,%,

"""
def calculator(a,b,operation):

    if(operation=='+'):
        return a+b
    
    elif(operation=='-'):
        return a-b
    
    elif(operation=='*'):
        return a*b
    
    elif(operation=='%'):
        return a%b
    else:
        print("wrong operation you selected")
    
a=int(input("enter a:"))
b=int(input("enter b:"))
operation=input("enter the operation: ")

print(calculator(a,b,operation))
"""
#9.write a function is_prime(n) that returns true if n is a prime number and false other wise,

"""
def is_prime(n):

    for i in range(2,n):
        if(n%i==0):
            return False
        return True

n=int(input("enter the number: "))
print(is_prime(n))
"""

#10.Let's create a number guessing game. too high, too low, correct.
"""
def gussing_game(n):
     hidden_no=50
     
     if(n>hidden_no):
        print("too high")

     elif(n<hidden_no):
        print("too low")
     elif(n==hidden_no):
        print("correct!")
     else:
         print("invilid number")

print(gussing_game(50))
    
"""
















