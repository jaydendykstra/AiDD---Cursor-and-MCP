import sqlite3
from typing import List, Optional, Dict, Any
from employee_model import Employee, Department


class DatabaseService:
    """
    Database service class for handling all database operations.
    Provides CRUD operations for employees and departments.
    """
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        """Initialize database connection and create tables if they don't exist."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Create departments table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS departments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL
                )
            ''')
            
            # Create employees table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    department_id INTEGER,
                    salary REAL,
                    hire_date TEXT,
                    FOREIGN KEY (department_id) REFERENCES departments(id)
                )
            ''')
            
            conn.commit()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection."""
        return sqlite3.connect(self.db_path)
    
    # Employee CRUD Operations
    
    def create_employee(self, employee: Employee) -> Employee:
        """Create a new employee in the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO employees (name, department_id, salary, hire_date)
                VALUES (?, ?, ?, ?)
            ''', (employee.name, employee.department_id, employee.salary, employee.hire_date))
            
            employee.id = cursor.lastrowid
            conn.commit()
            return employee
    
    def get_employee(self, employee_id: int) -> Optional[Employee]:
        """Get an employee by ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM employees WHERE id = ?', (employee_id,))
            row = cursor.fetchone()
            
            if row:
                return Employee(
                    id=row[0],
                    name=row[1],
                    department_id=row[2],
                    salary=row[3],
                    hire_date=row[4]
                )
            return None
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees from the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM employees ORDER BY id')
            rows = cursor.fetchall()
            
            employees = []
            for row in rows:
                employees.append(Employee(
                    id=row[0],
                    name=row[1],
                    department_id=row[2],
                    salary=row[3],
                    hire_date=row[4]
                ))
            return employees
    
    def update_employee(self, employee: Employee) -> bool:
        """Update an existing employee."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE employees 
                SET name = ?, department_id = ?, salary = ?, hire_date = ?
                WHERE id = ?
            ''', (employee.name, employee.department_id, employee.salary, 
                  employee.hire_date, employee.id))
            
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_employee(self, employee_id: int) -> bool:
        """Delete an employee by ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM employees WHERE id = ?', (employee_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def search_employees(self, search_term: str) -> List[Employee]:
        """Search employees by name."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM employees 
                WHERE name LIKE ? 
                ORDER BY id
            ''', (f'%{search_term}%',))
            rows = cursor.fetchall()
            
            employees = []
            for row in rows:
                employees.append(Employee(
                    id=row[0],
                    name=row[1],
                    department_id=row[2],
                    salary=row[3],
                    hire_date=row[4]
                ))
            return employees
    
    def get_employees_by_department(self, department_id: int) -> List[Employee]:
        """Get all employees in a specific department."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM employees 
                WHERE department_id = ? 
                ORDER BY name
            ''', (department_id,))
            rows = cursor.fetchall()
            
            employees = []
            for row in rows:
                employees.append(Employee(
                    id=row[0],
                    name=row[1],
                    department_id=row[2],
                    salary=row[3],
                    hire_date=row[4]
                ))
            return employees
    
    # Department CRUD Operations
    
    def create_department(self, department: Department) -> Department:
        """Create a new department in the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO departments (name) VALUES (?)', (department.name,))
            department.id = cursor.lastrowid
            conn.commit()
            return department
    
    def get_department(self, department_id: int) -> Optional[Department]:
        """Get a department by ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM departments WHERE id = ?', (department_id,))
            row = cursor.fetchone()
            
            if row:
                return Department(id=row[0], name=row[1])
            return None
    
    def get_all_departments(self) -> List[Department]:
        """Get all departments from the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM departments ORDER BY id')
            rows = cursor.fetchall()
            
            departments = []
            for row in rows:
                departments.append(Department(id=row[0], name=row[1]))
            return departments
    
    def update_department(self, department: Department) -> bool:
        """Update an existing department."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('UPDATE departments SET name = ? WHERE id = ?', 
                         (department.name, department.id))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_department(self, department_id: int) -> bool:
        """Delete a department by ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM departments WHERE id = ?', (department_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    # Utility Methods
    
    def get_employee_count(self) -> int:
        """Get total number of employees."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM employees')
            return cursor.fetchone()[0]
    
    def get_department_count(self) -> int:
        """Get total number of departments."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM departments')
            return cursor.fetchone()[0]
    
    def get_employees_with_department_info(self) -> List[Dict[str, Any]]:
        """Get employees with their department names."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT e.id, e.name, e.department_id, e.salary, e.hire_date, d.name as department_name
                FROM employees e
                LEFT JOIN departments d ON e.department_id = d.id
                ORDER BY e.id
            ''')
            rows = cursor.fetchall()
            
            result = []
            for row in rows:
                result.append({
                    'id': row[0],
                    'name': row[1],
                    'department_id': row[2],
                    'salary': row[3],
                    'hire_date': row[4],
                    'department_name': row[5]
                })
            return result

