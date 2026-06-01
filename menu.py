class Employee:
    def __init__(self,emp_id,emp_name,emp_department,emp_salary,emp_email,emp_phone,emp_experience):
        self.emp_id = emp_id
        self.emp_name= emp_name
        self.emp_department= emp_department
        self.emp_salary= emp_salary
        self.emp_email= emp_email
        self.emp_phone= emp_phone
        self.emp_experience=emp_experience
        self.attendance = 0
        self.leave_balance = 20

    def Display(self):
        print(" =========================")
        print("emp_id",self.emp_id)
        print("emp_name",self.emp_name)
        print("emp_department",self.emp_department)
        print("emp_salary ",self._emp_salary)
        print("emp_email",self.emp_email)
        print("emp_phone ",self.emp_phone)
        print("emp_experience ",self.emp_experience)
        print("emp_attendance",self.attendance)
        print("leave_bal",self.leave_balance)

    def mark_attendance(self):
        self.attendance +=1
        print("Attendance Updated Successfully")
    employee=[]
    def Add_employee():
        print("Add Employee ")
    emp_id = int(input("Enter the employee ID :"))
    emp_name=input("Enter the Name")
    emp_department = input("Enter the department")
    emp_email = input("Enter the Email")
    emp_phone = input("Enter the phone ")
    emp_salary = input("Enter the salary")
    emp_experience=int(input("Enter the Exp :"))


    




        



    
