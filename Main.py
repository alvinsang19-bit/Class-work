"""def greet():
 print("Hey")


 def welcome():
  print("Hello")
"""

age = int(input("Enter your Age: "))

has_kcse = input("Have you sat for K.C.S.E? (Yes/No): ").lower() == "yes"
min_grade = input("What was your minimum grade? ").upper()

is_eligible_age = age >= 18
has_qualification = has_kcse and min_grade in ["A", "A-", "B", "B+" , "C+", "C"]

print(has_kcse)
print(min_grade)
print(f"\nAage Eligible: {is_eligible_age}")
print(f"AcademicQualification:{has_qualification}")
print(f"Admitted: {is_eligible_age and has_qualification}")