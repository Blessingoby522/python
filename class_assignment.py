# ==== CLASS WORK ====
# Create a student grade processor:
# Uses a list of student scores (max of valid and invalid data)
# Uses if-else to classify each score as "Pass" (>=60) or "Fail" (<60)
# Uses a fo loop to process all scores
# Skips any negative scores with continue
# Print results for each valid score
# Counts total passing and failing students

#SOLUTION
# list of student scores with mix of valid and invalid data
students_score = [
    {"name": "Blessing", "score": 85},
    {"name": "Chioma", "score": 150},
    {"name": "Stanly", "score": 78,},
    {"name": "Ngozi", "score": -15},
    {"name": "Caro", "score": 92},
    {"name": "Chika", "score": 35}
    ]
# Initialize counters
valid_students = 0
invalid_students = 0

print ("=== LOOP: Processing all students score ===")
for score in students_score:
    # Skip negative scores
    if score["score"] < 0:
        print("Skipping Invalid Score")
        continue 
    if score["score"] >= 60:
        print(f"{score['name']} - Pass with score: {score['score']}")
    else:
        print(f"{score['name']} - Fail with score: {score['score']}")