#patient
list=[101,"O",102,"E",302,"P",305,"P",401,"E",656,"O",987,"E"]
specialist={"Orthopedics":0,"ENT":0,"Pediatrics":0}
for i in range  (1,len(list),2):
    if list[i]=="O":
        specialist["Orthopedics"]+=1
    if list[i]=="P":
        specialist["Pediatrics"]+=1
    if list[i]=="E":
        specialist["ENT"]+=1
MAX=max(specialist,key=specialist.get)
print(MAX)
