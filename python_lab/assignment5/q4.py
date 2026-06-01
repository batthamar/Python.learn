#spell checker
dict={"THEIR": "THEIR", "BUSINESS": "BISINESS","WINDOWS":"WINDMILL","WERE":"WEAR","SAMPLE":"SAMPLE"}

def find_correct(dict):
   list=[]
   key_list=[]
   value_list=[]
   right=0
   worng=0
   almost_right=0
   for i in dict.keys():
       key_list.append(i)
   for i in dict.values():
       value_list.append(i)
   for i in range (len(key_list)):
    j=0
    for k in range (len(key_list[i])):
        if key_list[i][k] != value_list[i][k]:
            j+=1
    if j==0:
        right+=1
        
    elif j >0 and j<2:
        almost_right+=1
    else:
        worng+=1
   
   list.append(right)
   list.append(almost_right)
   list.append(worng)
   print(list)
find_correct(dict)
