# to display the pattren of numbers
numarray=[]
x=1
for i in range(0,7):
        if(i<4):
         numarray.append(x)
         x+=1
        else:
          numarray.pop(-1)
        print(numarray)
        