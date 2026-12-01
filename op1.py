#1.Shopping Bill
shirt=800
shoe=1200
discount=150
price=(shirt+shoe)-discount
print(price)

#2.Movie TicketCalculation
ticket_price=180
family_members=eval(input("How many tickets u need?"))
price=180*family_members
print("Ticket price is ",price)

#3.Employee Salary
salary=25000
bonus=3500
deduction=1500
print("Final salary is ",salary+bonus-deduction) 

#4.Bill Sharing
bill=2400
print("Each pay ",2400/4)

#5.Pizza Sharing
slice=25
friends=5
print(slice/friends)

#6.Mins to Hours
mins=180
print("Movie lasts ",mins/60,"hrs")

#7.Mark Calculation
Eng=85
Math=90
Sci=80
print("Total Marks",Eng+Math+Sci)

#8.Electricity  Bill
units=250
print("Electricity Bill is",units*6)

#9.Age Calculation
curr_year=2026
born_year=2005
print("Age is",curr_year-born_year)

#10.Simple Interest
principal=50000
rate=6
time=2
print("SI is",(principal*rate*time)/100)

#11.ATM
total_amount=10000
withdraw=3750
print("Balance is",total_amount-withdraw)

#12.ATM Note Calculation
amount=4750
print("Total 500 notes", 4750//500)

#13.Wallet
wallet=500
recharge=249
datapack=99
print("Remaining Balance is",wallet-(recharge+datapack))

#14.Discount Cslculstor
laptop=60000
discount=10
print("Final price",(laptop)-laptop*(discount/100))

#15.Travel
speed=60
time=4
distance=speed*time
print(distance)

#16.Temperature Connvertion
celsius=int(input("ennter celsius: "))
fahrenhiet=(celsius/9*5)+32
print(fahrenhiet)

#17.odd or even
rollno=int(input("Enter Roll No: "))
if rollno%2==0:
    print("Even")
else:
    print("odd")

#18.Compare product price
amazon=24999
flipkart=23999
if(amazon<flipkart):
    print("smszon is cheaper")
elif(flipkart<amazon):
     print("flipkart is cheaper")
else:
    print("Both are equal")

#19.Student Eligibility
marks=int(input("Enter marks: "))
attendence=int(input("Enter attendence: "))
if marks>=75 and attendence>=40:
    print("Student Eligibile")
else:
    print("Student not eligible")

#20.Online Shopping offer
amount=2500
membership=True
if amount>=2000 and membership:
    print("Discount is available")
else:
    print("Discount is not available")
    























