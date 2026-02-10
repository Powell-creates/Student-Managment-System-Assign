
from Validation import validate_email

# Part 1: Variables & Data Types
#input from the user
Student_name = input("what is your name? ")
Age = input("what is your age? ")
appreciate = "OK {Student_name} you are welcome to join my business because you are {Age} years old and therefore concentrate and fill in the details correctly"
print(appreciate.format(Student_name=Student_name, Age=Age))
ask = "Now fill in the details below for your overall marks"
print(ask)
maths =float (input("enter your maths grades "))
english =float(input("enter your english grades "))
science = float (input("enter your science? "))
geography = float(input("enter your geography?"))
history = float(input("enter your history? "))
total_marks = maths + english + science + geography + history
print(total_marks)
Email = input("what is your email address? ")
print(Student_name)
print(Age)
print(total_marks)
print(Email)

#=================================================================================================================================================================================================================
# Part 2: Operators
x = (10/100)
bonus = (total_marks*x)
print(bonus)
final_total_marks = total_marks + bonus
print(final_total_marks)
if final_total_marks >= 50:
          print(" Congratulations :) You have passed")
else:
      print(" Failure!!!!  go and read  :( ")

# ====================================================================================================================================================================================================================
# Part 3: Conditional Statements
score = final_total_marks

# Determine the grade based on the grading scale
if 80 <= score <= 100:
    grade = 'A'
elif 70 <= score <= 79:
    grade = 'B'
elif 60 <= score <= 69:
    grade = 'C'
elif 50 <= score <= 59:
    grade = 'D'
elif score < 50:
    grade = 'Fail'
else:
    grade = 'Invalid Score'

# Output the final grade
print(f"You have scored : {grade}")

#===================================================================================================================================================================
#Part 4: Loops
students = []

# Loop 3 times.
for i in range(3):
    students.append(input("Enter student name: "))

# result
print(students)

#=======================================================================================================================================================================================================================================
#Part 5: Functions
def calculate_grade(final_total_marks):
    if final_total_marks >= 90: return 'A'
    elif final_total_marks >= 80: return 'B'
    elif final_total_marks >= 70: return 'C'
    elif final_total_marks >= 60: return 'D'
    else: return 'F'

def calculate_bonus(bonus):
    if bonus >= 95: return 'great bonus'
    elif bonus >=0: return 'try again better'
    else: return 'invalid'
print(calculate_grade(final_total_marks))
print(calculate_bonus(bonus))

#====================================================================================================================================================================================================================
#Part 6: Encapsulation
class Student:
    def __init__(self, name, total_marks):
        self.name = name
        self.marks = total_marks

    def get_marks(self):
        return self.marks

    def set_marks(self, final_total_marks):
        self.marks = final_total_marks

Student1 = Student('ahmed',78)
print(Student1.get_marks())
print(Student1.set_marks(90))

#=========================================================================================================================================================================
#Part 7: Polymorphism
class Student:
    def __init__(self, name, tuition_per_credit, credits_enrolled):
        self.name = name
        self.tuition_per_credit = tuition_per_credit
        self.credits_enrolled = credits_enrolled

    def calculate_fees(self):

        return self.tuition_per_credit * self.credits_enrolled
Student1 = Student('ahmed',78,2)
print(Student1.calculate_fees())

#===============================================================================================================================================================================================================================================================
#Part 8: Modules
def main():
    user_email = input("Enter an email address to validate: ")

    if validate_email(user_email):
        print(f"Success! '{user_email}' is a valid email format.")
    else:
        print(f"Error: '{user_email}' is not a valid email address.")
    if __name__ == "__main__":
       main()

#=======================================================================================================================================================================================================================================
#Part 9: Exceptional Handling
try:
    age = 10
    den = int(input("Enter divisor: "))
    result = age / den
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")
except ValueError:
    print("Error: Please enter a valid integer for the divisor.")

#=======================================================================================================================================================================================================================================
#Part 10: Regular Expressions
import re
email_regex = r"^\w+@\w+\.\w{2,3}$"
phone_regex = r"^\d{10}$"
email = "test@mail.com"
phone = "1234567890"

if re.fullmatch(email_regex, email):
    print("Email is valid!")
else:
    print("Email is invalid.")

if re.fullmatch(phone_regex, phone):
    print("Phone number is valid!")
else:
    print("Phone number is invalid.")