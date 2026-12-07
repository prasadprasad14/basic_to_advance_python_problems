# oops== object oriented programming 

#class syntax: class key word and class name

# object is nothing   but a instance of a class 

""" 
class prasd:
    name ="prasad"
    year = "3 sem"
    college ="siddhartha"


name = prasd()   #objects in ptyhon
name2 = prasd()
print(name.name, name.year, name.college) # we access properties of class
print(name2.name, name2.college)
"""

#constructor init method
#types of constructors: defalut and parameterized constructor
""" 
class student:

    def __init_(self):   #defalut constructor 
        print("this is defalut construtor")

    def __init__(self,name,cgpa): #attributes and it is parameterized constructor 
        self.name =name
        self.cgpa =cgpa
        print("hello")

    def get_cgpa(self):  #like function constructor and it is instance consctrutor 
        return self.cgpa


#obj=student() #object
obj1=student("rahul",6.5)
obj2=student("prasad",4.5)
obj3=student("nithin",7.6)

print(obj1.cgpa)
print(obj2.name)
print(obj3.name)

print("this is the",obj1.name,"cgpa:",obj1.get_cgpa()) #accessing the  instance  constructor

 """

#attributes class and instace attributes 
""" 
class student:
    name="prasad"  #class attributes 
    
    def __init__(self,age,cgpa):  #constructor
        self.age= age     #instance attribute
        self.cgpa=cgpa


obj1= student("manish",5.6)

print(obj1.name)
print(student.name)
print(obj1.age)
print(obj1.cgpa)

 """

# methods instance , class and static methods 


""" 
class student:

    @classmethod
    def my_sec_method(cls): 
        print("this is class method")

    def my_method(self):
        print("this is instance method")
    
    @staticmethod
    def my_three_method(name,age):
        print(name,age)

obj1=student()

print(obj1.my_method())
print(obj1.my_sec_method())
print(obj1.my_three_method("prasad",23))

 """

#problem on above topics
""" 
class product:

    def __init__(self,name,price):
        self.name=name
        self.price=price

    def get_info(self):
        print("price of the",self.name,"is Rs:",self.price)


obj1=product("laptop",80000)
obj2=product("phone",70000)
obj3=product("pen",40000)


print(obj1.name,"and",obj1.price)
print(obj2.name,"and",obj2.price)
print(obj3.name,"and",obj3.price)

obj1.get_info()

 """

# oops pillars : encapsulation, inheritance, abstraction and polimarphisam







#python foundamentals Assignment_4


#1.create a bankaccount and attributes acc_no,owner_noand balance.


""" 
class BankAccount:

    def __init__(self,acc_no,owner_name,balance):
        self.acc_no=acc_no
        self.owner_name=owner_name
        self._balance=balance


    def deposite(self,add):
           self._balance+=add

    def withdraw(self,substract):
           self._balance-=substract

    def check_balance(self):
          return self._balance



obj1=BankAccount(12345,"prasad",10000)

obj1.deposite(2000)

obj1.withdraw(500)



print(obj1.owner_name,"\n",obj1.acc_no,"\n",obj1.check_balance())

"""

#2.create class and it's attributes and it's methods 

""" 
class Book:

    def __init__(self,title,author,list_of_revies):
        self.title=title
        self.author=author
        self.list_of_revies=[]

    def add_a_review(self,add):
        self.list_of_revies.append(add)

    def count_review(self):
         return len(self.list_of_revies)

    def display_review(self):
        return self.list_of_revies

obj1=Book("coding book","prasad","nice book")


obj1.add_a_review("nice book")
obj1.add_a_review("beautfull story")

obj1.count_review()

print(obj1.count_review())
print(obj1.display_review())

"""

#3.create a class student with private attributes name, roll_no and marks 
""" 
class student:

    def __init__(self,name,roll_no,marks):
        self._name=name
        self._roll_no=roll_no
        self._marks=marks

    
    def getter(self):
        print(self._name ,"\n",self._roll_no,"\n",self._marks)

    def set_marks(self,marks):
        if marks <=0:
            print("please enter valid marks")
        else:
            return self._marks
    
    def set_roll_no(self,roll_no):
        if roll_no <=100:
            print("enter valide roll no")
        else:
            return self._roll_no
        

    def set_name(self,name):
        if(name==""):
            print("please enter the name")
        else:
            return self._name
        


obj1=student("prasad",12345,67)



obj1.getter()

obj1.set_marks(74)

obj1.set_name("krishna")

obj1.set_roll_no(23)

 """

#4.create a class shape with a method area().
""" 
class shape:

    def area(self):
      print("this is area")


class circle(shape):

    def area(self):
      print("this is circle")


class rectangle(shape):

    def area(self):
       print("this is a rectangle ")


class triangle(shape):

    def area(self):
       print("this is a triangle")


obj=shape()
obj2=rectangle()
obj3=triangle()
obj4=circle()


print(obj.area())

 """










