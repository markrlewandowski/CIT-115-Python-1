# Name: Mark Lewandowski
# Assignment: Temperature Converter
# Reflection:
#   Share what you liked about this assignment?
#       The abstract thinking required to decide how I wanted to program the logic.
#   Share what you struggled with:
#       It took me a while to decide how I wanted to break apart the logic checks.
#       I ended up wanting to do the check for C or f first which would end the program before enetering the temperature.  
#   Explain how an if/else works and how an if/elif/else works. Which one did you    
#   code for this assignment and why did you use it?
#       I ended up using both.  I used an if/elif/else to end the program if C or f werent provided and then an and an 
#       if/else to do the required conditions for the temperatures.
#   
#   Share 3 things you learned on this assignment:
#   1.  Deciding how to stack the logic.
#   2.  Nesting if/else statements
#   3.  Deciding wether to use if/else  or if/elif/else statements

print("Mark's Temperature Convertor:\n")
sscale = str.lower(input("Is the temperature in C or F? "))

# print(sscale)

if sscale == "c":
    fstarttemp = float(input("What is the temperature? "))
    if fstarttemp > 100:
        print("Temp can not be > 100")
    else: 
        print(f"\nThe Fahrenheit equivalent is: {(((9.0/5.0)*fstarttemp)+32):.2f} degrees")

elif sscale == "f":
    fstarttemp = float(input("What is the temperature? "))
    if fstarttemp > 212:
        print("Temp can not be > 212")
    else:
        print(f"\nThe Celsius equivalent is: {((5.0/9)*(fstarttemp-32)):.2f} degrees")
else:
    print("Enter C or F")