"""
Polymorphism Challenge: Vehicle Movement System
Different vehicles implementing move() method differently
"""

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class for all vehicles"""
    
    def __init__(self, name, max_speed, fuel_type):
        self.name = name
        self.max_speed = max_speed
        self.fuel_type = fuel_type
        self.current_speed = 0
    
    @abstractmethod
    def move(self):
        """Abstract method - must be implemented by subclasses"""
        pass
    
    def start_engine(self):
        return f"🚀 {self.name} engine started!"
    
    def stop_engine(self):
        self.current_speed = 0
        return f"🛑 {self.name} engine stopped!"
    
    def __str__(self):
        return f"{self.name} (Max: {self.max_speed} km/h, Fuel: {self.fuel_type})"


class Car(Vehicle):
    """Car class implementing move() differently"""
    
    def __init__(self, name, max_speed, fuel_type, doors):
        super().__init__(name, max_speed, fuel_type)
        self.doors = doors
        self.gear = "Park"
    
    def move(self):
        if self.current_speed < self.max_speed:
            self.current_speed += 20
            self.gear = "Drive" if self.current_speed > 0 else "Park"
            return f"🚗 {self.name} is driving at {self.current_speed} km/h! (Gear: {self.gear})"
        return f"🏁 {self.name} reached maximum speed!"
    
    def honk(self):
        return "📯 Beep beep!"


class Plane(Vehicle):
    """Plane class implementing move() differently"""
    
    def __init__(self, name, max_speed, fuel_type, wingspan):
        super().__init__(name, max_speed, fuel_type)
        self.wingspan = wingspan
        self.altitude = 0
        self.is_flying = False
    
    def move(self):
        if not self.is_flying:
            self.is_flying = True
            self.altitude = 1000
            self.current_speed = 300
            return f"✈️  {self.name} is taking off! Altitude: {self.altitude} meters"
        else:
            if self.current_speed < self.max_speed:
                self.current_speed += 100
                self.altitude += 500
                return f"🌟 {self.name} is flying at {self.current_speed} km/h, Altitude: {self.altitude}m"
            return f"☁️  {self.name} is cruising at maximum speed!"
    
    def land(self):
        self.is_flying = False
        self.altitude = 0
        self.current_speed = 0
        return f"🛬 {self.name} is landing!"


class Boat(Vehicle):
    """Boat class implementing move() differently"""
    
    def __init__(self, name, max_speed, fuel_type, boat_type):
        super().__init__(name, max_speed, fuel_type)
        self.boat_type = boat_type
        self.is_docked = True
    
    def move(self):
        if self.is_docked:
            self.is_docked = False
            self.current_speed = 10
            return f"⛵ {self.name} is leaving the dock! Current speed: {self.current_speed} knots"
        else:
            if self.current_speed < self.max_speed:
                self.current_speed += 5
                return f"🚤 {self.name} is sailing at {self.current_speed} knots!"
            return f"🌊 {self.name} is sailing at full speed!"
    
    def anchor(self):
        self.is_docked = True
        self.current_speed = 0
        return f"⚓ {self.name} has dropped anchor!"


class Bicycle(Vehicle):
    """Bicycle class - human powered, different move() implementation"""
    
    def __init__(self, name, max_speed, gears):
        super().__init__(name, max_speed, "Human Power")
        self.gears = gears
        self.current_gear = 1
    
    def move(self):
        if self.current_speed < self.max_speed:
            self.current_speed += 5
            if self.current_speed > 15 and self.current_gear < self.gears:
                self.current_gear += 1
            return f"🚴 {self.name} is pedaling at {self.current_speed} km/h! (Gear: {self.current_gear})"
        return f"💨 {self.name} is going as fast as possible!"
    
    def ring_bell(self):
        return "🔔 Ring ring!"


class Rocket(Vehicle):
    """Rocket class with unique move() implementation"""
    
    def __init__(self, name, max_speed, fuel_type, stages):
        super().__init__(name, max_speed, fuel_type)
        self.stages = stages
        self.current_stage = 1
        self.in_space = False
    
    def move(self):
        if not self.in_space:
            if self.current_stage == 1:
                self.current_speed = 28000  # Orbit velocity km/h
                self.current_stage = 2
                return f"🚀 {self.name} Stage {self.current_stage-1}: Launch! Reaching {self.current_speed} km/h"
            elif self.current_stage <= self.stages:
                self.current_speed += 5000
                self.current_stage += 1
                return f"🌕 {self.name} Stage {self.current_stage-1}: Accelerating to {self.current_speed} km/h"
            else:
                self.in_space = True
                return f"🛰️  {self.name} has reached space! Orbiting at {self.current_speed} km/h"
        return f"🌟 {self.name} is cruising in space!"


def demonstrate_polymorphism():
    """Demonstrate polymorphism with different vehicle types"""
    print("\n🎯 POLYMORPHISM CHALLENGE - VEHICLE MOVEMENT SYSTEM")
    print("=" * 60)
    
    # Create different vehicle objects
    vehicles = [
        Car("Toyota Camry", 180, "Gasoline", 4),
        Plane("Boeing 747", 900, "Jet Fuel", 64.4),
        Boat("Speedboat", 50, "Diesel", "Motorboat"),
        Bicycle("Mountain Bike", 40, 21),
        Rocket("Falcon 9", 40000, "Rocket Fuel", 2)
    ]
    
    # Demonstrate polymorphism - same method, different behaviors
    for i, vehicle in enumerate(vehicles, 1):
        print(f"\n{'─'*60}")
        print(f"🚦 VEHICLE {i}: {vehicle}")
        print(f"🔧 {vehicle.start_engine()}")
        
        # Call move() multiple times to show progression
        print(f"\n📈 MOVEMENT SEQUENCE:")
        for move_attempt in range(4):
            movement = vehicle.move()
            print(f"   Move {move_attempt + 1}: {movement}")
        
        # Demonstrate unique subclass methods
        print(f"\n🎪 UNIQUE ACTIONS:")
        if isinstance(vehicle, Car):
            print(f"   {vehicle.honk()}")
        elif isinstance(vehicle, Plane):
            print(f"   {vehicle.land()}")
        elif isinstance(vehicle, Boat):
            print(f"   {vehicle.anchor()}")
        elif isinstance(vehicle, Bicycle):
            print(f"   {vehicle.ring_bell()}")
        elif isinstance(vehicle, Rocket):
            print(f"   🛸 Rocket specific systems check: All green!")
        
        print(f"🛑 {vehicle.stop_engine()}")


def demonstrate_abstract_class():
    """Show that we cannot instantiate abstract class"""
    print("\n🔒 ABSTRACT CLASS DEMONSTRATION")
    print("=" * 40)
    
    try:
        # This should raise an error
        abstract_vehicle = Vehicle("Test", 100, "Test Fuel")
        print("❌ This should not print!")
    except TypeError as e:
        print(f"✅ Correctly prevented abstract class instantiation:")
        print(f"   Error: {e}")


def vehicle_race():
    """Fun demonstration: Simulate a race between vehicles"""
    print("\n🏁 VEHICLE RACE SIMULATION")
    print("=" * 35)
    
    racers = [
        Car("Race Car", 320, "Racing Fuel", 2),
        Bicycle("Racing Bike", 60, 24),
        Boat("Racing Boat", 120, "High-Octane", "Speedboat")
    ]
    
    print("Starting race! First to reach their max speed wins!\n")
    
    race_distance = 0
    while any(racer.current_speed < racer.max_speed for racer in racers):
        race_distance += 1
        print(f"📏 Distance: {race_distance} km")
        
        for racer in racers:
            if racer.current_speed < racer.max_speed:
                movement = racer.move()
                print(f"   {movement}")
                
                # Check for winner
                if racer.current_speed >= racer.max_speed:
                    print(f"🎉 {racer.name} has finished the race!")
        
        print()  # Empty line for readability
        
        # Safety break to prevent infinite loop
        if race_distance > 20:
            print("🏳️  Race called due to distance limit!")
            break


# Main execution function
if __name__ == "__main__":
    print("🏆 OBJECT-ORIENTED PROGRAMMING: POLYMORPHISM CHALLENGE")
    print("=" * 65)
    
    # Demonstrate abstract class concept
    demonstrate_abstract_class()
    
    # Main polymorphism demonstration
    demonstrate_polymorphism()
    
    # Bonus: Fun race simulation
    vehicle_race()
    
    # Summary
    print(f"\n{'🎊' * 30}")
    print("POLYMORPHISM CHALLENGE SUMMARY:")
    print(f"✅ Created abstract Vehicle class with move() method")
    print(f"✅ Implemented 5 different vehicle types with unique move() behaviors")
    print(f"✅ Demonstrated polymorphism - same method, different results")
    print(f"✅ Showed abstract class enforcement")
    print(f"✅ Added interactive race simulation")
    print(f"{'🎊' * 30}")
    
    # Display class hierarchy
    print(f"\n📚 CLASS HIERARCHY:")
    vehicles = [Car, Plane, Boat, Bicycle, Rocket]
    for vehicle_class in vehicles:
        print(f"   {vehicle_class.__name__} → Vehicle")
