class Employee:
    """Represents a company employee with shares company settings."""

    # Class variables (shares by ALL Employee instances)
    company_name = "FashionInsta"
    total_employee:int = 0

    def __init__(self,name:str , role:str,salary:float) ->None:
        if not isinstance(name , str) or not name.strip():
            raise ValueError("Employee name must be a non-empty string.")
        if not isinstance(role,str) or not role.strip():
            raise ValueError("Role must be a non-empty string.")
        if not isinstance(salary,(int ,float)) or isinstance(salary,bool) or salary <=0:
            raise ValueError("Salary must be a positive number")

        # Instance variable (unique to THIS employee)
        self.name : str = name.strip().title()
        self.role : str = role.strip().title()
        self.salary : float = float(salary)

        # Update the shared class counter using the Class name!

        Employee.total_employee +=1

    def info(self)->str:
        return f"{self.name} ({self.role}) at {self.company_name} - {self.salary:,.2f}Rs"

if __name__=="__main__":
    emp1 = Employee("      akshat","Backend Dev" , 90000)
    emp2 = Employee("manya","QA Engineer" , 60000)

    print(emp1.info())
    print(emp2.info())

    print("Total Employee: ",Employee.total_employee)

    # Updating class variablr via Classs Name Affects everyone:
    Employee.company_name = "DwuoTech AI"
    print(emp1.info())
    print(emp2.info())