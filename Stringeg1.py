
example=input("Enter a something: ")
alp_count=0
num_count=0
space_count=0
sym_count=0
for i in  example:
    if i.isalpha():
        alp_count+=1
    elif i.isdigit():
        num_count+=1
    elif i.isspace():
        space_count+=1
    else:
        sym_count+=1
print("No of alphabets in the given sentence:",alp_count)
print("No of digits in the given sentence:",num_count)
print("No of space in the given sentence:",space_count)
print("No of special characters in the given sentence:",sym_count)

