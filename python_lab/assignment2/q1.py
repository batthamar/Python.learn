# to find number of days in a month 
month=input("enter the month ")
if (month=="january"or month=="1"):
    print("There are %d days"%31)
elif(month=="february"or month=="2"):
    year =int(input("enter the year "))
    if (( year%4 == 0 and year%100 != 0 ) or (year%400 == 0)):
        print("There are %d days"%29)
    else:
        print("There are %d days"%28)
elif(month=="march"or month=="3"):
    print("There are %d days"%31)
elif(month=="april"or month=="4"):
    print("There are %d days"%30)
elif(month=="may"or month=="5"):
    print("There are %d days"%31)
elif(month=="june"or month=="6"):
    print("There are %d days"%30)
elif(month=="july"or month=="7"):
    print("There are %d days"%31)
elif(month=="august"or month=="8"):
    print("There are %d days"%31)
elif(month=="september"or month=="9"):
    print("There are %d days"%30)
elif(month=="october"or month=="10"):
    print("There are %d days"%31)
elif(month=="november"or month=="11"):
    print("There are %d days"%30)
elif(month=="december"or month=="12"):
    print("There are %d days"%31)
else:
    print("invalid month is entered")

    