from person import Person

class Employee(Person):
    """Represent an employee."""

    def __init__(self, first_name, last_name, phone, email):
        """Initialize an employee's information."""

        super().__init__(first_name, last_name)

        self.__phone = phone
        self.__email = email

    def get_phone(self):
        """Return the employee's phone number."""

        return self.__phone

    def get_email(self):
        """Return the employee's email address."""

        return self.__email

    def set_phone(self, phone):
        """Update the employee's phone number."""

        self.__phone = phone

    def set_email(self, email):
        """Update the employee's email address."""

        self.__email = email

    def get_employee_info(self):
        """Return all employee information as a dictionary."""

        return {"First Name": self.get_first_name(), "Last Name": self.get_last_name(), "Phone": self.__phone, "Email": self.__email}
