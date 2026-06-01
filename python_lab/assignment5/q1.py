#tuple
tuple_data=("yo", "hi", "yoyo",1,13,12,10, True,False,1.1,5.1,7.2)
int_list=[]
float_list=[]
str_list=[]
bool_list=[]

for i in tuple_data:

  if type(i)==int:
     int_list.append(i)
  if type(i)==float:
     float_list.append(i)
  if type(i)==str:
     str_list.append(i)
  if type(i)==bool:
    bool_list.append(i)

bool_list=tuple(sorted(bool_list))
int_list=tuple(sorted(int_list))
float_list=tuple(sorted(float_list))
str_list=tuple(sorted(str_list))

tuple_big=(bool_list,int_list,float_list,str_list)
print(tuple_big)
