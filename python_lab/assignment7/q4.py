#shapes
class shape():
    def __init__(self,color):
        self.color=color
        print()
class rectangle(shape):
    def __init__(self,color,length,breadth):
        shape.__init__(self,color)
        self.length=length
        self.breath=breadth
    def calc_area(self):
        area=self.length*self.breath
        return area
class triangle(shape):
    def __init__(self,color,base,height):
        shape.__init__(self,color)
        self.base=base
        self.height=height
    def calc_area(self):
        area=(self.base*self.height)/2
        return area
r=rectangle("green",5,3)
area_r=r.calc_area()
print (area_r)
t=triangle("green",5,3)
area_t=t.calc_area()
print (area_t)
