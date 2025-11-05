# class Student:
#     def __init__(self, name, student_id):
#         self.name = name
#         self._student_id = student_id

# student = Student("Ada", "CS001")
# print(student._student_id)


# class StudentRecord: 
#     def __init__(self, name, student_id, password): 
# # PUBLIC - anyone can see/change 
#         self.name = name 
# # PROTECTED - internal use (convention) 
#         self._student_id = student_id 
# # PRIVATE - truly hidden 
#         self.__password = password 
#     def check_password(self, entered_password): 
#         """Safe way to check password""" 
#         return self.__password == entered_password 
#     def change_password(self, old_password, new_password): 
#         """Safe way to change password""" 
#         if self.check_password(old_password): 
#             self.__password = new_password 
#             print("Password changed successfully!") 
#         else: 
#             print("Wrong password!") 
# # Create student 
# student = StudentRecord("Alice", "CS001", "secret123") 
# # PUBLIC attribute - works fine 
# print(f"Name: {student.name}") 
# student.name = "Alice Johnson"  # ✅ Can change 
# # PROTECTED attribute - works but discouraged 
# print(f"ID: {student._student_id}")  # ⚠️ Not recommended 
# # PRIVATE attribute - can't access directly 
# # print(student.__password)  # ❌ ERROR! 
# # Must use provided methods 
# student.check_password("secret123")  # ✅ Correct way 
# student.change_password("secret123", "newpass456")  # ✅ Safe 


# #Instant Attribute
# class Dog: 
#     def __init__(self, name, age):
#         self.name = name 
#         self.age = age 

#     def bark(self):  # INSTANCE method 
#         print(f"{self.name} says Woof!")  # Uses self.name 
    
#     def birthday(self):  # INSTANCE method 
#         self.age += 1  # Changes THIS dog's age 
#         print(f"{self.name} is now {self.age} years old!") 

# dog1 = Dog("Buddy", 3) 
# dog2 = Dog("Max", 5) 
# dog1.bark()      # Buddy says Woof! 
# dog2.bark()      # Max says Woof! 
# dog1.birthday()  # Changes only Buddy's age 




# class Dog: 
# # CLASS VARIABLE - shared by all dogs 
#     total_dogs = 0 
#     species = "Canis familiaris" 
#     def __init__(self, name): 
#         self.name = name 
#         Dog.total_dogs += 1  # Update shared counter 
#     @classmethod  # CLASS METHOD 
#     def get_total_dogs(cls): 
#         """Works with class data, not specific dogs""" 
#         return f"There are {cls.total_dogs} dogs total" 
#     @classmethod  # ALTERNATIVE CONSTRUCTOR 
#     def create_puppy(cls, name): 
#         """Easy way to create a puppy""" 
#         print(f"Creating puppy, {name}") 
#         return cls(name) 
# # Create dogs 
# dog1 = Dog("Buddy") 
# dog2 = Dog("Max") 
# puppy = Dog.create_puppy("Tiny")  # Using class method 
# # Call class method 
# print(Dog.get_total_dogs())  # There are 3 dogs total

# # Static method:
# class MathHelper: 
#     @staticmethod 
#     def add(x, y): 
#         """Just adds two numbers - no self or cls needed""" 
#         return x + y 
#     @staticmethod 
#     def is_even(number): 
#         """Checks if number is even""" 
#         return number % 2 == 0 
# # Call static methods 
# print(MathHelper.add(5, 3))      # 8 
# print(MathHelper.is_even(10))    # True 
# print(MathHelper.is_even(7))     # False 



# All Atributes methods:

