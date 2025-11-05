#if-elif-else ladder for multiple conditions
score = int(input ("Enter your score:"))
if score>= 90 and score <= 100:
    grade = "A"
    print("Grade: A")
elif score >= 80:
    grade = "B"
    print ("Grade: B")
elif score >= 70:
    grade = "C"
    print("Grade: C")
elif score >= 60:
    grade = "D"
else:
    grade = "F"
    print("Grade: F")
