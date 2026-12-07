# Patrick Farrow
# 12/6/2026
# P5LAB
# Using user-defined functions


import random

# Function to calculate and display change
def disperse_change(change):

    # Convert dollars to cents
    change = round(change * 100)

   
    # Calculate dollars
    num_dollars = change // 100
    change = change - (num_dollars * 100)

    # Calculate quarters
    num_quarters = change // 25
    change = change - (num_quarters * 25)

    # Calculate dimes
    num_dimes = change // 10
    change = change - (num_dimes * 10)

    # Calculate nickels
    num_nickels = change // 5
    change = change - (num_nickels * 5)

    # Calculate pennies
    num_pennies = change

    if num_dollars > 0:
        if num_dollars == 1:
            print(f"{num_dollars} dollar")
        else:
            print(f"{num_dollars} dollars")

    if num_quarters > 0:
        if num_quarters == 1:
            print(f"{num_quarters} quarter")
        else:
            print(f"{num_quarters} quarters")

    if num_dimes > 0:
        if num_dimes == 1:
            print(f"{num_dimes} dime")
        else:
            print(f"{num_dimes} dimes")

    if num_nickels > 0:
        if num_nickels == 1:
            print(f"{num_nickels} nickel")
        else:
            print(f"{num_nickels} nickels")

    if num_pennies > 0:
        if num_pennies == 1:
            print(f"{num_pennies} penny")
        else:
            print(f"{num_pennies} pennies")


            # Main function
def main():

    # Generate random purchase amount
    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"You owe ${amount_owed:.2f}")

    # Ask customer for payment
    cash_paid = float(input("How much cash will you put into the self-checkout? $"))

    # Calculate change owed
    change_owed = cash_paid - amount_owed

    if change_owed < 0:
        print("Insufficient payment. Please enter enough money.")
    else:
        print(f"Change owed: ${change_owed:.2f}")

        # Call change dispensing function
        disperse_change(change_owed)


# Call main function
if __name__ == "__main__":
    main()
