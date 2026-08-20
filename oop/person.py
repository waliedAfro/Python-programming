# please go through read me file first 

class Person:

    # Class attribute
    species = "Homo sapiens"

    def __init__(self , name , age):
     self.name  = name
     self.age = age
     self.__id = None  # private, maybe set later

     
    def greet(self):
       return f"Hello, my name is {self.name} and I am {self.age} years old."

    # Class method
    @classmethod
    def get_species(cls):
       return cls.species

    # Static method
    @staticmethod
    def is_adult(age):
       return age > 18

    # Magic method for string representation
    def __str__(self):
       return f"Person: {self.name}, {self.age}"

    # Magic method for repr
    def __repr__(self):
       return f"Person('{self.name}', {self.age})"

    # Property (getter/setter example)
    @property
    def id(self):
       return self.__id

    @id.setter
    def id(self, value):
       if not isinstance(value, int) or value < 0:
            raise ValueError("ID must be a non-negative integer")
       self.__id = value

# Usage
p1 = Person("Faris", 25)
print(p1.greet())                    # Hello, my name is Faris...
print(Person.get_species())          # Homo sapiens
print(Person.is_adult(20))           # True
print(p1)                            # Person: Faris, 25
p1.id = 12345
print(p1.id)                         # 12345

 # Inheritance
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def greet(self):
        return f"Hello, I'm {self.name}, a student with ID {self.student_id}."

s1 = Student("Murad", 20, "S123")
print(s1.greet())                    # Hello, I'm Murad, a student with ID S123.
print(s1)                            # Person: Murad, 20 (uses parent __str__)   

    

    

