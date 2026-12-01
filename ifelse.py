#1.find smallest
num1=15
num2=20
if(num1<num2):
    print(num1)
else:
    print(num2)

#2.find Largest
num1=25
num2=56
if(num1>num2):
    print(num1)
else:
    print(num2)

#3.Absolute
N=int(input("Enter a number: "))
if N<0:
   print(-N)
else:
   print(N)

#4.Odd or even
N=int(input("Enter a number:"))
if N%2==0:
    print("Even")
else:
    print("Odd")
    
#5.Multiple of 5
N=int(input("Enter a number"))
if N%5==0:
    print("It is a multiple of 5")
else:
    print("It is not a multiple of 5")

#6.Multiple of 10
N=int(input("Enter a number"))
if N%10==0:
    print("It is a multiple of 10")
else:
    print("It is not a multiple of 10")

#7.Two digit number
N=int(input("Enter a number: "))

if N>=10:
    print("Two digit number")
else:
    print("Not a two digit number")


#8. Three digit number
N=int(input("Enter a number: "))

if N>=100:
    print("Three digit number")
else:
    print("Not a three digit number")

#9.Ends with 0
N=int(input("Enter a number: "))
if N%10==0:
    print("Ends with 0")
else:
    print("Does not ends with 0")

#10.Square comparison
N=int(input("Enter a number: "))
if N*N < 50:
    print("Below 50")
else:
    print("Above 50")

#11.Differrence comparison
N1=int(input("Enter a number :"))
N2=int(input("Enter a number :"))
if N1-N2==0:
    print("Difference is zero")
else:
    print("Differnce is not zero")

#12.Result
mark=int(input("Enter student mark: "))
if(mark>=50):
         print("Pass")
else:
    print("Fail")

#13.Ends with 0
N=int(input("Enter a number: "))
if N%10==0:
    print("Divisile by 10")
else:
    print("Not divisible by 10")

#14.Biggest digit
N=int(input("Enter a two digit number: "))
divisor=N/10
remainder=N%10
if(divisor>remainder):
      print(divisor)
else:
    print(remainder)

#15.Exam difficulty
n=int(input("Enter exam choices: "))
if n==1:
    print("The exam will be Easy")
else:
    print("The exam will be Difficult")

#16.Permission to play
value=int(input("Enter the value: "))
if value==1:
    print("You can go out and play")
else:
    print("You cannot go out and play")

#17.Square or rectangle
length=int(input("Enter the length: "))
breadth=int(input("Enter the breadth: "))
if length==breadth:
    print("Square")
else:
    print("Rectangle")

'''#18.Uppercase ASCII value
N=int(input("Enter a number: "))
if N<=65 and N>=90:
    print("Upper Alphabet")
else:
    print("Not a Upper alphabet")'''










































    
