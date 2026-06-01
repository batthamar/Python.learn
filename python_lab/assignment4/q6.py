#functions
data=[1,2,3,4,5,6,7,8,9,10,11]
even_list=[]
odd_list=[]

def even_function(data):
    for i in data:
       if i%2==0:
           even_list.append(i)
def odd_function(data):
    for i in data:
        if i%2!=0:
            odd_list.append(i)
def sum(list):
    sum=0
    for i in list:
        sum=sum+i
    return sum
even_function(data)
odd_function(data)
print(f"the sum of even list is {sum(even_list)}")
print(f"the sum of odd list is {sum(odd_list)}")

    