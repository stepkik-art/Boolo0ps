age = int(input("Enter your age: "))

if age == 16:
    print("You are exactly 16 years old.")
else:
    print("You are not 16 years old.")

favorite_color = input("Enter favorite color: ")

if favorite_color == "blue":
    print("You favorite color is blue")
else:
    print("You favorite color is not blue")

grade = int(input("Enter your grade: "))

# != is the not equals to operator
if grade != 90:
    print("You don't have a 90.")
else:
    print("You have a 90.")

temperature = int(input("Enter your temperature: "))
if temperature > 70:
    print("Its warm outside!")
else:
    print("Its cool outside!")

age = int(input("Enter your age: "))
if age < 18:
    print("You cannot vote")
else:
    print("You can vote")

#  ==       !=            >            <
# equals, not equals, greater than, less than

#    >=                                <=
# greater than or equal to     less than or equal to

age = int(input("Enter your age: "))
if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")

# or, and, not

is_sunny = False

if not is_sunny:  # not False   -> True
    print("It is not sunny")
else:
    print("It is sunny")

# and

is_sunny = True
is_rainy = False

# and only gives true is all are True
if is_sunny and is_rainy:  # True and False is False
    print("There is a rainbow")
else:
    print("There is no rainbow")

# or

# or will give true is any are true or both.
# False only if both false

is_holiday = False
is_weekend = False

if is_holiday or is_weekend:
    print("We don't have school")
else:
    print("We have school")


# SELF-GUIDED COMPONENT (20 minutes - Independent work)

print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 90 or above")
print("  B: 80-89")
print("  C: 70-79")
print("  F: below 70")
print()

grade = 85
if grade >= 90:
    print("You got an A!")
else:
    if grade >= 80:
        print("You got a B!")
    else:
       if grade >= 70:
        print("You got an C!")
         else:
             print("You got an F!")

# TODO: Add another else statement
# TODO: Inside that else, write another if to check if grade >= 70, print "You got a C!"
# TODO: Add a final else statement that prints "You got an F."
# TODO: Test your code with different grade values: 95, 83, 76, 65

print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
# TODO: Create a variable called 'is_raining' and assign it True or False
# TODO: Create a variable called 'is_snowing' and assign it True or False
# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False

print("=" * 80)
print("SUBMISSION CHECKLIST:")
print("□ Challenge 1 (Grade Calculator) completed and tested with multiple values")
print("□ Challenge 2 (Weather Advisor) completed and tested with multiple scenarios")
print("□ All TODO comments have been replaced with working code")
print("□ Code runs without errors")
print("□ Output makes sense for the given inputs")
print("=" * 80)

print("Great work learning about comparison and logical operators!")
print("Remember: == (equal), != (not equal), <, >, <=, >=")
print("Remember: and (both true), or (at least one true), not (opposite)")