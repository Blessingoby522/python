# def greet():
#     """Simple greeting function"""
#     print("Hello, Data Engineer")
#     print ("Welcome to Pyton Function")
# greet() # call funtion by its name

# # Function with parameters
# def greet_person(name):
#     """Greet a specific person"""
#     print(f"Hello, {name}!")
#     print("Nice to meet you!")
# # Funtions with tw0(2) parameter in argument
# def greet_person(name1, name2):
#     """Greet a specific person"""
#     print(f"Hello, {name1} and {name2}!")
#     print("Nice to meet you!")


# def area_of_rectangle(length, breath):
#     area = length * breath
#     return area
# print(f"area_of_rectangle{5*6}")

# def add_numbers(a, b):
#     """Add two numbers and return the result"""
#     total = a + b
#     return total
#     # Capture returned value
# result = add_numbers (5,3)
# result2 = add_numbers(10,6)
# print(f"5+3 = {result}")
# print(f"10+6 = {result2}")

# def calculate_discount(price, discount_percentage):
#     """ Calculate discount price"""
#     discount = price * (discount_percentage / 100)
#     final_price = price - discount
#     return final_price
# Store result in variable
# original_price = 100
# discounted_price = calculate_discount(original_price, 20)
# print(f"Original: ${original_price}")
# print(F"Discounted: ${discounted_price}")
# # Use result in calculations
# savings = original_price - discounted_price
# print(f"You saved: ${savings}")
# # Output:
# # Original: 100
# # Discounted

# def print_message(text):
#     """This function doesn't return anything"""
#     print(text)
# result = print_message("Hello")
# print(f"Result: {result}")

# # Function With Return
# def calculate_sum(a,b):
#     """This function retuns a value"""
#     total = a + b
#     return total
# result = calculate_sum(10,5)
# print (f"Sum: {result}")


# Return VS Print
# Using PRINT (displays but doesn't return)
# def bad_calculator(x,y):
#     total = x + y
#     print(total) # Only display
# result1 = bad_calculator(5,3)
# # Output: 8 (printed)
# # result1 = None (nothhing returned)
# # Using RETURN (sends value back)
# def good_calculator(x,y):
#     total = x + y
#     return total # Returns value
# result2 = good_calculator(5,3)
# # No output (nothing printed)
# # result2 = None (value returned)
# # Now we can use result2 in calculations
# double = result2 * 2
# print (f"Double: {double}") # Output: Doubled: 16

# # Multiple Return Values (Using Tuples)
# def calculate_stats(numbers):
#     """Calculate min, max, and average"""
#     minimum = min(numbers)
#     maximum = max(numbers)
#     average = sum(numbers) / len(numbers)
#     return minimum, maximum, average    # Return tuple
# # Unpack returned values
# data = [10, 20, 30, 40, 50]
# min_val, max_val, avg_val = calculate_stats(data)
# print(f"Minimum: {min_val}")
# print(f"Maximum: {max_val}")
# print(f"Average: {avg_val}")
# # Minimum: 10
# # Maximum: 50
# # Average: 30.0

# # Early Return (Exit Function Before End)
# def validate_age(age):
#     """Check if age is valid"""
#     if age < 0:
#         return "Error: Age cannot be negative"
#     if age > 120:
#         return "Error: Age seems unrealistic"
#     return "Age is valid"
# print(validate_age(-5)) # Error: Age cannot be negative
# print(validate_age(150)) # Error: Age seems urealistic
# print(validate_age(25)) # Age is valid

# # Example 1: Data Cleaning Function
# def clean_text(text):
#     """Remove extra whitespace and convert to title case"""
#     cleaned = text.strip() # Remove leading/trailing space
#     cleaned = cleaned.title() # Covert to title case
#     return cleaned
# # Test the function
# messy_name = "ekwenye blessing obiageri"
# clean_name = clean_text(messy_name)
# print(f"Origninal: '{messy_name}'")
# print(f"Cleaned: '{clean_name}'")

# # Variable created inside a function exist only within that function.
# def calculate_total():
# # Local variables - exist only in this function
#     price = 100
#     qualiity = 5
#     total = price
# # Note: This example was unfinished (check materias on function)

# # # Global variable
# # total_sales = 0
# # def add_sale(amount):
# #     global total_sales #Declare we're using global variable
# #     total_sales += amount
# #     print(f"Sale added: ${amount}")
# # print(f"Total sales: ${total_sales}")
# # add_sale(100)
# # add_sale(200)
# # add_sale(150)
# # print(f"\nFinal total sale: ${total_sales}")

# # Positional arguments
# def calculate_total(*values):
#     """Sum any number of values"""
#     total = sum(values)
#     return total
# # Can pass any number of arguments
# print(calculate_total(10))  #10
# print(calculate_total(10,10))   #30
# print(calculate_total(10, 20, 30))  #60
# print(calculate_total(10, 20, 30, 40, 50))
# # Check the continuation on material

# Keyword Arguments (**kwargs)
#**kwargs allows functions to accept any number of keyword arguments.
# def create_user_profile(**details):
#     """Create user profile witj any number of details"""
#     profile = {}
#     for key, value in details.items():
#         profile[key] = value
#     return profile
# # Can pass any number of keyword arguments
# user1 = create_user_profile(name="John", age=28, city="Lagos")
# print(user1)
# # Output: {'name': 'John', 'age': 28, 'city': 'Lagos'}
# user2 = create_user_profile(name="Alice",
#                             age=25,
#                             role="Data Engineer",
#                             location="Abuja",
#                             exeperience=3
#                             )
# print(user2)


