def check_return(days):

if days<=7 and days>=0:
    result "Eligible"

else:
    result "NOt Eligible"

    name=input("Enter customer name:")
    product=input("Enter product name:")
    days=int(input("Enter days since delivery:"))

    result=check_return(days)

    print("Customer:",customer)
    print("Product:",product)
    print("Eligibility:",result)


