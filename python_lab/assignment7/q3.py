#apparel shop
import random

class apparel():
    def __init__(self,price,item_type):
     self.item_id=item_type+str(random.randint(100,999))
     self.counter=100
     self.taxed_price=price+price/20   

class cotton(apparel):
    def calculate_price(self):
      self.discount_price=self.taxed_price-self.taxed_price/10
      final_price=self.discount_price+self.discount_price/20
      print(final_price)
    def get_discount(self):
       discount=self.taxed_price/10

class silk(apparel):
    def calculate_price(self):
      final_price=self.taxed_price+self.taxed_price/10
      print(final_price)
    def get_points(self):
      if self.taxed_price>10000:
         points=10
      else:
         points=3
      print(points)

c=silk(100000,"s")
c.calculate_price()
c.get_points()
