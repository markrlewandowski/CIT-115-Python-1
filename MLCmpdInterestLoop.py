# Name: Mark Lewandowski
# Assignment: Compound Interest with Loops

print("Compounding Interest Calculator v2 (with loops):\n")

# Test input for principal for positive value and that isn't text.
while True:
    try:
        fprincipal = float(input("Entering the Original Deposit (positive value): "))
        if fprincipal < 0:
            print("Please enter a positive number.\n")
        else:
            break
    except ValueError:
        print("You entered text please enter a positive number.\n")
        continue

# Getting input for interest rate checking to make sure it is in the proper form and calculating the 
# monthly interest rate
while True:
    try:
        finterestrate = float(input("Enter the annual interest rate (positive value): "))
        if finterestrate < 0:
            print("Please enter a positive number.\n")
        else:
            break
    except (ValueError, TypeError):
        print("Please enter a whole positive number.\n")
        continue
fmonthinterestrate = float((finterestrate / 100) / 12)
# Temporary value to check the monthly interest rate calculated as expected
#print(f"Monthly interest rate calculated: {fmonthinterestrate}")

# Getting input for number of months and checking to make sure it is a positive whole number.
while True:
    try:
        imonths = int(input("What is the number of months (positive value): "))
        if imonths < 0:
            print("Please enter a positive number.\n")
        else:
            break
    except (ValueError, TypeError):
        print("Please enter a whole positive number.\n")
        continue

# Getting input for the goal amount and checking that it is in the correct parameters
while True:
    try:
        fgoal = float(input("What is the goal amount (positive value): "))
        if fgoal < 0:
            print("Please enter a positive number.\n")
        else:
            break
    except (ValueError, TypeError):
        print("Please enter a whole positive number.\n")
        continue

print("\n")
imonthcount = int(0)
fbalancetotal = float(0)
while imonths > imonthcount:
    imonthcount += 1
    fbalancetotal += (fprincipal * ((1 + fmonthinterestrate) ** imonthcount)) - fbalancetotal
# Test routine to check running calculations
    print(f"Month:\t{imonthcount}\tAccount Balance is:\t{fbalancetotal:,.2f}")
else:
    print(f"\nThe final account balance in Month {imonthcount} is ${fbalancetotal:,.2f}")

imonthcount = 0
fbalancetotal = 0
while fgoal > fbalancetotal:
    imonthcount += 1
    fbalancetotal += (fprincipal * ((1 + fmonthinterestrate) ** imonthcount)) - fbalancetotal
# Test routine to check running calculations
#    print(f"Month:\t{imonthcount}\tAccount Balance is:\t{fbalancetotal:,.2f}")
else:
    print(f"It will take:\t{imonthcount} months to reach the goal of ${fgoal:,.2f}")