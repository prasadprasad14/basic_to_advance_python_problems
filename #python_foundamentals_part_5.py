#file input and out 
#two operattion are there read and write operation 
""" 
f=open("samplex.txt", "w") #f is a file variable


data=f.readlines()
print(data)

data = f.read()
print(data)

print(type(data))


f.close()

 """

#writing a data in a file 
""" 
f=open("samplex.txt","w")

f.write("hi my name is prasad and now i am learning /n ptyhon programming.")


f.close

 """

#File operations  and modes of file

# r reading a file (defalult)

# w writing, overwrite file 

# x create new and open for writing a file 

# a writing a file in the end 

# b binary mode 

# t text mode (defalt)

# + opens disk file for update(r and w)



#this is appeand mode using with a.

""" 
f=open("samplex.txt","a")


f.write("\ni need to learn python fast and practice more problems.")


f.close()

 """


# x create new and open for writing a file 

""" 
f=open("sample1.txt", "x")

f.write("hello prasad this your new file.")

f.close()

 """

# r+ mode 
""" 
f=open("samplex.txt","r+")

f.write("143 ")

print(f.read())

f.close()

 """

#appeand mode a+ write text in end the sentence
""" 
f=open("samplex.txt","a+")

f.write("143 ")

print(f.read())

f.close()

 """

#a+ mode overwrite everthing in the text 
""" 
f=open("samplex.txt","a+")

f.write("143 ")

print(f.read())

f.close()

"""

# using [with] key word for not interrupted file 
""" 
with open("samplex.txt","r") as f:
    data=f.read()
    print(data)
    print(len(data))

"""


# delete a finle with os 
""" 
import os

os.remove("samplex1.txt")
 """


# word searching in python
""" 
data = True

with open("samplex.txt","r") as f:

    while data:
        data =f.readline()

        if("python" in data ):
            print("word was found")
            break
        print(data)

"""


#Exception handling: try, except, else, finally
""" 
try:
    x = int(input("enter the number: "))
    ans=10/x

except ZeroDivisionError:
    print(" it is a zerodivisionError")

except ValueError:
    print("it is a valueError exeception")

else:
    print(ans)

finally: 
    print("this is a end of the program")

 """

#list comprehension
""" 
squre =[]

for i in range(6):
    squre.append(i*i)

print(squre)

#using comprehension
sq = [i*i for i in range(6)]
print(sq)

 """

# json: java script object notation and loads and dumps
""" 
import json

obj = {
    "name":"prasad",
    "college":"sidhartha college"
}

json_str =json.dumps(obj)
print(json_str)
print(type(json_str))

 """

# accessing a json file and converting into dict and printing 
""" 
import json

with open("data.json", "r") as f:
    obj =json.load(f)
    print(obj)
    print("it is dic formate: ",type(obj))

 """



#python fundamentals Assignment 5

#1.creata a program that open file and write 5 names and show names.
""" 
f=open("sample.txt","w")


for i in range(5):
    data=input("enter the name:")
    f.writelines(data +"\n")


f=open("sample.txt","r")
print(f.read())
f.close()

"""

#2.create a program that: open append mode, add log and print log
""" 
with open("sample.txt","a") as f:
    f.write("program run successfully!")

f=open("sample.txt","r")
print(f.read())

 """


#3.creat program that: take list and use comprehension print greater than 15
""" 
l=[5,10,15,20,25]
comprehension=[n for n in l if n>=15]

print(comprehension)

 """


#4.

import json

dic={
    "hyderabad":"30 thousand",
    "warangle":"20 thousand",
    "mahabubnagar":"50 thousand"
}

data= json.dumps(dic)
print(data)





#5.write a program that tries to open data.txt read mode. file does not exit.

""" 
try:
    f=open("sample.txt","r")
    data=f.write("hello prasad")
    print(f.data)

except FileNotFoundError:
    print("file not found!")

  """










































