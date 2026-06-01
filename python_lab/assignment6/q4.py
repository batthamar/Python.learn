#lower caseline selector 
line_low=""
with open("Demo.txt","r") as f:
    line=f.readlines()
for i in line:
    if i[0].islower():
        line_low+=i
with open("Demo2.txt","w") as f:
    f.write(line_low)
