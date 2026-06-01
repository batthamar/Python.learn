#list concatination 
list1=['A', 'app','a', 'd', 'ke', 'th', 'doc', 'awa']
list2=['y','tor','e','eps','ay','','le','n']
output=""
result=[]
for i in range (len(list1)):  
   string=list1[i]+list2[-i-1]
   result.append(string)
j=" ".join(result)
print(j)
