from datetime import datetime
from typing import Optional, List
import re


class Employee:
    """
    Employee model class representing an employee in the system.
    Follows MVC pattern as the Model component.
    """
    
    def __init__(self, id: Optional[int] = None, name: str = "", 
                 department_id: Optional[int] = None, salary: Optional[float] = None, 
                 hire_date: Optional[str] = None):
        self.id = id
        self.name = name
        self.department_id = department_id
        self.salary = salary
        self.hire_date = hire_date
        self._validate()
    
    def _validate(self):
        """Validate employee data according to business rules."""
        if not self.name or not self.name.strip():
            raise ValueError("Employee name cannot be empty")
        
        if self.name and len(self.name.strip()) < 2:
            raise ValueError("Employee name must be at least 2 characters long")
        
        if self.salary is not None and self.salary < 0:
            raise ValueError("Salary cannot be negative")
        
        if self.department_id is not None and self.department_id <= 0:
            raise ValueError("Department ID must be a positive integer")
        
        if self.hire_date and not self._is_valid_date(self.hire_date):
            raise ValueError("Hire date must be in YYYY-MM-DD format")
    
    def _is_valid_date(self, date_string: str) -> bool:
        """Validate date format (YYYY-MM-DD)."""
        try:
            datetime.strptime(date_string, '%Y-%m-%d')
            return True
        except ValueError:
            return False
    
    def set_name(self, name: str):
        """Set employee name with validation."""
        if not name or not name.strip():
            raise ValueError("Employee name cannot be empty")
        if len(name.strip()) < 2:
            raise ValueError("Employee name must be at least 2 characters long")
        self.name = name.strip()
    
    def set_salary(self, salary: float):
        """Set employee salary with validation."""
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        self.salary = salary
    
    def set_department_id(self, department_id: int):
        """Set department ID with validation."""
        if department_id <= 0:
            raise ValueError("Department ID must be a positive integer")
        self.department_id = department_id
    
    def set_hire_date(self, hire_date: str):
        """Set hire date with validation."""
        if not self._is_valid_date(hire_date):
            raise ValueError("Hire date must be in YYYY-MM-DD format")
        self.hire_date = hire_date
    
    def to_dict(self) -> dict:
        """Convert employee to dictionary for database operations."""
        return {
            'id': self.id,
            'name': self.name,
            'department_id': self.department_id,
            'salary': self.salary,
            'hire_date': self.hire_date
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Employee':
        """Create Employee instance from dictionary."""
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            department_id=data.get('department_id'),
            salary=data.get('salary'),
            hire_date=data.get('hire_date')
        )
    
    def __str__(self) -> str:
        """String representation of employee."""
        return f"Employee(id={self.id}, name='{self.name}', department_id={self.department_id}, salary={self.salary}, hire_date='{self.hire_date}')"
    
    def __repr__(self) -> str:
        """Detailed string representation of employee."""
        return self.__str__()


class Department:
    """
    Department model class representing a department in the system.
    """
    
    def __init__(self, id: Optional[int] = None, name: str = ""):
        self.id = id
        self.name = name
        self._validate()
    
    def _validate(self):
        """Validate department data."""
        if not self.name or not self.name.strip():
            raise ValueError("Department name cannot be empty")
        
        if len(self.name.strip()) < 2:
            raise ValueError("Department name must be at least 2 characters long")
    
    def set_name(self, name: str):
        """Set department name with validation."""
        if not name or not name.strip():
            raise ValueError("Department name cannot be empty")
        if len(name.strip()) < 2:
            raise ValueError("Department name must be at least 2 characters long")
        self.name = name.strip()
    
    def to_dict(self) -> dict:
        """Convert department to dictionary for database operations."""
        return {
            'id': self.id,
            'name': self.name
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Department':
        """Create Department instance from dictionary."""
        return cls(
            id=data.get('id'),
            name=data.get('name', '')
        )
    
    def __str__(self) -> str:
        """String representation of department."""
        return f"Department(id={self.id}, name='{self.name}')"
    
    def __repr__(self) -> str:
        """Detailed string representation of department."""
        return self.__str__()

