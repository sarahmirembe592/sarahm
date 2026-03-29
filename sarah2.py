#Write down steps, each with a statement that one can follow and use to calculate someone's net pay after tax .

# Net pay is the amount of money an employee takes home after all deductions e.g tax, are removed from the gross pay.
#ie net_pay = salary - tax
#e.g An employee works at a vet drugshop and earns a gross pay of  1000000 UGX monthly , the Government deducts a tax of 0.15 .
# Calculate the employee's netpay.
#Let's try it and see below
#here our gross_pay is 1000000
def gross_pay():
    return 1000000
#Return is used to send a value from a function back to where it was called. And we return once in the function
#and it's reusable
def tax():
# Below we are calculating 15% of the gross_pay and returns it.    
    return gross_pay()*0.15
print(tax()) 
#150000.0 is our tax   

def net_pay():
    print(gross_pay() - tax())

net_pay()  
# That's to say 850000.0 is our net_pay
