#common characters between two strings
def compare():
    yo=input("enter first string ")
    yoyo=input("enter secound string ")
    samech=set()
    for i in range (0,len(yo)):
     for j in range(0,len(yoyo)):
      if(yo[i]==yoyo[j]):
         
          samech.add(yo[i])
    if (samech):
     
      return f"the comman elements are {samech}"
    else:
       return -1
result=compare()
print(result)

