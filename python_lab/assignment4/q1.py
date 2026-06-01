# list cancatination
spamlist = ['apples', 'bananas', 'tofu', 'cats']
string=""
def cancatination(spam):
    temp=spam[-1]
    spam.remove(spam[-1])
    spam.append("and")
    spam.append(temp)
    print(spam)

for i in range (0,len(spamlist)) :
    if(i==0):
      string=spamlist[i]
    elif(i==len(spamlist)-1):
        string=string+" and "+spamlist[i]
    else:
        string=string+","+spamlist[i]
print(string)