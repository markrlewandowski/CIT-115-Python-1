# Name: Mark Lewandowski
# Assignment: Grade Analyzer
# Reflection:
#   Share what you liked about this assignment?
#       I found it extremely challenging to use the if statements to do the logic for finding the lowest test score
#   Share how you figured out to drop the lowest grade and how many if statements
#       I remembered from previous coding or math classes that it required mutliple less then and equal to statements to 
#       find the lowest score.  Trying to do the assignment without trying to use more advanced functions or methods made it 
#       extremely challenging.
#   Share 3 things you learned on this assignment:
#   1.  Nesting the if statements
#   2.  Rethinking the problem to try and find the most concise way to do the solution
#   3.  Trying to look at the code to try and keep it organized and readable.

print("Mark's Grade Analyzer:\n")
strnameMRL = str(input("Name of the person that we are calculating the grade for: "))
inttest1MRL = int(input("Test 1 grade: "))
inttest2MRL = int(input("Test 2 grade: "))
inttest3MRL = int(input("Test 3 grade: "))
inttest4MRL = int(input("Test 4 grade: "))
strdropgradeMRL = str.upper(input("Do you want to drop the lowest grade Y or N? "))

if strdropgradeMRL == "Y":
    inttesttotalMRL = int(inttest1MRL + inttest2MRL + inttest3MRL + inttest4MRL)
    if inttest1MRL <= inttest2MRL and inttest1MRL <= inttest3MRL and inttest1MRL <= inttest4MRL:
        inttestlowestMRL = inttest1MRL
        fltgradeMRL = ((inttesttotalMRL-inttestlowestMRL)/3)
        print(f"{strnameMRL}'s test average is: {fltgradeMRL:.1f}")
        if fltgradeMRL >= 97:
            strgradeMRL = "A+"
        elif fltgradeMRL >= 94:
            strgradeMRL = "A"
        elif fltgradeMRL >= 90:
            strgradeMRL = "A-"
        elif fltgradeMRL >= 87:
            strgradeMRL = "B+"
        elif fltgradeMRL >= 84:
            strgradeMRL = "B"
        elif fltgradeMRL >= 80:
            strgradeMRL = "B-"
        elif fltgradeMRL >= 77:
            strgradeMRL = "C+"
        elif fltgradeMRL >= 74:
            strgradeMRL = "C"
        elif fltgradeMRL >= 70:
            strgradeMRL = "C-"
        elif fltgradeMRL >= 67:
            strgradeMRL = "D+"
        elif fltgradeMRL >= 64:
            strgradeMRL = "D"
        elif fltgradeMRL >= 60:
            strgradeMRL = "D-"
        else:
            strgradeMRL = "F"
        print(f"... and the letter grade is {strgradeMRL}")

    elif inttest2MRL <= inttest1MRL and inttest2MRL <= inttest3MRL and inttest2MRL <= inttest4MRL:
        inttestlowestMRL = inttest2MRL
        fltgradeMRL = ((inttesttotalMRL-inttestlowestMRL)/3)
        print(f"{strnameMRL}'s test average is: {fltgradeMRL:.1f}")
        if fltgradeMRL >= 97:
            strgradeMRL = "A+"
        elif fltgradeMRL >= 94:
            strgradeMRL = "A"
        elif fltgradeMRL >= 90:
            strgradeMRL = "A-"
        elif fltgradeMRL >= 87:
            strgradeMRL = "B+"
        elif fltgradeMRL >= 84:
            strgradeMRL = "B"
        elif fltgradeMRL >= 80:
            strgradeMRL = "B-"
        elif fltgradeMRL >= 77:
            strgradeMRL = "C+"
        elif fltgradeMRL >= 74:
            strgradeMRL = "C"
        elif fltgradeMRL >= 70:
            strgradeMRL = "C-"
        elif fltgradeMRL >= 67:
            strgradeMRL = "D+"
        elif fltgradeMRL >= 64:
            strgradeMRL = "D"
        elif fltgradeMRL >= 60:
            strgradeMRL = "D-"
        else:
            strgradeMRL = "F"
        print(f"... and the letter grade is {strgradeMRL}")

    elif inttest3MRL <= inttest1MRL and inttest3MRL <= inttest2MRL and inttest3MRL <= inttest4MRL:
        inttestlowestMRL = inttest3MRL
        fltgradeMRL = ((inttesttotalMRL-inttestlowestMRL)/3)
        print(f"{strnameMRL}'s test average is: {fltgradeMRL:.1f}")
        if fltgradeMRL >= 97:
            strgradeMRL = "A+"
        elif fltgradeMRL >= 94:
            strgradeMRL = "A"
        elif fltgradeMRL >= 90:
            strgradeMRL = "A-"
        elif fltgradeMRL >= 87:
            strgradeMRL = "B+"
        elif fltgradeMRL >= 84:
            strgradeMRL = "B"
        elif fltgradeMRL >= 80:
            strgradeMRL = "B-"
        elif fltgradeMRL >= 77:
            strgradeMRL = "C+"
        elif fltgradeMRL >= 74:
            strgradeMRL = "C"
        elif fltgradeMRL >= 70:
            strgradeMRL = "C-"
        elif fltgradeMRL >= 67:
            strgradeMRL = "D+"
        elif fltgradeMRL >= 64:
            strgradeMRL = "D"
        elif fltgradeMRL >= 60:
            strgradeMRL = "D-"
        else:
            strgradeMRL = "F"
        print(f"... and the letter grade is {strgradeMRL}")

    else:
        inttestlowestMRL = inttest4MRL
        fltgradeMRL = ((inttesttotalMRL-inttestlowestMRL)/3)
        print(f"{strnameMRL}'s test average is: {fltgradeMRL:.1f}")
        if fltgradeMRL >= 97:
            strgradeMRL = "A+"
        elif fltgradeMRL >= 94:
            strgradeMRL = "A"
        elif fltgradeMRL >= 90:
            strgradeMRL = "A-"
        elif fltgradeMRL >= 87:
            strgradeMRL = "B+"
        elif fltgradeMRL >= 84:
            strgradeMRL = "B"
        elif fltgradeMRL >= 80:
            strgradeMRL = "B-"
        elif fltgradeMRL >= 77:
            strgradeMRL = "C+"
        elif fltgradeMRL >= 74:
            strgradeMRL = "C"
        elif fltgradeMRL >= 70:
            strgradeMRL = "C-"
        elif fltgradeMRL >= 67:
            strgradeMRL = "D+"
        elif fltgradeMRL >= 64:
            strgradeMRL = "D"
        elif fltgradeMRL >= 60:
            strgradeMRL = "D-"
        else:
            strgradeMRL = "F"
        print(f"... and the letter grade is {strgradeMRL}")

