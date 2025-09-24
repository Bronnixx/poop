"""
Superhero Class System - Object Oriented Programming Assignment
Demonstrating Inheritance, Polymorphism, and Encapsulation
"""

class Superhero:
    """Base class representing a generic superhero"""
    
    # Class attribute - shared by all instances
    universe = "Marvel/DC Comics Universe"
    total_heroes = 0
    
    def __init__(self, name, secret_identity, powers, strength_level):
        # Instance attributes - unique to each object
        self._name = name  # Encapsulated with underscore
        self._secret_identity = secret_identity
        self.powers = powers
        self.strength_level = strength_level
        self._health = 100  # Private attribute
        
        Superhero.total_heroes += 1
        self.hero_id = Superhero.total_heroes
    
    # Getter methods (encapsulation)
    def get_name(self):
        return self._name
    
    def get_secret_identity(self):
        return self._secret_identity
    
    def get_health(self):
        return self._health
    
    # Setter methods with validation
    def set_health(self, value):
        if 0 <= value <= 100:
            self._health = value
        else:
            print("Health must be between 0 and 100!")
    
    # Instance methods
    def introduce(self):
        return f"🦸 I am {self._name}! Secret identity: {self._secret_identity}"
    
    def use_power(self):
        return f"{self._name} uses {self.powers[0] if self.powers else 'basic strength'}!"
    
    def attack(self):
        damage = self.strength_level * 2
        return f"💥 {self._name} attacks with {damage} damage!"
    
    def take_damage(self, damage):
        self._health -= damage
        if self._health <= 0:
            return f"❌ {self._name} has been defeated!"
        return f"❤️  {self._name} health: {self._health}"
    
    # Class method
    @classmethod
    def get_universe_info(cls):
        return f"🌌 This is the {cls.universe}. Total heroes: {cls.total_heroes}"
    
    # Static method
    @staticmethod
    def hero_motto():
        return "With great power comes great responsibility!"
    
    # String representation
    def __str__(self):
        return f"Superhero: {self._name} | Strength: {self.strength_level} | Powers: {len(self.powers)}"
    
    def __repr__(self):
        return f"Superhero('{self._name}', '{self._secret_identity}')"


class TechHero(Superhero):
    """Inherits from Superhero - specializes in technology"""
    
    def __init__(self, name, secret_identity, powers, strength_level, gadgets):
        super().__init__(name, secret_identity, powers, strength_level)
        self.gadgets = gadgets
        self._energy_level = 100
    
    def use_gadget(self, gadget_name):
        if gadget_name in self.gadgets:
            self._energy_level -= 10
            return f"🔧 {self._name} uses {gadget_name}! Energy: {self._energy_level}"
        return f"❌ Gadget {gadget_name} not available!"
    
    def recharge(self):
        self._energy_level = 100
        return f"⚡ {self._name} fully recharged!"
    
    # Override parent method
    def use_power(self):
        if self._energy_level > 20:
            return f"🤖 {self._name} activates tech-enhanced {self.powers[0]}!"
        return f"⚠️  {self._name} needs to recharge first!"


class MagicHero(Superhero):
    """Inherits from Superhero - specializes in magic"""
    
    def __init__(self, name, secret_identity, powers, strength_level, mana=100):
        super().__init__(name, secret_identity, powers, strength_level)
        self.mana = mana
        self.spells = ["Fireball", "Shield", "Teleport"]
    
    def cast_spell(self, spell_name):
        if spell_name in self.spells and self.mana >= 20:
            self.mana -= 20
            return f"✨ {self._name} casts {spell_name}! Mana: {self.mana}"
        return f"❌ Cannot cast {spell_name}!"
    
    def meditate(self):
        self.mana = 100
        return f"🧘 {self._name} meditates and restores mana!"
    
    # Override parent method
    def attack(self):
        if self.mana > 30:
            return f"🔮 {self._name} launches a magical attack!"
        return f"⚠️  {self._name} uses basic physical attack!"


# Demonstration of the Superhero class system
def demonstrate_superheroes():
    print("🎯 ASSIGNMENT 1: SUPERHERO CLASS DEMONSTRATION")
    print("=" * 55)
    
    # Create superhero instances
    superman = Superhero("Superman", "Clark Kent", ["Flight", "Super Strength", "Heat Vision"], 95)
    batman = TechHero("Batman", "Bruce Wayne", ["Martial Arts", "Detective Skills"], 85, 
                     ["Batarang", "Grappling Hook", "Batmobile"])
    dr_strange = MagicHero("Doctor Strange", "Stephen Strange", 
                          ["Mystic Arts", "Time Manipulation"], 90, 150)
    
    heroes = [superman, batman, dr_strange]
    
    # Demonstrate class functionality
    for hero in heroes:
        print(f"\n{'═'*50}")
        print(hero.introduce())
        print(f"String representation: {hero}")
        print(f"Powers: {hero.powers}")
        print(f"Action: {hero.use_power()}")
        print(f"Attack: {hero.attack()}")
        
        # Demonstrate unique subclass methods
        if isinstance(hero, TechHero):
            print(f"Gadget: {hero.use_gadget('Batarang')}")
            print(f"Recharge: {hero.recharge()}")
        elif isinstance(hero, MagicHero):
            print(f"Spell: {hero.cast_spell('Fireball')}")
            print(f"Meditate: {hero.meditate()}")
        
        # Demonstrate damage system
        print(f"Damage: {hero.take_damage(30)}")
    
    # Demonstrate class methods
    print(f"\n{'═'*50}")
    print(Superhero.get_universe_info())
    print(Superhero.hero_motto())
    
    return heroes