# class University: 
# # CLASS VARIABLES - shared by all students 
#     total_students = 0 
#     university_name = "Python University" 
#     def __init__(self, student_name, major): 
# # INSTANCE VARIABLES - specific to each student 
#         self.student_name = student_name 
#         self.major = major 
#         University.total_students += 1 
# # INSTANCE METHOD - works with THIS student 
#     def study(self, subject): 
#         return f"{self.student_name} is studying {subject}" 
# # CLASS METHOD - works with ALL students 
#     @classmethod 
#     def get_total_students(cls): 
#         return f"{cls.university_name} has {cls.total_students} students" 
# # CLASS METHOD - alternative constructor 
#     @classmethod 
#     def create_cs_student(cls, name): 
#         """Easy way to create Computer Science students""" 
#         return cls(name, "Computer Science") 
# # STATIC METHOD - utility function 
#     @staticmethod 
#     def calculate_gpa(grades): 
#         """Calculate GPA from list of letter grades""" 
#         if not grades: 
#             return 0.0 
#         grade_points = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0} 
#         total = sum(grade_points.get(grade, 0.0) for grade in grades) 
#         return round(total / len(grades), 2) 
# # Using INSTANCE methods 
# student1 = University("Emma", "Biology") 
# student2 = University("Carlos", "Math") 
# print(student1.study("Cells"))  # Emma is studying Cells 
# # Using CLASS methods 
# print(University.get_total_students())  # Python University has 2 students 
# cs_student = University.create_cs_student("Alex")  # Easy constructor 
# # Using STATIC methods 
# grades = ['A', 'B', 'B', 'A', 'C'] 
# print(f"GPA: {University.calculate_gpa(grades)}")  # GPA: 3.2


# #Without Encapsulation (BAD): 
# class BankAccount: 
#     def __init__(self, balance): 
#         self.balance = balance  # PUBLIC - anyone can change! 
# account = BankAccount(1000) 
# account.balance = -500  #  Negative balance! 
# account.balance = "lots"  # Not even a number!

# #With Encapsulation (GOOD): 
# class BankAccount: 
#     def __init__(self, balance): 
#         self.__balance = balance  # PRIVATE 
#     def deposit(self, amount): 
#         """Controlled way to add money""" 
#         if amount <= 0: 
#             print("Amount must be positive!") 
#             return False 
#         self.__balance += amount 
#         print(f"Deposited ${amount}. New balance: ${self.__balance}") 
#         return True 
#     def withdraw(self, amount): 
#         """Controlled way to take money""" 
#         if amount <= 0: 
#             print("Amount must be positive!") 
#             return False 
#         if amount > self.__balance: 
#             print("Insufficient funds!") 
#             return False 
#         self.__balance -= amount 
#         print(f"Withdrew ${amount}. New balance: ${self.__balance}") 
#         return True 
#     def get_balance(self): 
#         """Safe way to view balance""" 
#         return self.__balance 
# # Now it's protected! 
# account = BankAccount(1000) 
# account.deposit(500)      # ✅ Validated 
# account.withdraw(200)     # ✅ Validated 
# account.withdraw(2000)    # ❌ Rejected - insufficient funds 
# # account.__balance = -500  # ❌ Can't access directly! 
# print(f"Balance: ${account.get_balance()}")  # ✅ Safe read access
# account.get_balance()     # Looks like a method call 
# account.set_balance(100)  # Not natural


# Solution: #Properties make methods look like attributes! 
# class Temperature: 
#     def __init__(self, celsius): 
#         self.__celsius = celsius  # PRIVATE 
#     @property  # GETTER - read the value 
#     def celsius(self): 
#         """Get temperature in Celsius""" 
#         return self.__celsius 
#     @celsius.setter  # SETTER - change the value 
#     def celsius(self, value): 
#         """Set temperature with validation""" 
#         if value < -273.15: 
#             raise ValueError("Temperature below absolute zero!") 
#         self.__celsius = value 
#     @property 
#     def fahrenheit(self): 
#         """Get temperature in Fahrenheit""" 
#         return (self.__celsius * 9/5) + 32 
#     @fahrenheit.setter 
#     def fahrenheit(self, value): 
#         """Set temperature using Fahrenheit""" 
#         celsius = (value - 32) * 5/9 
#         if celsius < -273.15: 
#             raise ValueError("Temperature below absolute zero!") 
#         self.__celsius = celsius 
# # Use properties like attributes! 
# temp = Temperature(25) 
# print(f"Celsius: {temp.celsius}")      # Looks like attribute access! 
# print(f"Fahrenheit: {temp.fahrenheit}") # Converted automatically! 
# temp.celsius = 30          # Looks like assignment, but uses setter! 
# print(f"New F: {temp.fahrenheit}") 
# temp.fahrenheit = 100      # Set using Fahrenheit 
# print(f"New C: {temp.celsius}")  # Automatically converted! 
#Benefits:
# Looks like simple attribute access 
# Still has validation and control 
# Best of both worlds!


