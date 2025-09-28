"""
Main application class that ties together the MVC components.
This is the entry point for the Employee Management System.
"""

from database_service import DatabaseService
from employee_controller import EmployeeController
from console_view import ConsoleView


class EmployeeManagementApp:
    """
    Main application class that coordinates the MVC components.
    """
    
    def __init__(self):
        """Initialize the application with all MVC components."""
        self.db_service = DatabaseService()
        self.controller = EmployeeController(self.db_service)
        self.view = ConsoleView(self.controller)
        self.running = True
    
    def run(self):
        """Run the main application loop."""
        self.view.display_welcome_message()
        
        while self.running:
            try:
                self.view.display_main_menu()
                choice = self.view.get_user_choice()
                
                if choice == '1':
                    self.handle_employee_management()
                elif choice == '2':
                    self.handle_department_management()
                elif choice == '3':
                    self.handle_view_statistics()
                elif choice == '4':
                    self.handle_search_employees()
                elif choice == '5':
                    self.handle_exit()
                else:
                    self.view.display_error("Invalid choice. Please select 1-5.")
                    
            except KeyboardInterrupt:
                print("\n\nApplication interrupted by user.")
                self.handle_exit()
            except Exception as e:
                self.view.display_error(f"An unexpected error occurred: {str(e)}")
    
    def handle_employee_management(self):
        """Handle employee management menu."""
        while True:
            self.view.display_employee_menu()
            choice = self.view.get_user_choice()
            
            if choice == '1':
                self.handle_add_employee()
            elif choice == '2':
                self.handle_view_all_employees()
            elif choice == '3':
                self.handle_view_employee_by_id()
            elif choice == '4':
                self.handle_update_employee()
            elif choice == '5':
                self.handle_delete_employee()
            elif choice == '6':
                self.handle_view_employees_by_department()
            elif choice == '7':
                break
            else:
                self.view.display_error("Invalid choice. Please select 1-7.")
    
    def handle_department_management(self):
        """Handle department management menu."""
        while True:
            self.view.display_department_menu()
            choice = self.view.get_user_choice()
            
            if choice == '1':
                self.handle_add_department()
            elif choice == '2':
                self.handle_view_all_departments()
            elif choice == '3':
                self.handle_view_department_by_id()
            elif choice == '4':
                self.handle_update_department()
            elif choice == '5':
                self.handle_delete_department()
            elif choice == '6':
                break
            else:
                self.view.display_error("Invalid choice. Please select 1-6.")
    
    def handle_add_employee(self):
        """Handle adding a new employee."""
        employee_data = self.view.get_employee_data()
        
        if 'error' in employee_data:
            self.view.display_error(employee_data['error'])
            return
        
        result = self.controller.create_employee(
            name=employee_data['name'],
            department_id=employee_data['department_id'],
            salary=employee_data['salary'],
            hire_date=employee_data['hire_date']
        )
        
        if result['success']:
            self.view.display_success(result['message'])
            self.view.display_employee(result['employee'])
        else:
            self.view.display_error(result['message'])
    
    def handle_view_all_employees(self):
        """Handle viewing all employees."""
        result = self.controller.get_all_employees()
        
        if result['success']:
            self.view.display_employees(result['employees'])
        else:
            self.view.display_error(result['message'])
    
    def handle_view_employee_by_id(self):
        """Handle viewing an employee by ID."""
        employee_id = self.view.get_employee_id()
        if employee_id is None:
            return
        
        result = self.controller.get_employee(employee_id)
        
        if result['success']:
            self.view.display_employee(result['employee'], show_department_name=True)
        else:
            self.view.display_error(result['message'])
    
    def handle_update_employee(self):
        """Handle updating an employee."""
        employee_id = self.view.get_employee_id()
        if employee_id is None:
            return
        
        # First, show current employee data
        current_result = self.controller.get_employee(employee_id)
        if not current_result['success']:
            self.view.display_error(current_result['message'])
            return
        
        self.view.display_employee(current_result['employee'])
        
        # Get update data
        update_data = self.view.get_update_employee_data()
        if 'error' in update_data:
            self.view.display_error(update_data['error'])
            return
        
        # Update employee
        result = self.controller.update_employee(
            employee_id=employee_id,
            name=update_data['name'],
            department_id=update_data['department_id'],
            salary=update_data['salary'],
            hire_date=update_data['hire_date']
        )
        
        if result['success']:
            self.view.display_success(result['message'])
            self.view.display_employee(result['employee'])
        else:
            self.view.display_error(result['message'])
    
    def handle_delete_employee(self):
        """Handle deleting an employee."""
        employee_id = self.view.get_employee_id()
        if employee_id is None:
            return
        
        # First, show current employee data
        current_result = self.controller.get_employee(employee_id)
        if not current_result['success']:
            self.view.display_error(current_result['message'])
            return
        
        self.view.display_employee(current_result['employee'])
        
        # Confirm deletion
        if not self.view.confirm_action(f"Are you sure you want to delete employee '{current_result['employee'].name}'?"):
            self.view.display_message("Deletion cancelled.")
            return
        
        result = self.controller.delete_employee(employee_id)
        
        if result['success']:
            self.view.display_success(result['message'])
        else:
            self.view.display_error(result['message'])
    
    def handle_view_employees_by_department(self):
        """Handle viewing employees by department."""
        # First show all departments
        dept_result = self.controller.get_all_departments()
        if not dept_result['success']:
            self.view.display_error(dept_result['message'])
            return
        
        self.view.display_departments(dept_result['departments'])
        
        department_id = self.view.get_department_id()
        if department_id is None:
            return
        
        result = self.controller.get_employees_by_department(department_id)
        
        if result['success']:
            self.view.display_employees(result['employees'])
        else:
            self.view.display_error(result['message'])
    
    def handle_add_department(self):
        """Handle adding a new department."""
        department_data = self.view.get_department_data()
        
        if 'error' in department_data:
            self.view.display_error(department_data['error'])
            return
        
        result = self.controller.create_department(department_data['name'])
        
        if result['success']:
            self.view.display_success(result['message'])
            self.view.display_department(result['department'])
        else:
            self.view.display_error(result['message'])
    
    def handle_view_all_departments(self):
        """Handle viewing all departments."""
        result = self.controller.get_all_departments()
        
        if result['success']:
            self.view.display_departments(result['departments'])
        else:
            self.view.display_error(result['message'])
    
    def handle_view_department_by_id(self):
        """Handle viewing a department by ID."""
        department_id = self.view.get_department_id()
        if department_id is None:
            return
        
        result = self.controller.get_department(department_id)
        
        if result['success']:
            self.view.display_department(result['department'])
        else:
            self.view.display_error(result['message'])
    
    def handle_update_department(self):
        """Handle updating a department."""
        department_id = self.view.get_department_id()
        if department_id is None:
            return
        
        # First, show current department data
        current_result = self.controller.get_department(department_id)
        if not current_result['success']:
            self.view.display_error(current_result['message'])
            return
        
        self.view.display_department(current_result['department'])
        
        # Get update data
        update_data = self.view.get_update_department_data()
        if 'error' in update_data:
            self.view.display_error(update_data['error'])
            return
        
        # Update department
        result = self.controller.update_department(
            department_id=department_id,
            name=update_data['name']
        )
        
        if result['success']:
            self.view.display_success(result['message'])
            self.view.display_department(result['department'])
        else:
            self.view.display_error(result['message'])
    
    def handle_delete_department(self):
        """Handle deleting a department."""
        department_id = self.view.get_department_id()
        if department_id is None:
            return
        
        # First, show current department data
        current_result = self.controller.get_department(department_id)
        if not current_result['success']:
            self.view.display_error(current_result['message'])
            return
        
        self.view.display_department(current_result['department'])
        
        # Confirm deletion
        if not self.view.confirm_action(f"Are you sure you want to delete department '{current_result['department'].name}'?"):
            self.view.display_message("Deletion cancelled.")
            return
        
        result = self.controller.delete_department(department_id)
        
        if result['success']:
            self.view.display_success(result['message'])
        else:
            self.view.display_error(result['message'])
    
    def handle_view_statistics(self):
        """Handle viewing system statistics."""
        result = self.controller.get_employee_statistics()
        
        if result['success']:
            self.view.display_statistics(result['statistics'])
        else:
            self.view.display_error(result['message'])
    
    def handle_search_employees(self):
        """Handle searching employees."""
        search_term = self.view.get_search_term()
        if not search_term:
            self.view.display_error("Search term cannot be empty.")
            return
        
        result = self.controller.search_employees(search_term)
        
        if result['success']:
            self.view.display_employees(result['employees'])
        else:
            self.view.display_error(result['message'])
    
    def handle_exit(self):
        """Handle application exit."""
        print("\nThank you for using the Employee Management System!")
        print("Goodbye!")
        self.running = False


def main():
    """Main entry point for the application."""
    try:
        app = EmployeeManagementApp()
        app.run()
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        print("Application terminated.")


if __name__ == "__main__":
    main()

