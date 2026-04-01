class Student:
    
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    
    def info(self):
        print("Studenti:", self.name, 
              "Mosha:", self.age, 
              "Nota:", self.grade)
    
    def __str__(self):
        return f"{self.name} ({self.age}) - Grade: {self.grade}"
    
    def passed(self):
        if self.grade >= 6:
            print("Student passed")
        else:
            print("Student failed")
    
    def add_bonus(self, points):
        self.grade += points


# Marrja e inputeve
name1 = input("Shkruaj emrin: ")
age1 = int(input("Shkruaj moshen: "))
grade1 = float(input("Shkruaj noten: "))

name2 = input("Shkruaj emrin: ")
age2 = int(input("Shkruaj moshen: "))
grade2 = float(input("Shkruaj noten: "))

# Krijimi i objekteve
p1 = Student(name1, age1, grade1)
p2 = Student(name2, age2, grade2)

# Info
p1.info()
p2.info()

print()

# __str__
print(p1)
print(p2)

print()

# Passed method
p1.passed()
p2.passed()

print()

# Ndryshimi i notes me input
nota_re = float(input("Shkruaj noten e re per studentin 2: "))
p2.grade = nota_re

print("Nota e re:", p2.grade)

print()

# Bonus
bonus = float(input("Sa bonus doni me shtu: "))
p1.add_bonus(bonus)

print("Nota me bonus:", p1.grade)

print()

# Fshirja e atributit
del p1.age