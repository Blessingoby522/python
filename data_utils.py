# Create a file named data_utils.py
"""
file: data_utils.py
Data Engineering Utility functions      
"""
def clean_text(text):
    """Remove extra whitespace and convert to title case"""
    return text.strip().title()

def validate_email(email):
    """Basic email validation"""
    return "@" in email and "," in email
def calculate_percentage(part, total):
    """Calculate percentage with error handling"""
    if total == 0:
        return 0
    return round((part/total) * 100, 2)

def convert_to_uppercase(text):
    """Covert text to uppercase"""
    return text.upper()

def calculate_average(numbers):
    """Calculate average of a list of numners"""
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

MODULE_VERSION = "1.0.0"

