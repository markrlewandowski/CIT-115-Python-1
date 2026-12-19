# Name: Mark Lewandowski
# Assignment: Paint Estimator
# Reflection: Share what you likes about this assingment?
#   Share what you struggled with?
#   Explain in your own words what a function is and how to code and use one?
#   In your own words share 2 reasons why you should code functions:
#   1.
#   2.

# Main function to request inputs and do calculations
def main():
    fSqFtWallML = getFloatInput(input("Enter the Square Feet of the wall: "))
    print(fSqFtWallML)
    fPaintPrice =  getFloatInput(input("Enter Paint Price: "))
    print(fPaintPrice)
    fFtPerGalML = getFloatInput(input("Enter Feet per Gallon of Paint: "))
    print(fFtPerGalML)
    fLaborPerGalML = getFloatInput(input("Enter Labor Hours per Gallon: "))
    print(fLaborPerGalML)
    fPaintLbrPriceML = getFloatInput(input("Enter Painting Labor per Hour Charge: "))
    print(fPaintLbrPriceML)
    sStateML = input("Enter State job is in: ")
    print(sStateML)
    fSalesTax = float(getSalesTax(sStateML))
    print(fSalesTax)
    sCustomer = input("Customer's Last Name: ")
    print(sCustomer)
    
# Function to string input and convert to float for calculation use
def getFloatInput(value):
    while True:
        try:
            value = float(value)
            if value > 0:
                break
            print("Number must be greater than zero.")
        except ValueError:
            print("Value must be a positive number.")

        value = input("Please enter a positive number: ")
    return value
        


# Function to get gallons of paint needed
#def getGallonsOfPaint(iGalsPaintML):

# Function to get the Labor hours to paint the walls
#def getLaborHours(fLaborHoursML):

# Function to get the cost paint the wall
#def getLaborCost(fLaborCostML):

# Function to return Paint Cost for the walls
#def getPaintCost(fPaintCostML):

# Function to take the State input and select the tax rate
def getSalesTax(value):
    value = str.upper(value)
    print(value)

    if value == "CT":
        return float("0.06")
    elif value == "MA":
        return float("0.0625")
    elif value == "ME":
        return float("0.085")
    elif value == "RH":
        return float(.07)
    elif value == "VT":
        return float(0.06)
    else:
        return float (0)


# Function to take all calculated values and output the Costs to screen and file
#def showCostEstimate(fFinalCostML):

main()