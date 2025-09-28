from typing import List, Optional, Dict, Any
from employee_model import Employee, Department
from database_service import DatabaseService


class EmployeeController:
    """
    Employee controller class handling business logic and coordination between
    the model and database service. Follows MVC pattern as the Controller component.
    """
    
    def __init__(self, db_service: DatabaseService):
        self.db_service = db_service
    
    # Employee Business Logic
    
    def create_employee(self, name: str, department_id: Optional[int] = None, 
                       salary: Optional[float] = None, hire_date: Optional[str] = None) -> Dict[str, Any]:
        """Create a new employee with business logic validation."""
        try:
            # Validate department exists if provided
            if department_id and not self.db_service.get_department(department_id):
                return {
                    'success': False,
                    'message': f'Department with ID {department_id} does not exist',
                    'employee': None
                }
            
            # Create employee with validation
            employee = Employee(
                name=name,
                department_id=department_id,
                salary=salary,
                hire_date=hire_date
            )
            
            # Save to database
            created_employee = self.db_service.create_employee(employee)
            
            return {
                'success': True,
                'message': f'Employee "{created_employee.name}" created successfully with ID {created_employee.id}',
                'employee': created_employee
            }
            
        except ValueError as e:
            return {
                'success': False,
                'message': f'Validation error: {str(e)}',
                'employee': None
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error creating employee: {str(e)}',
                'employee': None
            }
    
    def get_employee(self, employee_id: int) -> Dict[str, Any]:
        """Get an employee by ID."""
        try:
            employee = self.db_service.get_employee(employee_id)
            if employee:
                return {
                    'success': True,
                    'message': f'Employee found: {employee.name}',
                    'employee': employee
                }
            else:
                return {
                    'success': False,
                    'message': f'Employee with ID {employee_id} not found',
                    'employee': None
                }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving employee: {str(e)}',
                'employee': None
            }
    
    def get_all_employees(self) -> Dict[str, Any]:
        """Get all employees."""
        try:
            employees = self.db_service.get_all_employees()
            return {
                'success': True,
                'message': f'Retrieved {len(employees)} employees',
                'employees': employees
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving employees: {str(e)}',
                'employees': []
            }
    
    def update_employee(self, employee_id: int, name: Optional[str] = None,
                       department_id: Optional[int] = None, salary: Optional[float] = None,
                       hire_date: Optional[str] = None) -> Dict[str, Any]:
        """Update an existing employee."""
        try:
            # Get existing employee
            existing_employee = self.db_service.get_employee(employee_id)
            if not existing_employee:
                return {
                    'success': False,
                    'message': f'Employee with ID {employee_id} not found',
                    'employee': None
                }
            
            # Validate department exists if provided
            if department_id and not self.db_service.get_department(department_id):
                return {
                    'success': False,
                    'message': f'Department with ID {department_id} does not exist',
                    'employee': None
                }
            
            # Update fields if provided
            if name is not None:
                existing_employee.set_name(name)
            if department_id is not None:
                existing_employee.set_department_id(department_id)
            if salary is not None:
                existing_employee.set_salary(salary)
            if hire_date is not None:
                existing_employee.set_hire_date(hire_date)
            
            # Save to database
            success = self.db_service.update_employee(existing_employee)
            if success:
                return {
                    'success': True,
                    'message': f'Employee "{existing_employee.name}" updated successfully',
                    'employee': existing_employee
                }
            else:
                return {
                    'success': False,
                    'message': 'Failed to update employee',
                    'employee': None
                }
                
        except ValueError as e:
            return {
                'success': False,
                'message': f'Validation error: {str(e)}',
                'employee': None
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error updating employee: {str(e)}',
                'employee': None
            }
    
    def delete_employee(self, employee_id: int) -> Dict[str, Any]:
        """Delete an employee by ID."""
        try:
            # Check if employee exists
            existing_employee = self.db_service.get_employee(employee_id)
            if not existing_employee:
                return {
                    'success': False,
                    'message': f'Employee with ID {employee_id} not found',
                    'employee': None
                }
            
            # Delete from database
            success = self.db_service.delete_employee(employee_id)
            if success:
                return {
                    'success': True,
                    'message': f'Employee "{existing_employee.name}" deleted successfully',
                    'employee': existing_employee
                }
            else:
                return {
                    'success': False,
                    'message': 'Failed to delete employee',
                    'employee': None
                }
                
        except Exception as e:
            return {
                'success': False,
                'message': f'Error deleting employee: {str(e)}',
                'employee': None
            }
    
    def search_employees(self, search_term: str) -> Dict[str, Any]:
        """Search employees by name."""
        try:
            if not search_term.strip():
                return {
                    'success': False,
                    'message': 'Search term cannot be empty',
                    'employees': []
                }
            
            employees = self.db_service.search_employees(search_term.strip())
            return {
                'success': True,
                'message': f'Found {len(employees)} employees matching "{search_term}"',
                'employees': employees
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error searching employees: {str(e)}',
                'employees': []
            }
    
    def get_employees_by_department(self, department_id: int) -> Dict[str, Any]:
        """Get all employees in a specific department."""
        try:
            # Validate department exists
            department = self.db_service.get_department(department_id)
            if not department:
                return {
                    'success': False,
                    'message': f'Department with ID {department_id} not found',
                    'employees': []
                }
            
            employees = self.db_service.get_employees_by_department(department_id)
            return {
                'success': True,
                'message': f'Found {len(employees)} employees in {department.name}',
                'employees': employees
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving employees by department: {str(e)}',
                'employees': []
            }
    
    # Department Business Logic
    
    def create_department(self, name: str) -> Dict[str, Any]:
        """Create a new department."""
        try:
            department = Department(name=name)
            created_department = self.db_service.create_department(department)
            
            return {
                'success': True,
                'message': f'Department "{created_department.name}" created successfully with ID {created_department.id}',
                'department': created_department
            }
        except ValueError as e:
            return {
                'success': False,
                'message': f'Validation error: {str(e)}',
                'department': None
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error creating department: {str(e)}',
                'department': None
            }
    
    def get_all_departments(self) -> Dict[str, Any]:
        """Get all departments."""
        try:
            departments = self.db_service.get_all_departments()
            return {
                'success': True,
                'message': f'Retrieved {len(departments)} departments',
                'departments': departments
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving departments: {str(e)}',
                'departments': []
            }
    
    def get_department(self, department_id: int) -> Dict[str, Any]:
        """Get a department by ID."""
        try:
            department = self.db_service.get_department(department_id)
            if department:
                return {
                    'success': True,
                    'message': f'Department found: {department.name}',
                    'department': department
                }
            else:
                return {
                    'success': False,
                    'message': f'Department with ID {department_id} not found',
                    'department': None
                }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving department: {str(e)}',
                'department': None
            }
    
    def update_department(self, department_id: int, name: str) -> Dict[str, Any]:
        """Update an existing department."""
        try:
            existing_department = self.db_service.get_department(department_id)
            if not existing_department:
                return {
                    'success': False,
                    'message': f'Department with ID {department_id} not found',
                    'department': None
                }
            
            existing_department.set_name(name)
            success = self.db_service.update_department(existing_department)
            
            if success:
                return {
                    'success': True,
                    'message': f'Department "{existing_department.name}" updated successfully',
                    'department': existing_department
                }
            else:
                return {
                    'success': False,
                    'message': 'Failed to update department',
                    'department': None
                }
        except ValueError as e:
            return {
                'success': False,
                'message': f'Validation error: {str(e)}',
                'department': None
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error updating department: {str(e)}',
                'department': None
            }
    
    def delete_department(self, department_id: int) -> Dict[str, Any]:
        """Delete a department by ID."""
        try:
            # Check if department exists
            existing_department = self.db_service.get_department(department_id)
            if not existing_department:
                return {
                    'success': False,
                    'message': f'Department with ID {department_id} not found',
                    'department': None
                }
            
            # Check if department has employees
            employees_in_dept = self.db_service.get_employees_by_department(department_id)
            if employees_in_dept:
                return {
                    'success': False,
                    'message': f'Cannot delete department "{existing_department.name}" - it has {len(employees_in_dept)} employees. Move or delete employees first.',
                    'department': None
                }
            
            # Delete from database
            success = self.db_service.delete_department(department_id)
            if success:
                return {
                    'success': True,
                    'message': f'Department "{existing_department.name}" deleted successfully',
                    'department': existing_department
                }
            else:
                return {
                    'success': False,
                    'message': 'Failed to delete department',
                    'department': None
                }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error deleting department: {str(e)}',
                'department': None
            }
    
    # Statistics and Reports
    
    def get_employee_statistics(self) -> Dict[str, Any]:
        """Get employee statistics."""
        try:
            total_employees = self.db_service.get_employee_count()
            total_departments = self.db_service.get_department_count()
            
            return {
                'success': True,
                'message': 'Statistics retrieved successfully',
                'statistics': {
                    'total_employees': total_employees,
                    'total_departments': total_departments
                }
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving statistics: {str(e)}',
                'statistics': None
            }
    
    def get_employees_with_department_info(self) -> Dict[str, Any]:
        """Get employees with their department names."""
        try:
            employees_with_dept = self.db_service.get_employees_with_department_info()
            return {
                'success': True,
                'message': f'Retrieved {len(employees_with_dept)} employees with department information',
                'employees': employees_with_dept
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error retrieving employees with department info: {str(e)}',
                'employees': []
            }

