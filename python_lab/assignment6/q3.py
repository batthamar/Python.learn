#paragraph swap
with open ("file.txt","r") as f:
    line=f.readlines()
j=0
for i in line:
    j+=1
j=j/2
line_end=line[:int(j)]
line_start=line[int(j):]
with open ("file.txt","w") as f:
    for i in line_start:
        f.write(i)
    f.write("\n")
    for i in line_end:
        f.write(i)
        