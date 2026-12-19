# Name: Mark Lewandowski
# Assignment: Planetary Weights
# Reflection:
# Share what you liked about this assignment
#   I enjoyed working with f strings to see how different settings effect 
#   the layout of the output.
# Share what you struggled with
#   I struggled with the inputs being created as a string and that I needed to 
#   convert them to a float to complete the calculations.  It took me a while 
#   to realize that errors were related to needing to convert the string inputs to float.
#   It also it took me a bit to get the main section in a single print function and 
#   converting the weight input in the same function instead of having an additional 
#   to convert it from a string to a float. 
# Explain Specifically how you used the Python Formatting options to align the output
#   I used newline and tab escape sequences to arrange the text the way I wanted, and I 
#   also used f-strings to set the character width and decimal precision. 
# Share exactly three things you learned on this assignment:
#   1. Working with f-strings
#   2. Using newline and tab escape sequences
#   3. Converting inputs from a string into a float

F_MERCURY_SFC = float(0.38)
F_VENUS_SFC = float(0.91)
F_MOON_SFC = float(0.165)
F_MARS_SFC = float(0.38)
F_JUPITER_SFC = float(2.34)
F_SATURN_SFC = float(0.93)
F_URANUS_SFC = float(0.92)
F_NEPTUNE_SFC = float(1.12)
F_PLUTO_SFC = float(0.066)

print("What is your weight on different Planets in the Solar System?\n")
snameMRL = input("Please enter your name: ")
fweightMRL = float(input("Please enter your Earth weight in lbs: "))

print(
    f"\n\n{snameMRL} your weight on our Solar System's planets would be...\n",
    f"On Mercury: \t{fweightMRL * F_MERCURY_SFC:10.2f} lbs\n",
    f"On Venus: \t{fweightMRL * F_VENUS_SFC:10.2f} lbs\n",
    f"On Moon: \t{fweightMRL * F_MOON_SFC:10.2f} lbs\n",
    f"On Mars: \t{fweightMRL * F_MARS_SFC:10.2f} lbs\n",
    f"On Jupiter: \t{fweightMRL * F_JUPITER_SFC:10.2f} lbs\n",
    f"On Saturn: \t{fweightMRL * F_SATURN_SFC:10.2f} lbs\n",
    f"On Uranus: \t{fweightMRL * F_URANUS_SFC:10.2f} lbs\n",
    f"On Neptune: \t{fweightMRL * F_NEPTUNE_SFC:10.2f} lbs\n",
    f"On Pluto: \t{fweightMRL * F_PLUTO_SFC:10.2f} lbs\n",
    )