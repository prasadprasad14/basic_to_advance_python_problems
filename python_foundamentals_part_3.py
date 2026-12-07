#strings are using in python
"""
word="prasad"
word2="hello"

for i in word:
    print(i) #printing word in display
    
print(word+" "+word2) #connecting two words 
print(len(word))  #lenght of the strings 
print(word[3])        #printing indexes in a word
""" 

#string operation in python 

#slicing syntax: str[starting index, ending index]
"""
word="my laptop"
word2="i want to became software"

print(word[2:6]) #slicing operation
print(word[3:])
print(word[1:len(word)])
print(word[:])
print(word2[3:])
print(word2[-8:-2]) #this reverse like -9,-8,-7,-6,-5,-4,-3,-2,-1.

"""
#strings formatting()function

"""
a=5
b=10
sum=a+b

#normal formatting
print("language is {}".format("python"))
print("sum of {} and {}".format(a,b), sum)

#index based formatting
print("sum of {1} and {0} is {2}".format(a,b,sum))

#value based formatting
print("{a} values of vars {a} and {b}".format(a=5,b=14))

"""


# F-strings means we write expression in {} breases
"""
a=5
b=10
print(f"sum of {a} and {b} is :{a+b}")
print(f"substraction of {a} and {b} is :{a-b}")
print(f"multiplication of {a} and {b} is :{a*b}")

"""

#Built in data tyes list, tuples, dictionaries and sets

#List[]
"""
marks=[33,53,45,34,65]
print(marks)
print(marks[2])
print(len(marks))

marks[1]=100   #replacing the element 100 into the 1 position
print(marks)

marks1=[32,"abc",34.23]
print(type(marks1))
print(marks1)

print(marks1[1:4]) #slicing operation in list


#List methods in python:

l=[1,2,3,4,5]

l.append(100) #adding element in the end of list 
print(l)

l.insert(2,200) #insert(index,value)
print(l)

l.sort() #sorted in the incresing order
print(l)

l.reverse() #reverse the order
print(l)

#List using loops

li=[4,5,6,3,2]

for i in li:
    print(i)

x=6
c=0
for i in li:
    if(i==x):
      print(f"{x}is founded in the index={c}")
      break
    c+=1
     
"""

#Tuples(), means they are not change in the index values 
#tup[2]=199 this is not work for tuples and imp

"""
tup=(3,4,5,7,"abc",34.4)
print(tup)
print(type(tup))
print("the lenght is:",len(tup))
print(tup[4])
print(tup[1:3]) #slicing in tuple

#tuples using in loops 

t=(53,3,34,67,43,34)
sum=0
for i in t:
    sum+=i
print(f"the sum of values is {sum}")

for i in t:
    print(i)

#tuples methods 

t=(23,4,32,3,23,5,23,4,3)
t.index(5)  #index(val)
print(t.index(32))

t.count(23) #count the no of same element in the tuple
print(t.count(23))

"""
#Dictionary{} means key:value pairs

"""
dic={
    "name":"prasad",
    "age":23,"weight":65, 
    "subject":["maths","science","computer"],
    23.4:"ccgp"
}


print(dic)
print(type(dic))

print(dic["name"]) #accessing the  key in dic name 
print(dic["age"])

dic["marks"]=76 #element storing in dicnary
print(dic)
print(dic["marks"])

#dictionarhy methods: 

d={
    "place":"hyderabad","state":"telangana",
    "city":"medhipathanam","pincode":501505
}

print(d.keys()) #return all keys 

print(d.values()) #return all values of keys 

print(d.items()) #return all (keys and values) pairs

print(d.get("place")) #get the value for key


#update key and values pairs
dic.update({
   "college":"sidhartha college"
})

print(dic)

"""

#set{} means the doblicate elements not counted in set

"""
s={1,2,2,3,4,5,5,3}

s1={2,3,4}

s.add(10) #adding element in set 
print(s)


#set methods 

s.add(5) #adding element in set 
print(s)

s.remove(4) #removing element in a set
print(s)

s.pop() #remove a random val in a set 
print(s)

s.clear() #clear all element in a set 

print(s.union(s1))


print(s.intersection(s1))

"""

