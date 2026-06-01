#air line 
source=input("Enter your arrival place ")
destination=input("Enter your destination place ")
no_of_passengers=input("Enter the number of passengers ")
for i in range (1,int(no_of_passengers)+1):
    print("AI:"+source[:3].upper()+":"+destination[:3].upper()+":10"+str(i))

