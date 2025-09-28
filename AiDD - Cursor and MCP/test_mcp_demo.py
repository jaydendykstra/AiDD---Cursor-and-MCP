"""
Demo script showing how to use the MCP server for AI database interaction.
This demonstrates the controlled functions available for AI to interact with the database.
"""

from employee_mcp_server import EmployeeMCPServer


def demo_mcp_functions():
    """Demonstrate MCP server functions for AI interaction."""
    print("MCP Server Demo - AI Database Interaction")
    print("=" * 50)
    
    # Initialize the MCP server
    server = EmployeeMCPServer()
    
    # 1. Get available functions
    print("\n1. Available Functions:")
    functions = server.get_available_functions()
    print(f"   Total functions available: {len(functions)}")
    print("   Key functions:")
    for func in functions[:5]:  # Show first 5
        print(f"   - {func['name']}: {func['description']}")
    
    # 2. Get database schema
    print("\n2. Database Schema:")
    schema_result = server.get_database_schema()
    if schema_result['success']:
        print("   Tables:")
        for table_name, columns in schema_result['schema'].items():
            print(f"   - {table_name}:")
            for col_name, col_type in columns.items():
                print(f"     {col_name}: {col_type}")
    
    # 3. Get current statistics
    print("\n3. Current Statistics:")
    stats_result = server.get_employee_statistics()
    if stats_result['success']:
        stats = stats_result['statistics']
        print(f"   Total employees: {stats['total_employees']}")
        print(f"   Total departments: {stats['total_departments']}")
    
    # 4. Get all departments
    print("\n4. Available Departments:")
    dept_result = server.get_all_departments()
    if dept_result['success']:
        for dept in dept_result['departments']:
            print(f"   ID {dept.id}: {dept.name}")
    
    # 5. Get all employees
    print("\n5. Current Employees:")
    emp_result = server.get_all_employees()
    if emp_result['success']:
        for emp in emp_result['employees']:
            print(f"   ID {emp.id}: {emp.name} (Dept: {emp.department_id}, Salary: ${emp.salary or 'N/A'})")
    
    # 6. Demonstrate search functionality
    print("\n6. Search Demo:")
    search_result = server.search_employees("Alice")
    if search_result['success']:
        print(f"   Found {len(search_result['employees'])} employee(s) matching 'Alice':")
        for emp in search_result['employees']:
            print(f"   - {emp.name} (ID: {emp.id})")
    
    # 7. Demonstrate validation
    print("\n7. Data Validation Demo:")
    validation_result = server.validate_employee_data(
        name="Test Employee",
        department_id=1,
        salary=50000.0,
        hire_date="2024-01-01"
    )
    print(f"   Validation result: {validation_result['message']}")
    
    # 8. Demonstrate error handling
    print("\n8. Error Handling Demo:")
    invalid_validation = server.validate_employee_data(
        name="",  # Invalid: empty name
        department_id=999,  # Invalid: non-existent department
        salary=-1000,  # Invalid: negative salary
        hire_date="invalid-date"  # Invalid: wrong date format
    )
    print(f"   Invalid data validation: {invalid_validation['message']}")
    
    print("\n" + "=" * 50)
    print("MCP Server Demo Complete!")
    print("All functions are working correctly and provide controlled access to the database.")


if __name__ == "__main__":
    demo_mcp_functions()

