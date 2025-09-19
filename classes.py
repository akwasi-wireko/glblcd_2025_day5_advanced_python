from datetime import datetime

class Person():
    def __init__(self, dob:str, name:str, gender:str, marrr_status:bool):
        self.dob = dob
        self.name = name
        self.gender = gender
        self.marrr_status = marrr_status
    
    def speak(self):
        print(f"Hii my name is {self.name}")
    
    def walk(self):
        print(f"{self.name} is walking 🚶")
    
    def get_age(self):
        dob1 = datetime.strptime(self.dob, "%Y-%m-%d")
        today = datetime.now()
        age = today.year - dob1.year - ((today.month, today.day) < (dob1.month, dob1.day))

        print(f"I am {age} years old")
    
    def __str__(self):
        print(self.gender)
        print(self.gender.upper())
        if self.gender.upper() == "M":
            gend = "I am a male"
        elif self.gender.upper() == "F":
            gend = "I am a female"
        else:
            gend = "The person who created my class object did not know how to input basic genders"
        if self.marrr_status:
            marr = "Married"
        else:
            marr = "Single and ready to mingle"
        return f"My Name is {self.name}, my date of birth is {self.dob}, {gend}, and I am {marr}"


person1 = Person("0001-01-01", "John Doe", "M", True)
person1.speak()
person1.walk()
person1.get_age()
print(person1)