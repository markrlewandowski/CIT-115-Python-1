# Name: Mark Lewandowski
# Assignment: Compound Interest
# Reflection:
#   Share what you liked about this assignment?
#       I enjoyed the challenge of getting the formula to work properly.  It definately required 
#       a large amount of double checking my work to get it to function as it should.  In particular
#       I had an issue and it took me some time to see  if the issue was with my code or my interpretation 
#       of the formula.  The working towards a solutions is fun and definately provides new perspectives when
#       solving problems.
#   Share what you struggled with?
#       I struggled with an issue with the inputting of the formula and not the code.  When I was 
#       working to convert the interest rate into the proper format (divide by 100) 
#       I forgot to put in the divide by compound.  So I kept getting the wrong result.
#   Why did you have to use () on the formula to calculate FV?
#       We had to use parentheses to make sure the operations were happening in the correct
#       order and I also find beyond that it provides clarity in viewing as well. 
#   Share exactly 3 things you learned on this assignment:
#      1. I learned to work with the power operator.
#      2. Working with the order of operations and parentheses to allow a more complex calculation
#           to be calculated properly.
#      3. I used temporary print functions to check values and find out where the errors in my calculations were.

print("How much will a given amount of money be worth after a given term?\n")
fprincipal = float(input("Entering the starting principal: "))
finterestrate = float(input("Enter the annual interest rate: "))
icompound = int(input("How many times per year is the interest compounded? "))
iyears = int(input("For how many years will the account earn interest? "))

#print(f"\n{fprincipal, finterestrate, icompound, iyears}")
#print(f"{(finterestrate / 100)}")
#print(f"{((finterestrate / 100) / icompound)}")
#print(f"{(icompound * iyears)}")
#print(f"{(finterestrate / 100) / icompound ** (icompound * iyears)}")
print(f"\nAt the end of {iyears} years you will have ${fprincipal * ((1 + (finterestrate / 100) / icompound) ** (icompound * iyears)):.2f}")