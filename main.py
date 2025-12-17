import logging

#Logging to display a log with timestamp, log level, and a message
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class StudentService:
    def __init__(self):
        #Dict to store students with their ID as key
        self.students = {}
        
    def add_student(self, student_id, name, course):
        #Adds a student to the dict if their ID is unique and logs success or failure
        if student_id in self.students:
            logging.warning(f"Attempted to add existing student ID {student_id}")
            print("Student ID already exists")
        else:
            self.students[student_id] = {"name": name, "course": course}
            logging.info(f"Student {student_id} added:  {self.students[student_id]}")
            print("Student added successfully!")
    
    def get_student(self, student_id):
        #Retrieves and prints a students details based on ID and logs success or failure
        student = self.students.get(student_id)
        if student:
            print("{")
            print(f"    'name': '{student['name']}',")
            print(f"    'course': '{student['course']}'")
            print("}")
            logging.info(f"Retrieved student details: {student_id}")
        else:
            logging.warning(f"Student not found: {student_id}")
        
    def list_students(self):
        #Lists all registered students and logs success or failure
        if self.students:
            logging.info("Listed all students")
            print("\n Registered Students:")
            for s_id, details in self.students.items():
                print(f"- {s_id}: {details["name"]} ({details["course"]})")
        else:
            logging.warning("Could not display list, no students added yet")

if __name__ == "__main__":
    service = StudentService()
    
    #Adds sample data
    service.add_student("ST100", "Michael Smith", "Data Science")
    service.add_student("ST101", "Emma Johnson", "Cybersecurity")
    
    #Console based menu
    while True:
        print("\n===Student Microservice Console=== \n1. Add Student \n2. Get Student Details \n3. List All Students \n4. Exit")
        choice = input("Select an option (1-4): ")
        
        if choice == "1":
            s_id = input("Enter Student ID: ")
            name = input("Enter Name: ")
            course = input("Enter Course: ")
            service.add_student(s_id, name, course)
        
        elif choice == "2":
            s_id = input("Enter Student ID: ")
            service.get_student(s_id)
            
        elif choice == "3":
            service.list_students()
        
        elif choice == "4":
            print("Service Closed")
            break
        else:
            print("Invalid Option, Try Again")