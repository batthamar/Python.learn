#dictionary 
string=["yoyoyoyo", "yoyoyoyoyoyoyoyoyo", "yo"]
my_dict={}
list=[]
l=1
for i in string: 
    k=0
    for j in i:
        k+=1
    my_dict[f"string {l}"] = k
    l+=1 
print(my_dict)
