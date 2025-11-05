# Creating a class
class Student:      # Template
    pass    # Details come next

# 1. OBJECT = Actual Thing Made from Template
# Definition: An Object is one filled-out form or one item made from the recipe.
# Create actual students (objects)
studennt1 = Student()   # First object  example
student2 = Student()    # Second object

# 2. ATTRIBUTES = Information Stored
# Definition: Attributes are variables that belong to an object.
# Connecting to (variables):
# Separated variables
name = "Ada"
age = 20

# 3. OOP: Variables belong to an object
class Student:
    def __init__(self, name, age):
        self.name = name    # Attribute
        self.age = age      # Attribute
student1 = Student("Ada", 20)
print(student1.name)        # Access the attribute: Ada

# Example without "Pass"
class Student:      # Template
    pass    # Details come next

#  OBJECT = Actual Thing Made from Template
# Definition: An Object is one filled-out form or one item made from the recipe.
# Object can also be defined as an instance of a class
# Create actual students (objects)
studennt1 = Student()   # First object  example
student2 = Student()    # Second object

# # ATTRIBUTES = Information Stored
# Definition: Attributes are variables that belong to an object.
# Connecting to (variables):
# Separated variables
name = "Ada"
age = 20

# OOP: Variables belong to an object
class Student:
    def __init__(name, name1, age):
        name.name = name1    # Attribute
        name.age = age      # Attribute
student1 = Student("Ada", 20)
print(student1.name)        # Access the attribute: Ada
print(student1.age)

student1 = Student("Ada", 20)
print(f"Student1 name: {student1.name}, Age: {student1.age}")

# 4. METHODS = Actions the Object Can Do
# Definition: Methods are functions that belong to an object.

# Connecting to (Functions):

class Student:
    def __init__(self, name):
        self.name = name

    def greet(self): # Method
        print(f"Hello, {self.name}")

student1 = Student("Ada")
student1.greet()      # Call the method
print(student1.name)

# # 5. init() = Automatic Setup
# # Definition: __init__() is a special function that runs automatically when you create an object
# Analogy:
# When you buy a new phone:
# 1. You open the box (create object) i.e 'the phone inside'
# 2. Phone automatically turns on (__init__)
# 3. You enter your name, password (parameters)

# Code Example
class Student:
    def __init__(self, name, age):  # Automatic setup
        print("settting up new student...")
        self.name = name
        self.age = age
        print(f"Student {name} created!")

# When you create a student, __init__ runs automatically
student1 = Student("Ada", 20)

# 6. Self = "This Specific Object"
# Definition: self means "this one, not the oter ones".
# Real-Word Analogy
class Student:
    def __init__(self, name):
        self.name = name    # THIS student's name
    def introduce(self):
        print(f"I am {self.name}") 

student1 = Student("Ada")
student2 = Student("Bob")

student1.introduce()    # self = student ~ "I amd Ada"
student2.introduce()    # self = student ~ "I am Bod"

class Student:
    def __init__(self, name, state, department, study_area, age, gpa):
        self.name = name
        self.state = state
        self.dept = department
        self.area = study_area
        self.age = age
        self.gpa = gpa
    
    def introduce(self):
        print(f'Hello! my name is {self.name}')
    def introduction(self):
        print(f'I am from {self.state} and I am studying {self. dept} in TechRise 2.0 program')
    def study_area(self):
        print(f'I specialize in {self.area} and I am passionate about technology!')
    def is_adult(self):
        return self.age >= 18
    def check_status(self):
        # Day 3: Using if_elif_else inside a method
        if self.gpa >= 3.5:
            return "Honor Student"
        elif self.gpa >= 2.0:
            return "Good Standing"
        else:
            return "Need Improvement"

student1 = Student("Ada", "Abia state, Nigeria", "Data Engineering", "OOP", 20, 3.8)
student2 = Student("Bob", "Abia", "Data Engineering", "OOP", 22, 2.5)
student1.introduce()
student1.introduction()
student1.study_area()
print(student1.is_adult())
print(f"{student1.name}: {student1.check_status()}")
print(f"{student2.name}: {student2.check_status()}")