#3 problem on Built in operators in python

"""
info=[
    ("prasad","science"),
    ("ramu","science"),
    ("ravi","math"),
    ("venkatesh","math"),
    ("chandappa","english"),
    ("anil","english")
     
]



for i in info:
    print(i)


for i in info:
    print(i[0]) #name 
    print(i[1]) #subjects


#1.Given a list of tuples with info(name,subject)

unic_values=set()

for i in info:
    unic_values.add(i[1])

print(unic_values)


for name,subject in info:
    print(name,subject)
 

#2.list students enrolled in english

for name, subject in info:
    if(subject=="english"):
        print(name)


#creat dictionary(student,set of courses)

dic={
    "prasad":{"english"},
    "narsimulu":{"maths,","history"},
    "ravi":{"sciencee","arts","social"},
    "linga":{"social"}
}


print(dic)
"""




# python fundamentals Assignment 3.

#1.check whether  is is a palindrome or not.

#1.method using slicing 
"""  
str=input("enter the a string: ")

rev=str[::-1]   #by using slicing methon checking from the back

if(str==rev): 
   print("it is a polindrome")
else:
 print("it is not a polindrome")
"""

#2.method using empty string and storing and checking 

"""
str=input("enter the string: ")

revers=""

for ch in str:
    revers=ch+revers

if(str==revers):
    print("it is a polindrome")
else: 
    print("it is not a polindrome")
"""

#revise this problem
#2.Given a list of integers compute the average of all numbers in the list

"""
l=[1,3,4,5,4]

print(sum(l))
print(len(l))
print(sum(l)/len(l))
"""

#3. input two lists of integers from the user. merge them into one list and 
# sort the result

"""
l=[2,4,5,4,3]
l1=[2,3,4,5,6]


l3=l+l1
l3.sort()
print(l3)
"""

#4.given a tuple of integers, create: even no and odd numbers

"""
t=(1,2,3,4,5,6,7,8,9)

even=[]
odd=[]
for i in t:
    if(i%2==0):
        even.append(i)
    else:
        odd.append(i)

teven=tuple(even)
todd=tuple(odd)
"""



#5.create a dictionary where:key and value.


"""
dic={
    "prasad":"90",
    "nithin":"60",
    "rahul":"79",
    "ravi":"30"
}


while True:
    key=input("enter the key: ")

    if(key=='a'):
        name=input("enter the name of student: ")
        marks=int(input("enter the marks of the student:"))
        dic.update({name:marks})
        print("student was added")
    elif(key=='b'):
        name=input("enter the name of student for update:")
        marks=int(input("enter the marks of the student:"))
        if(name in dic):
            dic[name]=marks
            print("marks updated")
    elif(key=='c'):
        name=input("enter the name for search:")
        if name in dic:
            print(name)
        else:
            print("not found name")
    elif(key=='d'):
        print(dic)
    else:
        print("you enter wrong key sorry")
        exit()
"""


#6.givena a list of words and create dictionary that maps each word it.

"""
words=["apple","banana","kiwi","cherry","mango"]
    

dic=dict()

for i in words:
    dic[i]=len(i)

print(type(dic))
"""



#7.write a program that takes a string from the user and print the number of
#spaces in the string
""" 

str=input("enter the string: ")
count=0
for i in str:
    
    if(i==" "):
        count+=1

print(count)

 """
#8.write a program to check whether two list share no common elements.
""" 
list1 =[1,2,3,4] 
list2 =[5,2,7,8]


s1=set(list1)
s2=set(list2)

#s1.update(list1)
#s2.update(list2)

print(s1.union(s2)) 
"""

#9.given a list, print all elements that appear more than once in the list 
""" 
list1 =[1,2,3,4,3,2,] 

s1=set()
s2=set()

for i in list1:
    if i in s2:
        s1.add(i)
    else:
        s2.add(i)

print(s1)

 """

#10.ask the user for string and print:

""" 
str=input("enter the string: ")

s1=set(str)

print(len(s1),s1)

"""


























