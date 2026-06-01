#translator 
srcstr="abc"
dststr="mno"
string="abcdefghi"
temp=""
result="mnoghi"
for i in range (len(string)):
    if string[i] not in srcstr:
        temp+=string[i]
        continue
    for j in range (len(srcstr)):
        
        if srcstr[j]==string[i]:
           if j<len(dststr):
              temp+=dststr[j]
string=temp
print(string)
