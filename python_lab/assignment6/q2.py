#vowels counter
with open ("file.txt","r") as f :
    line=f.read()
j=0
k=0
l=0
for i in line:
    l+=1
    if i.isalpha():
       k+=1
       if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
           j+=1    
print(f"total vowels are {j}")
print(f"total consonants are  {k-j}")
