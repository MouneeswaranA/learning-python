#1.first n natural numbers

n=int(input("Enter a number:"))
for i in range(1,n+1):
    print(i)

#2.First n even natural numbers+

n=int(input("Enter a number:"))
for i in range(2,n+1,2):
    print(i)

#3.Find n odd number

n=int(input("Enter a number:"))
for i in range(1,n+1,2):
    print(i)

#4.First n multiple of 3

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(i%3==0):
        print(i)

#5.First n multiple of 5

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(i%5==0):
        print(i)

#6.First n multiple of 2

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(i%2==0):
        print(i)

#7.First n multiple of 2 or 3

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(i%2==0) or (i%3==0):
        print(i)

#8.First n multiple of 2 or 5 or 7

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(i%2==0) or (i%5==0) or (i%7==0):
        print(i)

#9.First n multiple of 3 or 5 or 7

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(i%3==0) or (i%5==0) or (i%7==0):
        print(i)
       

#10.Find the sum of all integer
sum=0
n=int(input("Enter a number:"))
while(n>0):
    digit=n%10
    sum+=digit
    n=n//10
print(sum)

#11.Count the number of digits
count=0
n=int(input("Enter a number:"))
while(n>0):
    n=n//10
    count+=1
print(count)


#12. Find factors of n
n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(n%i==0):
        print(i)

#13. count factors of n
count=0
n=int(input("Enter a number:"))
for i in range(1,n+1):
    if(n%i==0):
        count+=1
print(count)

#14.Prime number check
count=2
n=int(input("Enter a number:"))
for i in range(2,n//2):
    if n%i==0:
        count+=1

if count>2:
    print("Not a prime number")
else:
    print("Prime number")


#15.Print all prime upto N
n = int(input("Enter the value of n: "))
for num in range(2, n + 1):
    count=0
    for i in range(1, num + 1):
        if num%i == 0:
            count+=1

    if count==2:
        print(num,end=" ")
        
#16.Greatest common factor
a=int(input("Enter a num1:"))
b=int(input("Enter a num2:"))
for i  in range(min(a,b),0,-1):
    if (a%i==0) and (b%i==0):
        print(i)
        break

#17.Common factor
a=int(input("Enter a num1:"))
b=int(input("Enter a num2:"))
for i  in range(1,min(a,b)):
    if (a%i==0) and (b%i==0):
        print(i)
    

#18.Fibonacci series
n=int(input("Enter a number:"))
for i in range(0,n//2):
    print(i+(i+1),end=" ")


#19.Factorial
fac=1
n=int(input("Enter a number:"))
for i in range(n,0,-1):
    fac*=i
print(fac)


#20.Sum of even or odd
evensum=0
oddsum=0
n=int(input("enter a number:"))
for i in range(1,n+1):
    if i%2==0:
        evensum+=i
    else:
        oddsum+=i
print(oddsum)
print(evensum)

#21.Armstrong number
n=int(input("Enter a number:"))
n1=n
n2=n
digit=0
total=0
while n>0:
    n//=10
    digit+=1

while n1>0:
    r=n1%10
    square=r**digit
    total+=square
    n1//=10
if n2==total:
    print("Armstrong")
else:
    print("Not a armstrong")
    


#22.Pattern

for i in range (1,6):
    print(i*"*")

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
        








    

