#create a class
class Vehicle:
   #constructor
   def __init__(self,name,max_speed,mileage):
      self.name=name
      self.max_speed=max_speed
      self.mileage=mileage
#child class
class Bus(Vehicle):
   pass # inherit everything from parent class
#object-child class
obj=Bus("Diens" ,200,93)
print("Bus name: ",obj.name)
print("Bus maximum speed: ",obj.max_speed)
print("Bus mileage: ",obj.mileage)