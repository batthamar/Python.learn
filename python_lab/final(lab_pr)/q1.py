#order reverse
sentance = "a quick clever fox run over a lazy dog"
print(sentance)
list=sentance.split(" ")
list2=[]
for i in list:
   temp=""
   for j in range(len(i)-1,-1,-1):
    temp=temp+(i[j])
   list2.append(temp)
sentance=""
for i in list2:
  sentance=sentance+i+" "
print(sentance)