elif strdropgradeMRL == "N":
    fltgradeMRL = ((inttest1MRL + inttest2MRL + inttest3MRL + inttest4MRL)/4)
    print(f"{strnameMRL}'s test average is: {fltgradeMRL:.1f}")
    if fltgradeMRL >= 97:
        strgradeMRL = "A+"
    elif fltgradeMRL >= 94:
        strgradeMRL = "A"
    elif fltgradeMRL >= 90:
        strgradeMRL = "A-"
    elif fltgradeMRL >= 87:
        strgradeMRL = "B+"
    elif fltgradeMRL >= 84:
        strgradeMRL = "B"
    elif fltgradeMRL >= 80:
        strgradeMRL = "B-"
    elif fltgradeMRL >= 77:
        strgradeMRL = "C+"
    elif fltgradeMRL >= 74:
        strgradeMRL = "C"
    elif fltgradeMRL >= 70:
        strgradeMRL = "C-"
    elif fltgradeMRL >= 67:
        strgradeMRL = "D+"
    elif fltgradeMRL >= 64:
        strgradeMRL = "D"
    elif fltgradeMRL >= 60:
        strgradeMRL = "D-"
    else:
        strgradeMRL = "F"
    print(f"... and the letter grade is {strgradeMRL}")

else:
    print("\n Enter Y or N to drop the Lowest Grade.")