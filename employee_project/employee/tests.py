from django.test import TestCase

# Create your tests here.
from .models import Employee
class EmployeeModelTestCase(TestCase):

    def setUp(self):
        # Create a sample employee for testing
        self.employee = Employee.objects.create(
            name="Aayush",
            email="aayush@gmail.com",
            department="IT",
            salary=50000
        )

    def test_employee_creation(self):
        # Test if the employee was created successfully
        self.assertEqual(self.employee.name, "Aayush")

    def test_employee_email(self):
        # Test if the employee email is correct
        self.assertEqual(self.employee.email, "aayush@gmail.com")

    def test_employee_department(self):
        # Test if the employee department is correct
        self.assertEqual(self.employee.department, "IT")

    def test_employee_salary(self):
        # Test if the employee salary is correct
        self.assertEqual(self.employee.salary, 50000)

    def test_employee_str_method(self):
        # Test the string representation of the employee
        self.assertEqual(str(self.employee), "Aayush")