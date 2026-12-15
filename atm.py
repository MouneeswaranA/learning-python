#ATM
'''print("--------------------------ATM-------------------------------------")
total=0
username="Mu"
password="mn@123"
n=3
while n>0:
    uname=input("enter your username:")
   
    if username==uname:
        m=3
        while m>0:    
            pword=input("enter your password:")

            if password==pword:
                print("1.Deposit")
                print("2.Withdraw")
                print("3.Check Balance")
                print("4.Exit")
                op=int(input("Enter your option (ex:1,2,3,4) : "))
                while op!=4 :

                    if op==1:
                        deposit=int(input("Enter the amount you deposit:"))
                        print(deposit,"is deposited")
                        total+=deposit
                        print("Total Balance :" ,total)
                        op=int(input("Enter your option (ex:1,2,3,4) : "))
        
                    elif op==2:
                        withdraw=int(input("Enter the amount you withdraw:"))
                        print(withdraw,"is withdrwaed")
                        total-=withdraw
                        print("Total Balance :" ,total)
                        op=int(input("Enter your option (ex:1,2,3,4) : "))
        
                    elif op==3:
                        print("Total Balance :" ,total)
                        op=int(input("Enter your option (ex:1,2,3,4) : "))

                
        
                    else:
                        print("choose only the given option 1/2/3/4")
               
                n=0
                
       
            
            m-=1

            

    n-=1
    
        

print("Thank you")
'''

# ATM
print("--------------------------ATM-------------------------------------")

total = 0
username = "Mu"
password = "mn@123"

n = 3

while n > 0:
    uname = input("Enter your username: ")

    if username == uname:

        m = 3
        while m > 0:
            pword = input("Enter your password: ")

            if password == pword:
                print("\nLogin successful!")

                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. Exit")

                op = int(input("Enter your option: "))

                while op != 4:

                    if op == 1:
                        deposit = int(input("Enter the amount to deposit: "))

                        if deposit > 0:
                            total += deposit
                            print(deposit, "is deposited")
                            print("Total Balance:", total)
                        else:
                            print("Enter a valid amount")

                    elif op == 2:
                        withdraw = int(input("Enter the amount to withdraw: "))

                        if withdraw > 0 and withdraw <= total:
                            total -= withdraw
                            print(withdraw, "is withdrawn")
                            print("Total Balance:", total)
                        else:
                            print("Insufficient balance or invalid amount")

                    elif op == 3:
                        print("Total Balance:", total)

                    else:
                        print("Choose only 1/2/3/4")

                    op = int(input("Enter your option: "))

                print("Thank you for using ATM!")
                n = 0
                break

            else:
                m -= 1
                print("Incorrect password!")
                print("Remaining password attempts:", m)

        if m == 0:
            print("Too many incorrect password attempts!")
            n = 0

    else:
        n -= 1
        print("Incorrect username!")
        print("Remaining username attempts:", n)

if n == 0:
    print("Thank you")

    

    

'''    
print("1.Deposit")
print("2.Withdraw")
print("3.Check Balance")
print("4.Exit")
op=int(input("Enter your option (ex:1,2,3,4) : "))
while op!=4 :

    if op==1:
        deposit=int(input("Enter the amount you deposit:"))
        print(deposit,"is deposited")
        total+=deposit
        print("Total Balance :" ,total)
        op=int(input("Enter your option (ex:1,2,3,4) : "))
        
    elif op==2:
        withdraw=int(input("Enter the amount you withdraw:"))
        print(withdraw,"is withdrwaed")
        total-=withdraw
        print("Total Balance :" ,total)
        op=int(input("Enter your option (ex:1,2,3,4) : "))
        
    elif op==3:
        print("Total Balance :" ,total)
        op=int(input("Enter your option (ex:1,2,3,4) : "))
        
    else:
        print("choose only the given option 1/2/3/4")
'''
