
class Employee:
    def __init__(self,name,age,department,salary):
            self.name=name
            self.age=age
            self.department=department
            self.salary=salary

class Employee_managenent_system:
    def __init__(self):
        self.employee_Data={}
        self.id=0
        

    def add_employee(self):
        name=str(input("enter your name").strip())
        age_input=input("enter your age: ")
        if age_input.isdigit():
            age=int(age_input)
        else:
            print("invalid input")
            return
        department=str(input("enter the name of your department").strip())
        salary_input=input("enter your salary")
        if salary_input.isdigit():
            salary=int(salary_input)
        else:
            print("invalid input")
            return
        employee =Employee(name,age,department,salary) 
        self.employee_Data[self.id]=employee
        self.id+=1

    def view_allemployee(self):
        for emp_id,employee in self.employee_Data.items():
            print("id:",emp_id,end="\t")
            print("Name:",employee.name,end="\t")
            print("Age:",employee.age,end="\t")
            print("Department:",employee.department,end="\t")
            print("Salary:",employee.salary)
            print("-----------------------------------------------------")

    def search_id(self,id):
        if id in self.employee_Data:
            employee=self.employee_Data[id]
            print(id)
            print(employee.name)
            print(employee.age)
            print(employee.department)
            print(employee.salary)   
        else:
            print("employee not found")

    def search_name(self,name):
        found =False
        for emp_id,employee in self.employee_Data.items():
            if employee.name==name:
                print(emp_id)
                print(employee.name)
                print(employee.age)
                print(employee.department)
                print(employee.salary)
                found=True
        if not found:
            print("Employee not found")
                

    def search_for_employee(self):
       search_value=input("hi there enter id or the name of the employee")
       if search_value.isdigit():
           search_value=int(search_value)
           self.search_id(search_value)
       else:
           self.search_name(search_value)

    def delete_employee(self):
        id_delete=input("hi there enter the id value to delete employee")
        if id_delete.isdigit():
            id=int(id_delete)
        else:
            print("please enter a valid input or valid id ")
            return
        if id in self.employee_Data:
            del self.employee_Data[id]
            print("employee deleted successfuly")
        else:
            print("employee not found")

    def update_employee(self):
        id_update=input("input the id of employee to be updated")
        if id_update.isdigit():
            id=int(id_update)
            if id in self.employee_Data:
                update_name=input("enter your name")
                self.employee_Data[id].name=update_name
                update_age=input("update your age")
                if update_age.isdigit():
                    age=int(update_age)
                    self.employee_Data[id].age=age
                update_department=input("enter your department")
                self.employee_Data[id].department=update_department
                update_salary=input("enter your salary")
                if update_salary.isdigit():
                    salary=int(update_salary)
                    self.employee_Data[id].salary=salary
                else:
                    print("invalid input")
                    return
            else:
                print("employee not found !!!")
                return
        else:
            print("Please enter the ID as a number.")
            return

        


emp_system=Employee_managenent_system()
while True:
    choice=input("hi there choose your option:\n  1.add employee \n 2. view all employees \n 3.search for employees \n 4.delete employee \n  5.update employee 6.exit")
    if not choice.isdigit():
        print("please enter a valid number as input")
        continue
    choice=int(choice)
    if choice<=6 and choice>=1:
        if choice ==1:
            emp_system.add_employee()
        elif choice==2:
            emp_system.view_allemployee()
        elif choice==3:
            emp_system.search_for_employee()
        elif choice==4:
            emp_system.delete_employee()
        elif choice==5:
            emp_system.update_employee()
        elif choice==6:
            print("closing the software bye!")
            break
    else:
        continue
        