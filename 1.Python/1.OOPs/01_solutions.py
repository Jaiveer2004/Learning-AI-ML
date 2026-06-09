# class Car:
#   # A type of constructor, not typically a constructor but used to initialize an object
#   # Instance variables are declared inside the __init__
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def full_name(self):
#     return f"{self.brand} {self.model}"
  
# Example of Encapsulation:
# Making the "model" attribute private
class Car:
  # Class Variable (Static)
  total_car = 0

  def __init__(self, brand, model):
    # The double underscore makes the field private
    self.__brand = brand
    self.__model = model
    Car.total_car += 1

  def get_model(self):
    return self.model
  
  # By using @property, we can make this attribute read-only
  @property
  def get_brand(self):
    return self.model

  def full_name(self):
    return f"{self.__model} {self.__brand}"
  
  def fuel_type(self):
    return "Petrol or Diesel"
  
  # Static Method:
  @staticmethod # These are known as decorators
  def general_desc():
    return "Cars have 4 wheels"

# Inheritance
class ElectricCar(Car):
  def __init__(self, brand, model, battery_size):
    # To Access the parent class initializer
    super().__init__(brand, model)
    self.battery_size = battery_size

  def full_name(self):
    return super().full_name() + " with battery size: " +  self.battery_size 

  # Polymorphism
  def fuel_type(self):
    return "Electric Charge"

my_car = Car("Toyota", "Corolla")
# print(my_car.brand)
# print(my_car.model)

my_new_car = Car("Tata", "Safari")
details = my_new_car.full_name()
# print(details)

my_tesla = ElectricCar("Tesla", "Model S", "85kWh")
# print(my_tesla.model)
# print(my_tesla.full_name())

# print(Car.total_car)
# print(Car.general_desc())

# print(isinstance(my_tesla, Car))
# print(isinstance(my_tesla, ElectricCar))

# Multiple Inheritance
class Battery:
  def battery_info(self):
    return "This is Battery."

class Engine:
  def engine_info(self):
    return "This is Engine"

class ElectricCarTwo(Battery, Engine, Car):
  pass

my_new_tesla = ElectricCarTwo("Tesla", "Model S")
print(my_new_tesla.battery_info())
print(my_new_tesla.engine_info())