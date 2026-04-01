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
            print(self.name, "- Passed")
        else:
            print(self.name, "- Failed")


# Lista ku ruhen studentët
students = []

# Sa studentë do të shtohen
nr = int(input("Sa studente doni me shtu: "))

for i in range(nr):
    print("\nStudenti", i+1)
    
    name = input("Emri: ")
    age = int(input("Mosha: "))
    grade = float(input("Nota: "))
    
    # Validation
    while grade < 0 or grade > 10:
        grade = float(input("Nota duhet 0-10, provo prap: "))
    
    s = Student(name, age, grade)
    students.append(s)

print("\nLista e studenteve:")
for s in students:
    print(s)

print("\nRezultatet:")
for s in students:
    s.passed()

# Mesatarja e klasës
total = 0

for s in students:
    total += s.grade

average = total / len(students)

print("\nMesatarja e klases:", average)