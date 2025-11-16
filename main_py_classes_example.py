class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old."


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def show_id(self):
        return f"My student ID is {self.student_id}."


# Example usage
if __name__ == "__main__":
    person = Person("Ali", 25)
    student = Student("Sara", 20, "A12345")

    print(person.introduce())
    print(student.introduce())
    print(student.show_id())
