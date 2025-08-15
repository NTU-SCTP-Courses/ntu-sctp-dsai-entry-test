"""
Instructions for Applicants:
- Replace all placeholder values with your actual information.
- Follow the exact function names and return formats specified.
- Your solution must be unique to your Application ID.
  Implement only the logic that applies to your Application ID directly,
  without using conditional statements (if/else, case, etc.) to select between
  different Application ID-specific code paths.
  Conditional statements may be used for all other tasks.
- Submit a single solution tailored to your Application ID.
- Save your file using this format: <firstname>_<lastname>_<application ID>.py
"""

print("=== Question 1 ===")

def calculate_my_grade(first_name, last_name, score1, score2, score3):
    """
    INSTRUCTIONS:
    1.  Create a function called `calculate_my_grade()` that takes your first name, 
        last name, and three test scores as parameters.
    2.  Calculate the average of these three scores.
    3.  Determine the letter grade using the grading scale below, offset by the
        last digit of your Application ID.
        A: 90-100, B: 80-89, C: 70-79, D: 60-69, F: 0-59
        Example: If the last digit of your Application ID is `1`,
        the scale is A: 91-100, B: 81-90, C: 71-80, D: 61-70, F: 0-60.
    4.  Return and print:
        "Student [FirstName] [LastName] has an average of [XX.X]% and earned a [letter grade]."
    """
    


print("=== Question 2 ===")

def create_pyramid_pattern():
    """
    INSTRUCTIONS:
    1.  Define a variable called `application_id` with your full Application ID
    2.  Create a `modified_id` based on your Application ID:
        - If your Application ID ends with an ODD number: drop the FIRST THREE character
        - If your Application ID ends with an EVEN number: drop the FIRST characters
    3.  Create a pyramid pattern using your `modified_id`
    
    EXAMPLE for Application ID: R20251234567(ODD)
    
        2
       251
      25123
     2512345
    251234567
    """
    
    

print("=== Question 3 ===")

inventory = {
    "laptop": 1200,  
    "smartphone": 600, 
    "headphones": 150   
}

def update_inventory(dictionary, name, value=None):
    """
    INSTRUCTIONS:
    1.  Based on your Application ID, perform one of the following actions:
        - If your Application ID ends with an ODD number: remove the item named `name` from the `dictionary`.
        - If your Application ID ends with an EVEN number: add a new item to the `dictionary` with the name `name` and value `value`.
    2.  Print the updated total value of all items in the dictionary.
    """



print("=== Question 4 ===")

class ApplicationData:
    """
    INSTRUCTIONS:
    1. Define a class called `ApplicationData` that:
       - Stores your Application ID as an instance variable.
       - Stores a tuple of your 3 favorite programming languages.
       - Stores a set of unique skills you have.
    2. Create a method called `display_info()` that:
       - Prints the Application ID.
       - Prints your favorite languages as a comma-separated string.
       - Prints the number of unique skills.
    """



print("=== Question 5 ===")

def analyze_favorite_things(word):    
    favorite_movies = [
        "The Shawshank Redemption",
        "Inception",
        "The Matrix",
        "The Godfather",
        "Interstellar"
    ]
    """
    INSTRUCTIONS:
    1.  Print the shortest/longest title based on your Application ID:
        - If your Application ID ends with an ODD number: print the shortest title.
        - If your Application ID ends with an EVEN number: print the longest title.
    2.  Count titles containing a specific word of your choice.
    """
  