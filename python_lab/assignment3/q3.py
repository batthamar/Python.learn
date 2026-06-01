#operations on student result 
marks=(8,1,6,6,7,6,8,6,7,8)

def above_avg_per():
    sum=0
    above_avg=0
    for i in marks:
        sum=sum+i
    avg=sum/len(marks)
    for i in marks:
        if i>avg:
            above_avg+=1
    return (above_avg*100)/len(marks)

def generate_frequency():
  list_items=[]
  list_result=[]
  for i in marks:
      k=0
      if i not in list_items:
       for j in marks: 
           if i==j:
            k+=1 
       list_result.append(f"{k} students scored {i} marks")
      list_items.append(i)
  return (list_result)

def sort_marks():
   list=[]
   sorted_list=[] 
   for i in marks:
       list.append(i)
   while list:
    for i in list:
        for j in list:
         if i > j:
          i=j
        sorted_list.append(i)
        list.remove(i)
   return(sorted_list)

result=above_avg_per()
print(result)
result2=generate_frequency()
print (result2)
result3=sort_marks()
print(result3)