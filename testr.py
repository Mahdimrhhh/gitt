class Animal:
    zoo_name = "پارک وحش تهران"  # ویژگی کلاس
    
    def __init__(self, name, species, age, sound):
        self.name = name
        self.species = species
        self.age = age
        self.sound = sound
    
    def make_sound(self):
        print(f"{self.name} می‌گوید: {self.sound}")
    
    def info(self):
        print(f"نام: {self.name}")
        print(f"گونه: {self.species}")
        print(f"سن: {self.age} سال")
        print(f"صدای حیوان: {self.sound}")
        print(f"باغ وحش: {self.zoo_name}")
    
    def __str__(self):
        return f"{self.name} ({self.species}) - {self.age} سال - صدا: {self.sound}"


class Bird(Animal):
    def __init__(self, name, species, age, sound, wing_span):
        super().__init__(name, species, age, sound)
        self.wing_span = wing_span
    
    def make_sound(self):
        print(f"{self.name} آواز می‌خواند: {self.sound}!")
    
    def __str__(self):
        return f"{super().__str__()} - اندازه بال: {self.wing_span}cm"


# ایجاد نمونه‌ها
lion = Animal("شیر", "پستاندار", 5, "غرش")
parrot = Bird("طوطی", "پرنده", 2, "سوت", 30)

# تست متدها
print("\n--- اطلاعات شیر ---")
lion.make_sound()
lion.info()
print(lion)

print("\n--- اطلاعات طوطی ---")
parrot.make_sound()
print(parrot)