# # ✅ CORRECT - Use private attrinute
# class Product:
#     def __init__(self, price):
#         self.__price  = price # Returns private attribute
#     @property
#     def price(self):
#         return self.__price # Return private attribute
#     @price.setter
#     def change(self, new_price):
#         self.__price = new_price
#         return self.__price
# product = Product(200)
# print(product.price)

# product.change = 10
# print(product.price)

# class Password:
#     def __init__(self, name):
#         self.__name = name  # Returns private attribute
#     @property
#     def name(self):
#         return self.__name  # Return private attribute
#     @name.setter
#     def change(self, new_name):
#         self.__name = new_name
#         return self.__name
# password = Password (256)
# print(password.name)
# password.change = 54
# print(password.name)


# Inheritance allow us to inherit all the properties from another class

# Create a class name Person with two parameters (first name, last name) and a print name method that will print the first name and last name

class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
    def print_name(self):
        print(f"First Name: {self.first_name}\n Last name: {self.last_name}!")


class Student(Person):
    pass
x = Person("Blessing", "Ekwenye")
print(x.first_name)
print(x.last_name)


class Pupil(Person):
    pass
x = Person ("Chioma", "Ajero")
print(x.first_name)
print(x. last_name)

class Admin(Person):
    pass
x = Person("Imeh", "Udoh")
print(x.first_name)
print(x.last_name)

        # OR

class Person:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
    def print_name(self):
        print(f"{self.firstname}, {self.lastname}")

class Student(Person):
    pass
x = Person("Blessing", "Ekwenye")
print(x.firstname)
print(x.lastname)


class Pupil(Person):
    pass
x = Person ("Chioma", "Ajero")
print(x.firstname)
print(x. lastname)

class Admin(Person):
    pass
x = Person("Imeh", "Udoh")
print(x.firstname)
print(x.lastname)

        # OR

class Student(Person):
    def __init__(self, firstname, lastname, year):
        super().__init__(firstname, lastname)
        self.graduationyear = year 


    def welcome(self):
        print(f"Welcome {self.firstname} {self.lastname} to the class of {self.graduationyear}")


# Creating an Object to Student class
Student1 = Student("Chiamaka", "Joshua", 2025)
print(Student1.welcome())



   

class Pupil(Person):
    def __init__(self, firstname, lastname):
        super().__init__(firstname, lastname)



# Class work
 # Create a  class name school (parent), having two parametres (name and class)
 # Create a child class called School that will inherit the properties of class School with 3 parameters (name class class and student)
 # The class wil have a method called introduce : I am {"your Name"} in Class {B} studying {Data Engineering}"


# class School:
#     def __init__(self, name, Class):
#         self.name = name
#         self.Class = Class
#     def print_name(self):
#         print(f"{self.name}, {self.Class}")

#                 # OR

class School:
    school_name = "LearnFactory Nigeria"
    def __init__(self, name, Class):
        self.name = name
        self.Class = Class
    def school_introduction(self):
        print(f"The name of my School is {School.school_name} and my name is {self.name}")


class Student(School):
    def __init__(self, name, Class, subject):
        super().__init__(name, Class)
        self.subject = subject
    
    def introduce(self):
    
        print(f"I am {self.name} in class {self.Class} studying {self.subject}")


student1 = Student("Blessing Obiageri Ekwenye", "B", "Data Engineering")
# student1.introduce()

introduction = School("Blessing Obiageri Ekwenye", "LearnFactory Nigeria")
introduction.school_introduction()

    



    
