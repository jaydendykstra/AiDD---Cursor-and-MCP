from typing import List, Dict, Any, Optional
from employee_model import Employee, Department
from employee_controller import EmployeeController


class ConsoleView:
    """
    Console view class for user interface.
    Follows MVC pattern as the View component.
    """
    
    def __init__(self, controller: EmployeeController):
        self.controller = controller
    
    def display_welcome_message(self):
        """Display welcome message and main menu."""
        print("\n" + "="*60)
        print("           EMPLOYEE MANAGEMENT SYSTEM")
        print("="*60)
        print("Welcome to the Employee Management System!")
        print("This system allows you to manage employees and departments.")
        print("="*60)
    
    def display_main_menu(self):
        """Display the main menu options."""
        print("\nMAIN MENU:")
        print("1. Employee Management")
        print("2. Department Management")
        print("3. View Statistics")
        print("4. Search Employees")
        print("5. Exit")
        print("-" * 40)
    
    def display_employee_menu(self):
        """Display employee management menu."""
        print("\nEMPLOYEE MANAGEMENT:")
        print("1. Add New Employee")
        print("2. View All Employees")
        print("3. View Employee by ID")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. View Employees by Department")
        print("7. Back to Main Menu")
        print("-" * 40)
    
    def display_department_menu(self):
        """Display department management menu."""
        print("\nDEPARTMENT MANAGEMENT:")
        print("1. Add New Department")
        print("2. View All Departments")
        print("3. View Department by ID")
        print("4. Update Department")
        print("5. Delete Department")
        print("6. Back to Main Menu")
        print("-" * 40)
    
    def get_user_choice(self, prompt: str = "Enter your choice: ") -> str:
        """Get user input choice."""
        return input(prompt).strip()
    
    def get_user_input(self, prompt: str) -> str:
        """Get user input."""
        return input(prompt).strip()
    
    def display_message(self, message: str, is_error: bool = False):
        """Display a message to the user."""
        prefix = "ERROR: " if is_error else "INFO: "
        print(f"\n{prefix}{message}")
    
    def display_success(self, message: str):
        """Display success message."""
        print(f"\n✓ SUCCESS: {message}")
    
    def display_error(self, message: str):
        """Display error message."""
        print(f"\n✗ ERROR: {message}")
    
    def display_employee(self, employee: Employee, show_department_name: bool = False):
        """Display a single employee."""
        if not employee:
            print("No employee data to display.")
            return
        
        print(f"\nEmployee Details:")
        print(f"  ID: {employee.id}")
        print(f"  Name: {employee.name}")
        print(f"  Department ID: {employee.department_id}")
        print(f"  Salary: ${employee.salary:,.2f}" if employee.salary else "  Salary: Not specified")
        print(f"  Hire Date: {employee.hire_date}" if employee.hire_date else "  Hire Date: Not specified")
        
        if show_department_name and employee.department_id:
            dept_result = self.controller.get_department(employee.department_id)
            if dept_result['success']:
                print(f"  Department: {dept_result['department'].name}")
    
    def display_employees(self, employees: List[Employee], show_department_name: bool = False):
        """Display a list of employees."""
        if not employees:
            print("No employees found.")
            return
        
        print(f"\nFound {len(employees)} employee(s):")
        print("-" * 80)
        print(f"{'ID':<5} {'Name':<20} {'Dept ID':<8} {'Salary':<12} {'Hire Date':<12}")
        print("-" * 80)
        
        for employee in employees:
            salary_str = f"${employee.salary:,.2f}" if employee.salary else "N/A"
            hire_date_str = employee.hire_date if employee.hire_date else "N/A"
            print(f"{employee.id:<5} {employee.name:<20} {employee.department_id or 'N/A':<8} {salary_str:<12} {hire_date_str:<12}")
        
        print("-" * 80)
    
    def display_department(self, department: Department):
        """Display a single department."""
        if not department:
            print("No department data to display.")
            return
        
        print(f"\nDepartment Details:")
        print(f"  ID: {department.id}")
        print(f"  Name: {department.name}")
    
    def display_departments(self, departments: List[Department]):
        """Display a list of departments."""
        if not departments:
            print("No departments found.")
            return
        
        print(f"\nFound {len(departments)} department(s):")
        print("-" * 30)
        print(f"{'ID':<5} {'Name':<20}")
        print("-" * 30)
        
        for department in departments:
            print(f"{department.id:<5} {department.name:<20}")
        
        print("-" * 30)
    
    def display_statistics(self, stats: Dict[str, Any]):
        """Display system statistics."""
        if not stats:
            print("No statistics available.")
            return
        
        print(f"\nSystem Statistics:")
        print("-" * 30)
        print(f"Total Employees: {stats.get('total_employees', 0)}")
        print(f"Total Departments: {stats.get('total_departments', 0)}")
        print("-" * 30)
    
    def get_employee_data(self) -> Dict[str, Any]:
        """Get employee data from user input."""
        print("\nEnter Employee Information:")
        
        name = self.get_user_input("Name: ")
        if not name:
            return {'error': 'Name is required'}
        
        department_id = None
        dept_input = self.get_user_input("Department ID (optional, press Enter to skip): ")
        if dept_input:
            try:
                department_id = int(dept_input)
            except ValueError:
                return {'error': 'Department ID must be a valid integer'}
        
        salary = None
        salary_input = self.get_user_input("Salary (optional, press Enter to skip): ")
        if salary_input:
            try:
                salary = float(salary_input)
            except ValueError:
                return {'error': 'Salary must be a valid number'}
        
        hire_date = self.get_user_input("Hire Date (YYYY-MM-DD, optional, press Enter to skip): ")
        if hire_date and not self._is_valid_date_format(hire_date):
            return {'error': 'Hire date must be in YYYY-MM-DD format'}
        
        return {
            'name': name,
            'department_id': department_id,
            'salary': salary,
            'hire_date': hire_date if hire_date else None
        }
    
    def get_department_data(self) -> Dict[str, Any]:
        """Get department data from user input."""
        print("\nEnter Department Information:")
        
        name = self.get_user_input("Department Name: ")
        if not name:
            return {'error': 'Department name is required'}
        
        return {'name': name}
    
    def get_employee_id(self) -> Optional[int]:
        """Get employee ID from user input."""
        try:
            return int(self.get_user_input("Enter Employee ID: "))
        except ValueError:
            self.display_error("Invalid employee ID. Please enter a number.")
            return None
    
    def get_department_id(self) -> Optional[int]:
        """Get department ID from user input."""
        try:
            return int(self.get_user_input("Enter Department ID: "))
        except ValueError:
            self.display_error("Invalid department ID. Please enter a number.")
            return None
    
    def get_search_term(self) -> str:
        """Get search term from user input."""
        return self.get_user_input("Enter search term: ")
    
    def get_update_employee_data(self) -> Dict[str, Any]:
        """Get employee update data from user input."""
        print("\nEnter new information (press Enter to keep current value):")
        
        name = self.get_user_input("Name: ")
        name = name if name else None
        
        department_id = None
        dept_input = self.get_user_input("Department ID: ")
        if dept_input:
            try:
                department_id = int(dept_input)
            except ValueError:
                return {'error': 'Department ID must be a valid integer'}
        
        salary = None
        salary_input = self.get_user_input("Salary: ")
        if salary_input:
            try:
                salary = float(salary_input)
            except ValueError:
                return {'error': 'Salary must be a valid number'}
        
        hire_date = self.get_user_input("Hire Date (YYYY-MM-DD): ")
        if hire_date and not self._is_valid_date_format(hire_date):
            return {'error': 'Hire date must be in YYYY-MM-DD format'}
        
        return {
            'name': name,
            'department_id': department_id,
            'salary': salary,
            'hire_date': hire_date if hire_date else None
        }
    
    def get_update_department_data(self) -> Dict[str, Any]:
        """Get department update data from user input."""
        print("\nEnter new information (press Enter to keep current value):")
        
        name = self.get_user_input("Department Name: ")
        if not name:
            return {'error': 'Department name is required'}
        
        return {'name': name}
    
    def confirm_action(self, message: str) -> bool:
        """Ask user to confirm an action."""
        response = self.get_user_input(f"{message} (y/n): ").lower()
        return response in ['y', 'yes']
    
    def _is_valid_date_format(self, date_string: str) -> bool:
        """Validate date format (YYYY-MM-DD)."""
        try:
            from datetime import datetime
            datetime.strptime(date_string, '%Y-%m-%d')
            return True
        except ValueError:
            return False
    
    def display_employees_with_department_info(self, employees: List[Dict[str, Any]]):
        """Display employees with department information."""
        if not employees:
            print("No employees found.")
            return
        
        print(f"\nFound {len(employees)} employee(s) with department information:")
        print("-" * 100)
        print(f"{'ID':<5} {'Name':<20} {'Dept ID':<8} {'Department':<15} {'Salary':<12} {'Hire Date':<12}")
        print("-" * 100)
        
        for emp in employees:
            salary_str = f"${emp['salary']:,.2f}" if emp['salary'] else "N/A"
            hire_date_str = emp['hire_date'] if emp['hire_date'] else "N/A"
            dept_name = emp['department_name'] if emp['department_name'] else "N/A"
            print(f"{emp['id']:<5} {emp['name']:<20} {emp['department_id'] or 'N/A':<8} {dept_name:<15} {salary_str:<12} {hire_date_str:<12}")
        
        print("-" * 100)
    
    def display_separator(self, char: str = "-", length: int = 40):
        """Display a separator line."""
        print(char * length)

