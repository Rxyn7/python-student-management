"""
1. Create a "Student" class containing:
   - Student ID
   - Name
   - Age
   - Marks
2. Implement methods to display student information and update marks.
3. Create a "StudentManager" class that uses a Python list or dictionary to store multiple students.
4. Implement functionality to:
   - Add a student.
   - Display all students.
   - Search for a student by ID.
   - Remove a student.
5. Create at least three student objects and demonstrate that all functionalities work correctly.
"""
"""
class Student:
    def __init__(self, studentID, name, age, marks):
        self.studentID = studentID
        self.name = name
        self.age = age
        self.marks = marks
        
    def display_info(self):
        print(f"{self.studentID}, {self.name}, {self.age}, {self.marks}")

class StudentManager:
        def __init__(self):
            self.manage = {
                "ID101" : {"name": "Rayyan", "age": 22, "marks": 95},
                "ID102" : {"name": "John", "age": 20, "marks": 70},
                "ID103" : {"name": "Joe", "age": 21, "marks": 85}
            }

s1 = Student(101, "Rayyan", 22, 90)
s2 = Student(102, "John", 20, 70)
s3 = Student(103, "Joe", 21, 85)

#updating student marks
s1.marks = 95

#display all students
s1.display_info()
s2.display_info()
s3.display_info()


#searching student by ID
manager = StudentManager()
print(manager.manage.get("ID103"))

#add student
manager.manage["ID104"] = {"name": "Nolan", "age": 24, "marks": 70}

#delete student 
manager.manage.pop("ID101")
print(manager.manage)
"""


#student class is created to help store object and make it more organized
class Student:
    #__init__ is constructor which accepts 4 self parameters
    def __init__(self, studentID, name, age, marks):

        #self. is used for binding with the objects, so that they are saved and not erased when __init__ is run
        self.studentID = studentID
        self.name = name
        self.age = age
        self.marks = marks
    
    #display_info is used for displaying all the details about student, without this function it would be difficult to manually display all info
    def display_info(self):
        print(f"{self.studentID}, {self.name}, {self.age}, {self.marks}")

#StudentManager class is cretaed to organize the code even more by seperating student info and how those info are managed 
class StudentManager:
    #an empty dictionary is created to store all student info, instead of harcoded dictionary which is not useful here
    def __init__(self):
        self.manage = {}

    #add_student function is used for adding student directly into the dictionary
    #student.studentID is the whole key and student object is the value
    def add_student(self, student):
        self.manage[student.studentID] = student

    #get_student function is used for finding student directly by their ID
    #.get is the command used for finding a value by their key
    def get_student(self, studentID):
        return self.manage.get(studentID)

    #del_student function is used for deleting student directly by their ID
    #.pop is the command used for deleting student, it finds the key which is the ID, and deletes the whole ID
    def del_student(self, studentID):
        self.manage.pop(studentID)

    #display_all function is used for displaying all students
    #for loop loops through all student objects and displays their info, not using for loop gives error
    def display_all(self):
        for student in self.manage.values():
            student.display_info()

#creates new student manager with empty dictionary to manage students, without this it will cause error
manager = StudentManager()

#s1, s2, s3 is used for adding info about student
s1 = Student("ID101", "Rayyan", 22, 90)
s2 = Student("ID102", "John", 20, 70)
s3 = Student("ID103", "Joe", 21, 85)

#command is run and students are added in dictionary
manager.add_student(s1)
manager.add_student(s2)
manager.add_student(s3)

#add students
manager.add_student(Student("ID104", "Nolan", 24, 70))

#updating student marks
s1.marks = 100

#searching student by ID
search = manager.get_student("ID102")
if search:
    search.display_info()

#removing student
manager.del_student("ID103")

#display all students
manager.display_all()
