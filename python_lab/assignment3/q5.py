def check_anagram(string1,string2):
    if(sorted(string1)==sorted(string2)):
           for i in range (0,len(string1)) :
               if(string1[i]==string2[i]):
                 return False
           return True
    return False
        
result=check_anagram("ext","ate")
print(result)
