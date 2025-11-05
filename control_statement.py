# # # age = 20
# # # if age >= 18:
# # #     print("you are an adult")
# # # else:
# # #     print("You are a minor")

# # age = 15
# # if age >= 18:
# #     print("You are an adult")
# # else:
# #     print("You are a minor")

# # # Syntax
# # #if_elif_else statement
# # score = 74
# # if score >= 90:
# #     print ("Grade: A")
# # elif score >= 80:
# #     print ("Grade:B")
# # elif score >= 70:
# #     print ("Grade: C")
# # else:
# #     print("Grade:F")

# # # For loop
# # for variable in sequence:
# # Code to execue for each item
# # #Example:
# # Iterate over a list
# # fruits = ["apple", "banana", "cherry"]
# # # for fruit in fruits:
# #     print(fruit)
# # # # Iterate over a range of numbers
# # for number in range(5): # range()
# #     print(number) # Prints 0, 1, 2, 3, 4


# # # # # While loop
# # # # Syntax:
# # # #while_condition:
# # # # Code to execute while condition is True
# # # # Example:
# # count = 1
# # while count <= 5:
# #     print(count, end= ", ")
# #     count += 1  # Increment to avoid infinite loop

# # # # Output: 1, 2, 3, 4, 5

# # Sample dataset (like CSV rows or database records)
# student_records = [
# {"name": "Alice", "score": 85, "status":"active"},
# {"name": "Bob", "score": 92, "status":"inactive"},
# {"name": "Carol", "score": 78, "status":"active"},
# {"name": "Dave", "score": 65, "status":"active"},
# ]

# print ("=== FOR LOOP: Processing all records ===")
# # For loop - ideal for processing known collections
# for student in student_records:
#     if student["status"] == "active":
#         print (f"Processing {student['name']}: Score {student['score']}")
#     else:
#         print(f"skipping inactive user: {student['name']}")

# # Example:
# print("\n=== WHILE LOOP: Retry mechanism simulation ===")
# # While loop - good for retry logic or unknown iterations
# api_calls = 0
# max_retries = 3
# success = False

# while api_calls < max_retries and not success:
#     api_calls += 1
#     print(f"API call attempt {api_calls}")
    
#     # Simulate API call success/failure
#     if api_calls == 2:  # Simulate success on second try
#         success = True
#         print("API call successful!")
#     else:
#         print("API call failed, retrying...")
#         #time.sleep(1)  # Wait before retry

# if not success:
#     print("Max retries reached, operation failed")

# Advanced loop control for robust data processing
data_batch = [10, 0, 25, -5, 30, 15, 0, 45]

print("=== CONTINUE: Skip invalid data ===")
# Using continue to skip invalid records without stopping processing
for value in data_batch:
    if value <= 0:
        print(f"Skipping invalid value: {value}")
        continue  # Skip rest of iteration, move to next value
    
    # This code only runs for valid values
    result = 100 / value  # Safe division since we skipped zeros
    print(f"Processing {value}: Result = {result:.2f}")

print("\n=== BREAK: Stop on critical error ===")
# Using break to stop processing on critical conditions
processed_count = 0
for value in data_batch:
    if value < -10:  # Critical error condition
        print(f"Critical error detected: {value}")
        print("Stopping all processing")
        break  # Exit loop immediately
    
    if value <= 0:
        continue  # Skip but don't stop
    
    processed_count += 1
    print(f"Successfully processed value: {value}")

print(f"Total processed before stopping: {processed_count}")

print("\n=== PASS: Placeholder for future logic ===")
# Using pass as placeholder during development
for value in data_batch:
    if value > 20:
        # TODO: Implement special handling for large values
        pass  # Placeholder - does nothing but prevents syntax error
    elif value > 0:
        print(f"Standard processing: {value}")
    else:
        print(f"Logging invalid value: {value}")


# ==== CLASS WORK ====
# Create a student grade processor:
# Uses a list of student scores (max of valid and invalid data)
# Uses if-else to classify each score as "Pass" (>=60) or "Fail" (<60)
# Uses a for loop to process all scores
# Skips any negative scores with continue
# Prins results for each valid score
# Counts total passing and failing students