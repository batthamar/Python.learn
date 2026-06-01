#course instructor
list_eligible =[]
class teacher:
    def check_eligibility(cls): 
        list_teacher=[{"name":"joti","skills":["c","c++","python"],"experince":4,"feedback":4.7},
                      {"name":"tannu","skills":["c++","python"],"experince":1,"feedback":4}]
        for i in list_teacher:
            if i["experince"]>=3 and i["feedback"]>=4.5 or i["experince"]>=1 and i["feedback"] >=4: 
                print (f"{i["name"]} is eligibal")
                print ("the known cources are => ")
                list_eligible.append(i)
                for j in i ["skills"]:
                    print(j)
                return True
            else :
                print (f"{i["name"]} is not eligibal")
                return False
    def allocate_course(cls,technology):
        for i in list_eligible:
            for j in i ["skills"]:
                    if j==technology:
                        print(f"{i["name"]} is allocated with {technology}")
                        return True         
        print("nup")
        return False
t=teacher()
t.check_eligibility()
t.allocate_course("python")
