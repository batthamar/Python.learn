#poem
poem=("If I can stop one heart from breaking,\nI shall not live in vain,\nIf I can ease one life the aching,\nOr cool one pain,\nOr help one fainting robin\nUnto his nest again,\nI shall not live in vain.\n")
def v_counter():
    c=0
    for i in poem :
        if i=="v":
            c+=1
    print(c)
def single_line(poem):
    list=poem.split("\n")
    poem=""
    for i in range(0,len(list)):
       poem=poem+list[i]     
    print(poem)
def replace(poem):
    list=poem.split("ch")
    poem=""
    for i in range(0,len(list)-1):
       poem=poem+list[i]+"Ch"
    poem=poem+list[-1]
    list=[]
    list=poem.split("co")
    poem=""
    for i in range(0,len(list)-1):
       poem=poem+list[i]+"Co"
    poem=poem+list[-1]
    print(poem)
def addition(poem):
    n="**"
    list=poem.split("ai")
    poem=""
    for i in range(0,len(list)-1):
       poem=poem+list[i]+"ai"+n
    poem=poem+list[-1]
    list=[]
    list=poem.split("hi")
    poem=""
    for i in range(0,len(list)-1):
       poem=poem+list[i]+"hi"+n
    poem=poem+list[-1]
    print(poem)
v_counter()
single_line(poem)
print("\n")
replace(poem)
addition(poem)
