#1.Count characters
count =0
a="hello world"

for i in a:
    count+=1

print(count)

#2.Reverse String
a="python"
print(a[::-1])

#3.Palindrome String
a="madam"
if a==a[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")


#4.Count vowels
a="Interview"
count=0
for i in a:
    if  i=='a' or  i=='e' or  i=='i' or  i=='o' or  i=='u' or i=='A' or  i=='E' or  i=='I' or  i=='O' or  i=='U' :
        count+=1

print(count)  

#5.Count Consonants
a="coding"
count=0
for i in a:
    if  i=='a' or  i=='e' or  i=='i' or  i=='o' or  i=='u' or i=='A' or  i=='E' or  i=='I' or  i=='O' or  i=='U' :
        pass
    else:
        count+=1
print(count)


#6.Count Digit
a="py123th4"
count=0
for i in a:
    if(i.isdigit()):
        count+=1
print(count)

#7.Count Spaces
a="Python is fun"
count=0
for i in a:
   if(i.isspace()):
     count+=1
print(count)

#8.Character Occurence
a="banana"
print(a.count("a"))

#9.Remove spaces
a="p y t h o n"
#a="".join(a.split())
a=a.replace(" ","")
print(a)

#10.Swap case
a="PyThOn"
print(a.swapcase())

#11.Count words
count=0
a="Data Structures and algorithm"
for i in a:
   if i.isspace():
    count+=1
print(count+1)

#12.Find the longest word
sentence = "Machine learning is powerful"

words = sentence.split()

longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

print(longest)



#13.Remove duplicates inn string
a="programming"
res=""
for word in a:
    if word not in res:
        res+=word
print(res)

#14.Character Frequency
a="code"
freq={}
for ch in a:
    if ch  in freq:
        freq[ch]+=1
    else:
        freq[ch]=1
print(freq)


    
