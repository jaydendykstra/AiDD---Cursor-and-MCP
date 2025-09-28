# Employee Management System

A comprehensive Employee Management System built using MVC (Model-View-Controller) architecture with a console-based user interface and MCP (Model Context Protocol) server for AI interaction.

## Features

- **Full CRUD Operations**: Create, Read, Update, Delete employees and departments
- **MVC Architecture**: Clean separation of concerns with Model, View, and Controller classes
- **Data Validation**: Comprehensive input validation and business rule enforcement
- **Console Interface**: User-friendly console-based UI for all operations
- **MCP Server**: Defined functions for AI to safely interact with the database
- **Search Functionality**: Search employees by name
- **Department Management**: Complete department CRUD operations
- **Statistics**: View system statistics and reports

## Database Schema

The system uses SQLite with two main tables:

### Employees Table
- `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
- `name` (TEXT NOT NULL)
- `department_id` (INTEGER, FOREIGN KEY)
- `salary` (REAL)
- `hire_date` (TEXT)

### Departments Table
- `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
- `name` (TEXT NOT NULL)

## Project Structure

```
├── employee_model.py          # Model classes (Employee, Department)
├── database_service.py        # Database operations and CRUD
├── employee_controller.py     # Business logic and validation
├── console_view.py           # Console UI and user interaction
├── main_app.py               # Main application and menu handling
├── employee_mcp_server.py    # MCP server for AI interaction
├── requirements.txt          # Project dependencies
├── README.md                # This file
└── employees.db             # SQLite database file
```

## Installation and Setup

1. **Prerequisites**: Python 3.7 or higher
2. **No external dependencies**: Uses only Python standard library
3. **Database**: SQLite database file (`employees.db`) is included

## Usage

### Running the Console Application

```bash
python main_app.py
```

The application will start with a welcome message and main menu. Follow the on-screen prompts to:
- Manage employees (add, view, update, delete)
- Manage departments (add, view, update, delete)
- View statistics
- Search employees

### Using the MCP Server

The MCP server provides controlled access to the database for AI interactions:

```python
from employee_mcp_server import EmployeeMCPServer

# Initialize the server
server = EmployeeMCPServer()

# Create an employee
result = server.create_employee(
    name="John Doe",
    department_id=1,
    salary=75000.0,
    hire_date="2024-01-15"
)

# Get all employees
result = server.get_all_employees()

# Search employees
result = server.search_employees("John")
```

## Available MCP Functions

### Employee Management
- `create_employee(name, department_id, salary, hire_date)`
- `get_employee(employee_id)`
- `get_all_employees()`
- `update_employee(employee_id, name, department_id, salary, hire_date)`
- `delete_employee(employee_id)`
- `search_employees(search_term)`
- `get_employees_by_department(department_id)`

### Department Management
- `create_department(name)`
- `get_department(department_id)`
- `get_all_departments()`
- `update_department(department_id, name)`
- `delete_department(department_id)`

### Reporting and Utilities
- `get_employee_statistics()`
- `get_employees_with_department_info()`
- `validate_employee_data(name, department_id, salary, hire_date)`
- `get_database_schema()`
- `get_available_functions()`

## MVC Architecture

### Model (`employee_model.py`)
- `Employee` class: Represents employee data with validation
- `Department` class: Represents department data with validation
- Data validation and business rules enforcement

### View (`console_view.py`)
- `ConsoleView` class: Handles all user interface interactions
- Menu display and user input handling
- Data formatting and display

### Controller (`employee_controller.py`)
- `EmployeeController` class: Handles business logic
- Coordinates between Model and Database Service
- Input validation and error handling

### Database Service (`database_service.py`)
- `DatabaseService` class: Handles all database operations
- CRUD operations for employees and departments
- Database connection management

## Error Handling

The system includes comprehensive error handling:
- Input validation with clear error messages
- Database constraint enforcement
- Business rule validation (e.g., cannot delete department with employees)
- Graceful error recovery and user feedback

## Testing

Test the MCP server functionality:

```bash
python employee_mcp_server.py
```

This will run basic tests to verify all functions work correctly.

## Security Features

- Input validation prevents SQL injection
- Business rule enforcement prevents data inconsistencies
- Controlled access through MCP server functions
- Data validation at multiple levels (Model, Controller, Database)

## Future Enhancements

Potential improvements could include:
- Web-based UI
- User authentication and authorization
- Advanced reporting and analytics
- Data export/import functionality
- Audit logging
- REST API endpoints

## License

This project is provided as-is for educational and demonstration purposes.

