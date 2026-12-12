from PyQt6 import QtWidgets
import member_info
from employee import Employee

class EmployeeInfo(QtWidgets.QMainWindow):
    """Control employee information and registration."""

    def __init__(self, employee_manager, mode="add", first_name="", last_name=""):
        """Initialize the employee information window."""

        super().__init__()

        # Store employee manager
        self.employee_manager = employee_manager

        # Store the current mode
        self.mode = mode

        # Create employee information interface
        self.ui = member_info.Ui_MainWindow()
        self.ui.setupUi(self)

        # Change window title
        self.setWindowTitle("Employee Information")

        # Connect Save button
        self.ui.pushButton.clicked.connect(self.save_employee)

        # Fill in names received from the search window
        self.ui.lineEdit.setText(first_name)
        self.ui.lineEdit_2.setText(last_name)

        # Make names read-only if they came from a search
        if first_name:
            self.ui.lineEdit.setReadOnly(True)

        if last_name:
            self.ui.lineEdit_2.setReadOnly(True)

    def save_employee(self):
        """Validate and save employee information."""

        # Get information from the input fields
        first_name = self.ui.lineEdit.text().strip()
        last_name = self.ui.lineEdit_2.text().strip()
        phone = self.ui.lineEdit_3.text().strip()
        email = self.ui.lineEdit_4.text().strip()

        # Validate employee information
        valid, message = self.employee_manager.validate_employee(first_name, last_name, phone, email)

        if not valid:
            QtWidgets.QMessageBox.warning(self, "Invalid Information", message)

            return

        # Create Employee object
        employee = Employee(first_name, last_name, phone, email)

        try:
            # Save employee to CSV
            added = self.employee_manager.add_employee(employee)

            if added:
                QtWidgets.QMessageBox.information(self,"Registration Successful", "Employee was successfully registered.")

                # Return to employee search
                self.return_to_search()

            else:
                QtWidgets.QMessageBox.warning(self,"Duplicate Employee", "This employee is already registered.")

        except RuntimeError as error:
            QtWidgets.QMessageBox.critical(self, "Registration Error", str(error))

    def return_to_search(self):
        """Close information window and return to employee search."""

        self.close()

        # Reopen the search window
        from employee_search_logic import EmployeeSearch

        self.search_window = EmployeeSearch(self.employee_manager)
        self.search_window.show()
