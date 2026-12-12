import csv
import os
import re
from employee import Employee

class EmployeeManager:
    """Manage employee records stored in a CSV file."""

    def __init__(self, csv_file="employees.csv"):
        """Initialize the employee manager and CSV file."""

        self.__csv_file = csv_file

        self.create_csv_file()

    def create_csv_file(self):
        """Create the CSV file if it does not already exist."""

        if not os.path.exists(self.__csv_file):

            try:

                with open(self.__csv_file, "w", newline="", encoding="utf-8") as file:

                    fieldnames = ["First Name", "Last Name", "Phone", "Email"]
                    writer = csv.DictWriter(file, fieldnames=fieldnames)
                    writer.writeheader()

            except OSError as error:

                raise RuntimeError("Unable to create employee CSV file.") from error

    def read_employees(self):
        """Read employee records from the CSV file."""

        employees = []

        try:

            with open(self.__csv_file, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    employee = Employee(row["First Name"], row["Last Name"], row["Phone"], row["Email"])
                    employees.append(employee)

        except (OSError, csv.Error, KeyError) as error:

            raise RuntimeError("Unable to read employee records.") from error

        return employees

    def validate_name(self, name):
        """Check that a name contains letters only."""

        return bool(name) and name.isalpha()

    def validate_phone(self, phone):
        """Check that a phone number contains 7 to 15 digits."""

        digits = re.sub(r"[\s()+-]", "", phone)

        return digits.isdigit() and 7 <= len(digits) <= 15

    def validate_email(self, email):
        """Check that an email address has a valid basic format."""

        pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        return bool(re.fullmatch(pattern, email))

    def validate_employee(self, first_name, last_name, phone, email):
        """Validate all employee information before saving."""

        first_name = first_name.strip()
        last_name = last_name.strip()
        phone = phone.strip()
        email = email.strip()

        if not self.validate_name(first_name):
            return False, "First name must contain letters only."

        if not self.validate_name(last_name):
            return False, "Last name must contain letters only."

        if not self.validate_phone(phone):
            return False, "Enter a valid phone number."

        if not self.validate_email(email):
            return False, "Enter a valid email address."

        return True, "Employee information is valid."

    def find_employee(self, first_name, last_name):
        """Search for an employee using first and last name."""

        employees = self.read_employees()

        for employee in employees:

            if employee.get_first_name().lower() == first_name.lower() and employee.get_last_name().lower() == last_name.lower():
                return employee

        return None

    def add_employee(self, employee):
        """Add a new employee if the employee is not already registered."""

        if self.find_employee(employee.get_first_name(), employee.get_last_name()) is not None:
            return False

        try:

            with open(self.__csv_file, "a", newline="", encoding="utf-8") as file:

                writer = csv.DictWriter(file, fieldnames=["First Name", "Last Name", "Phone", "Email"])

                writer.writerow(employee.get_employee_info())

        except (OSError, csv.Error) as error:

            raise RuntimeError("Unable to save employee information.") from error

        return True

    def update_employee(self, first_name, last_name, phone, email):
        """Update the phone and email of an existing employee."""

        employees = self.read_employees()

        employee_found = False

        for employee in employees:

            if employee.get_first_name().lower() == first_name.lower() and employee.get_last_name().lower() == last_name.lower():
                employee.set_phone(phone)
                employee.set_email(email)

                employee_found = True
                break

        if not employee_found:
            return False

        self.write_employees(employees)

        return True

    def remove_employee(self, first_name, last_name):
        """Remove an employee from the CSV file."""

        employees = self.read_employees()

        updated_employees = []

        employee_found = False

        for employee in employees:

            if employee.get_first_name().lower() == first_name.lower() and employee.get_last_name().lower() == last_name.lower():

                employee_found = True

            else:

                updated_employees.append(employee)

        if not employee_found:
            return False

        self.write_employees(updated_employees)

        return True

    def write_employees(self, employees):
        """Rewrite the CSV file with the supplied employee records."""

        try:

            with open(self.__csv_file, "w", newline="", encoding="utf-8") as file:

                fieldnames = ["First Name", "Last Name", "Phone", "Email"]

                writer = csv.DictWriter(file, fieldnames=fieldnames)

                writer.writeheader()

                for employee in employees:
                    writer.writerow(employee.get_employee_info())

        except (OSError, csv.Error) as error:

            raise RuntimeError("Unable to update employee records.") from error
