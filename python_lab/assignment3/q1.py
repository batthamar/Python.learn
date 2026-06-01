#string compression 
def numofch(string):
    stringr=""
    y=1
    for i in range (len(string)):
       x=string[i]
       if(i<len(string)-1):
         if(x==string[i-1]):
           y=y+1
         else:
           stringr=stringr+str(y)+x
           y=1
       else:
          stringr=stringr+str(y)+x    
    print(stringr)
numofch("AABCCA")