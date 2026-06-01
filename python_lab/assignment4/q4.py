#operations on two numbers
num1=10
num2=99
list=[]
for i in range(num1,num2+1):
    if (int(str(i)[0])+int(str(i)[1]))%3==0 or i % 5 == 0:
        list.append(i)
if list==[]:
    print("-1")
print(list)
