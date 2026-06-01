class Employee:
    def __init__(self,emp_id,emp_name,emp_department,emp_salary,emp_email,emp_phone,emp_attendance,emp_experience):
        self.emp_id = emp_id
        self.emp_name= emp_name
        self.emp_department= emp_department
        self.emp_salary= emp_salary
        self.emp_email= emp_email
        self.emp_phone= emp_phone
        self.emp_attendance = emp_attendance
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
    emp_name=input("Enter the Name :")
    emp_department = input("Enter the department:")
    emp_email = input("Enter the Email:")
    emp_phone = input("Enter the phone :")
    emp_salary = input("Enter the salary:")
    emp_experience=int(input("Enter the Exp :"))

    emp=Employee(emp_id,emp_name,emp_department,emp_salary,emp_email,emp_phone,emp_experience)
    employee.append(emp)
    print("Employee add Sucessfully")

    def search_employee():
        emp_id = int(input("Enter Employee ID: "))
        for emp in employees:
            if emp.emp_id == emp_id:
                emp.display()
            return emp

        print("Employee Not Found")
        return None
    
    def increment_salary(self,percent):
        increment_amount = self.emp_salary*percent/100
        self.emp_salary +=increment_amount
        print("Salary updated")

    def calculate_Bonus (self):
        if self.emp_attendance>=25:
            return 5000
        elif self.attendance>=15:
            return  3000
        else :
            return 1000
        
    def apply_leave(self,days):
        if days <=self.leave_balance:
            self.leave_balance -=days
            print("leave Aprove")
        else:
            print("Insuffiencient leave Bal")

    def show_leave_bal(self):
        print("Remaining leave Bal",self.leave_balance)

    def transfer_department(self,new_department):
        old_department = self.department
        self.emp_department = new_department
        print(f"Tranferred from{old_department} to {new_department}")

    def generate_salarySlip(self):
        bonus= self.calculate_Bonus()
        net_salary =self.emp_salary+bonus
        print("\n")
        print("Salary Slip")
        print("Emp Id:",self.emp_id)
        print("Emp name :", self.emp_name)
        print("Deptm :",self.emp_department)
        print("Basic Salary :",self.emp_salary)
        print("Bonus ",bonus)
        print("===========================")
        print("Net Salary :",net_salary)
        print("===========================")
    def view_employee():
        if len(employee)==0:
            print("No Employee Found")
            return
        for emp in employee:
         emp.Display()    
    def remove_employee():
        emp_id = int(input("Enter Employee ID: "))
        for emp in employees:
            if emp.emp_id == emp_id:
                employees.remove(emp)
                print("Employee Removed Successfully")
                return  
    def update_salary():
                emp = search_employee()
                if emp:
                    percentage = float(input("Enter Increment Percentage: "))
                    emp.increment_salary(percentage)
         
    def update_employee():
            emp = search_employee()

            if emp:
                emp.name = input("Enter New Name: ")
                emp.department = input("Enter New Department: ")
                emp.email = input("Enter New Email: ")
                emp.phone = input("Enter New Phone: ")
                print("Employee Updated Successfully")
    def get_salary(self):
        return self.emp_salary
    while True:
        print("\n")
        print("============================")
        print("SMART HR MANAGEMENT SYSTEM")
        print("============================")
        print("1.Add Employee")
        print("2.View Employee")
        print("3.Search Employee")
        print("4.Remove Employee")
        print("5.Mark Attendence")
        print("6.upadate employee")
        print("7.Update Salary")
        print("8.Calculate Bonus")
        print("9. Apply Leave")
        print("10. Generate Salary Slip")
        print("11. Exit")


        choice = int(input("Enter choice"))

        if choice ==1:
            Add_employee()
        elif choice==2 :
            view_employee()
        elif choice ==3:
            search_employee()
        elif choice ==4:
            remove_employee()
        elif choice ==5:
            mark_attendance()
        elif choice ==6:
            update_employee()
        elif choice == 7:
            update_salary()
        elif choice == 9:
            apply_leave()

        elif choice == 10:
            generate_salary_slip()
        elif choice == 11:
            print("Thank You")
            break

        else:
            print("Invalid Choice")
        

    
              






    




        



    
