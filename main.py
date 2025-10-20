# class variables = Shared among all instances of a class
#                   Defined outside the constructor
#                   Allow you to share data among all object created from that class

class Student:

    # class variable defined outside the constructor
    class_year = 2024
    num_students = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_students += 1



Student1 = Student("Spongebob", 30)
Student2 = Student("Patrick", 35)
Student3 = Student("Squidward", 55)
Student4 = Student("Sandy", 27)


# Good practice to access a class variable by the class name itself
# print(Student.class_year)
# print(Student.num_students)

print(f"The graduating class of {Student.class_year} has {Student.num_students} students.")
print(Student1.name)
print(Student2.name)
print(Student3.name)
print(Student4.name)