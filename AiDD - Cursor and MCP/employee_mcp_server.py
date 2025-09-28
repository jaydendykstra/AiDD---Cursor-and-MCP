"""
MCP (Model Context Protocol) Server for Employee Database Management
This file defines clear functions that guide AI interaction with the employee database.
"""

import json
from typing import Dict, List, Any, Optional
from database_service import DatabaseService
from employee_controller import EmployeeController
from employee_model import Employee, Department


class EmployeeMCPServer:
    """
    MCP Server that provides controlled access to the employee database.
    This ensures AI interactions follow proper business rules and validation.
    """
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_service = DatabaseService(db_path)
        self.controller = EmployeeController(self.db_service)
    
    # Employee Management Functions
    
    def create_employee(self, name: str, department_id: Optional[int] = None, 
                       salary: Optional[float] = None, hire_date: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a new employee in the database.
        
        Args:
            name (str): Employee's full name (required)
            department_id (int, optional): ID of the department
            salary (float, optional): Employee's salary
            hire_date (str, optional): Hire date in YYYY-MM-DD format
        
        Returns:
            Dict containing success status, message, and employee data
        """
        return self.controller.create_employee(name, department_id, salary, hire_date)
    
    def get_employee(self, employee_id: int) -> Dict[str, Any]:
        """
        Retrieve an employee by their ID.
        
        Args:
            employee_id (int): The employee's unique ID
        
        Returns:
            Dict containing success status, message, and employee data
        """
        return self.controller.get_employee(employee_id)
    
    def get_all_employees(self) -> Dict[str, Any]:
        """
        Retrieve all employees from the database.
        
        Returns:
            Dict containing success status, message, and list of employees
        """
        return self.controller.get_all_employees()
    
    def update_employee(self, employee_id: int, name: Optional[str] = None,
                       department_id: Optional[int] = None, salary: Optional[float] = None,
                       hire_date: Optional[str] = None) -> Dict[str, Any]:
        """
        Update an existing employee's information.
        
        Args:
            employee_id (int): The employee's unique ID
            name (str, optional): New name
            department_id (int, optional): New department ID
            salary (float, optional): New salary
            hire_date (str, optional): New hire date in YYYY-MM-DD format
        
        Returns:
            Dict containing success status, message, and updated employee data
        """
        return self.controller.update_employee(employee_id, name, department_id, salary, hire_date)
    
    def delete_employee(self, employee_id: int) -> Dict[str, Any]:
        """
        Delete an employee from the database.
        
        Args:
            employee_id (int): The employee's unique ID
        
        Returns:
            Dict containing success status and message
        """
        return self.controller.delete_employee(employee_id)
    
    def search_employees(self, search_term: str) -> Dict[str, Any]:
        """
        Search employees by name.
        
        Args:
            search_term (str): Search term to match against employee names
        
        Returns:
            Dict containing success status, message, and list of matching employees
        """
        return self.controller.search_employees(search_term)
    
    def get_employees_by_department(self, department_id: int) -> Dict[str, Any]:
        """
        Get all employees in a specific department.
        
        Args:
            department_id (int): The department's unique ID
        
        Returns:
            Dict containing success status, message, and list of employees
        """
        return self.controller.get_employees_by_department(department_id)
    
    # Department Management Functions
    
    def create_department(self, name: str) -> Dict[str, Any]:
        """
        Create a new department.
        
        Args:
            name (str): Department name
        
        Returns:
            Dict containing success status, message, and department data
        """
        return self.controller.create_department(name)
    
    def get_department(self, department_id: int) -> Dict[str, Any]:
        """
        Retrieve a department by its ID.
        
        Args:
            department_id (int): The department's unique ID
        
        Returns:
            Dict containing success status, message, and department data
        """
        return self.controller.get_department(department_id)
    
    def get_all_departments(self) -> Dict[str, Any]:
        """
        Retrieve all departments from the database.
        
        Returns:
            Dict containing success status, message, and list of departments
        """
        return self.controller.get_all_departments()
    
    def update_department(self, department_id: int, name: str) -> Dict[str, Any]:
        """
        Update an existing department's name.
        
        Args:
            department_id (int): The department's unique ID
            name (str): New department name
        
        Returns:
            Dict containing success status, message, and updated department data
        """
        return self.controller.update_department(department_id, name)
    
    def delete_department(self, department_id: int) -> Dict[str, Any]:
        """
        Delete a department from the database.
        Note: Department cannot be deleted if it has employees.
        
        Args:
            department_id (int): The department's unique ID
        
        Returns:
            Dict containing success status and message
        """
        return self.controller.delete_department(department_id)
    
    # Reporting and Statistics Functions
    
    def get_employee_statistics(self) -> Dict[str, Any]:
        """
        Get system statistics including total employees and departments.
        
        Returns:
            Dict containing success status, message, and statistics
        """
        return self.controller.get_employee_statistics()
    
    def get_employees_with_department_info(self) -> Dict[str, Any]:
        """
        Get all employees with their department names included.
        
        Returns:
            Dict containing success status, message, and list of employees with department info
        """
        return self.controller.get_employees_with_department_info()
    
    # Utility Functions
    
    def validate_employee_data(self, name: str, department_id: Optional[int] = None,
                              salary: Optional[float] = None, hire_date: Optional[str] = None) -> Dict[str, Any]:
        """
        Validate employee data without creating the employee.
        
        Args:
            name (str): Employee's full name
            department_id (int, optional): ID of the department
            salary (float, optional): Employee's salary
            hire_date (str, optional): Hire date in YYYY-MM-DD format
        
        Returns:
            Dict containing validation status and any error messages
        """
        try:
            # Check if department exists
            if department_id and not self.db_service.get_department(department_id):
                return {
                    'valid': False,
                    'message': f'Department with ID {department_id} does not exist'
                }
            
            # Create temporary employee for validation
            employee = Employee(
                name=name,
                department_id=department_id,
                salary=salary,
                hire_date=hire_date
            )
            
            return {
                'valid': True,
                'message': 'Employee data is valid'
            }
            
        except ValueError as e:
            return {
                'valid': False,
                'message': f'Validation error: {str(e)}'
            }
        except Exception as e:
            return {
                'valid': False,
                'message': f'Error validating employee data: {str(e)}'
            }
    
    def get_database_schema(self) -> Dict[str, Any]:
        """
        Get the database schema information.
        
        Returns:
            Dict containing database schema details
        """
        return {
            'success': True,
            'message': 'Database schema retrieved successfully',
            'schema': {
                'employees': {
                    'id': 'INTEGER PRIMARY KEY AUTOINCREMENT',
                    'name': 'TEXT NOT NULL',
                    'department_id': 'INTEGER (FOREIGN KEY)',
                    'salary': 'REAL',
                    'hire_date': 'TEXT'
                },
                'departments': {
                    'id': 'INTEGER PRIMARY KEY AUTOINCREMENT',
                    'name': 'TEXT NOT NULL'
                }
            }
        }
    
    def get_available_functions(self) -> List[Dict[str, Any]]:
        """
        Get a list of all available MCP functions.
        
        Returns:
            List of function definitions with descriptions and parameters
        """
        return [
            {
                'name': 'create_employee',
                'description': 'Create a new employee in the database',
                'parameters': ['name (str)', 'department_id (int, optional)', 'salary (float, optional)', 'hire_date (str, optional)']
            },
            {
                'name': 'get_employee',
                'description': 'Retrieve an employee by their ID',
                'parameters': ['employee_id (int)']
            },
            {
                'name': 'get_all_employees',
                'description': 'Retrieve all employees from the database',
                'parameters': []
            },
            {
                'name': 'update_employee',
                'description': 'Update an existing employee\'s information',
                'parameters': ['employee_id (int)', 'name (str, optional)', 'department_id (int, optional)', 'salary (float, optional)', 'hire_date (str, optional)']
            },
            {
                'name': 'delete_employee',
                'description': 'Delete an employee from the database',
                'parameters': ['employee_id (int)']
            },
            {
                'name': 'search_employees',
                'description': 'Search employees by name',
                'parameters': ['search_term (str)']
            },
            {
                'name': 'get_employees_by_department',
                'description': 'Get all employees in a specific department',
                'parameters': ['department_id (int)']
            },
            {
                'name': 'create_department',
                'description': 'Create a new department',
                'parameters': ['name (str)']
            },
            {
                'name': 'get_department',
                'description': 'Retrieve a department by its ID',
                'parameters': ['department_id (int)']
            },
            {
                'name': 'get_all_departments',
                'description': 'Retrieve all departments from the database',
                'parameters': []
            },
            {
                'name': 'update_department',
                'description': 'Update an existing department\'s name',
                'parameters': ['department_id (int)', 'name (str)']
            },
            {
                'name': 'delete_department',
                'description': 'Delete a department from the database',
                'parameters': ['department_id (int)']
            },
            {
                'name': 'get_employee_statistics',
                'description': 'Get system statistics including total employees and departments',
                'parameters': []
            },
            {
                'name': 'get_employees_with_department_info',
                'description': 'Get all employees with their department names included',
                'parameters': []
            },
            {
                'name': 'validate_employee_data',
                'description': 'Validate employee data without creating the employee',
                'parameters': ['name (str)', 'department_id (int, optional)', 'salary (float, optional)', 'hire_date (str, optional)']
            },
            {
                'name': 'get_database_schema',
                'description': 'Get the database schema information',
                'parameters': []
            },
            {
                'name': 'get_available_functions',
                'description': 'Get a list of all available MCP functions',
                'parameters': []
            }
        ]


# Example usage and testing functions
def test_mcp_server():
    """Test the MCP server functions."""
    server = EmployeeMCPServer()
    
    print("Testing MCP Server Functions:")
    print("=" * 50)
    
    # Test getting all employees
    result = server.get_all_employees()
    print(f"Get all employees: {result['success']} - {result['message']}")
    
    # Test getting all departments
    result = server.get_all_departments()
    print(f"Get all departments: {result['success']} - {result['message']}")
    
    # Test statistics
    result = server.get_employee_statistics()
    print(f"Get statistics: {result['success']} - {result['message']}")
    if result['success']:
        print(f"  Total employees: {result['statistics']['total_employees']}")
        print(f"  Total departments: {result['statistics']['total_departments']}")
    
    # Test available functions
    functions = server.get_available_functions()
    print(f"\nAvailable functions: {len(functions)}")
    for func in functions[:3]:  # Show first 3
        print(f"  - {func['name']}: {func['description']}")


if __name__ == "__main__":
    test_mcp_server()

