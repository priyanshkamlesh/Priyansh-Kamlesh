"""Create Abstract class Vehicle with: (4 Marks)
• Abstract methods: start(), stop(), fuel_type()
Create 3 child classes:
• Car → 'Car started' / 'Petrol'
• Bike → 'Bike started' / 'Petrol'
• Tesla → 'Tesla started' / 'Electric'
Create objects and call all methods."""""

from abc import ABC, abstractclassmethod

class Vehicle(ABC):
    @abstractclassmethod
    def start(self):
        pass

    @abstractclassmethod
    def stop(self):
        pass

    @abstractclassmethod
    def fuel_type(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car Started")
    
    def stop(self):
        print("Car Stopped")
    
    def fuel_type(self):
        print("Petrol")

class Bike(Vehicle):
    def start(self):
        print("Bike Started")
    
    def stop(self):
        print("Bike Stopped")
    
    def fuel_type(self):
        print("Petrol")

class Tesla(Vehicle):
    def start(self):
        print("Tesla Started")
    
    def stop(self):
        print("Tesla Stopped")
    
    def fuel_type(self):
        print("Electric")

car = Car()
bike = Bike()
tesla = Tesla()

for vehicle in (car , bike , tesla):
    vehicle.start()
    vehicle.stop()
    vehicle.fuel_type()
