from PyQt6 import QtWidgets

import member_search
import add_member
import remove_member


class EmployeeSearch(QtWidgets.QMainWindow):
    """Control employee searches and the next actions."""

    def __init__(self, employee_manager):
        """Initialize the employee search window."""

        super().__init__()

        #Store the employee manager
        self.employee_manager = employee_manager

        #Create the search interface
        self.ui = member_search.Ui_MainWindow()
        self.ui.setupUi(self)

        #Connect Search and Cancel buttons
        self.ui.pushButton.clicked.connect(self.search_employee)
        self.ui.pushButton_2.clicked.connect(self.cancel_search)

    def search_employee(self):
        """Validate the names and search for an employee."""

        #Get the names entered by the user
        first_name = self.ui.lineEdit.text().strip()
        last_name = self.ui.lineEdit_2.text().strip()

        #Validate first name
        if not self.employee_manager.validate_name(first_name):
            QtWidgets.QMessageBox.warning(self, "Invalid Input", "First name must contain letters only.")
            return

        #Validate last name
        if not self.employee_manager.validate_name(last_name):
            QtWidgets.QMessageBox.warning(self, "Invalid Input", "Last name must contain letters only.")
            return

        try:
            #Search for the employee in the CSV file
            employee = self.employee_manager.find_employee(first_name, last_name)

            if employee is not None:
                #Employee was found
                self.open_remove_window(employee)

            else:
                #Employee was not found
                self.open_add_window(first_name, last_name)

        except RuntimeError as error:
            QtWidgets.QMessageBox.critical(self, "Search Error", str(error))

    def open_remove_window(self, employee):
        """Display employee information and ask about removal."""

        #Create the removal window
        self.remove_window = QtWidgets.QMainWindow()
        self.remove_ui = remove_member.Ui_MainWindow()
        self.remove_ui.setupUi(self.remove_window)

        #Display employee information
        employee_info = f"Employee found!\n\nFirst Name: {employee.get_first_name()}\nLast Name: {employee.get_last_name()}\nPhone: {employee.get_phone()}\nEmail: {employee.get_email()}\n\nWould you like to remove this employee?"

        self.remove_ui.label.setText(employee_info)
        self.remove_ui.label.setGeometry(20, 10, 260, 140)
        self.remove_ui.label.setWordWrap(True)

        #Adjust window and button positions
        self.remove_window.resize(300, 220)
        self.remove_ui.pushButton.move(40, 165)
        self.remove_ui.pushButton_2.move(140, 165)

        #Connect YES and NO buttons
        self.remove_ui.pushButton.clicked.connect(lambda: self.confirm_removal(employee))

        self.remove_ui.pushButton_2.clicked.connect(self.cancel_removal)

        #Hide search window and display removal window
        self.hide()
        self.remove_window.show()

    def confirm_removal(self, employee):
        """Remove the selected employee from the CSV file."""

        try:
            removed = self.employee_manager.remove_employee(employee.get_first_name(), employee.get_last_name())

            if removed:
                QtWidgets.QMessageBox.information(self.remove_window, "Employee Removed",
                                                  "Employee was successfully removed.")
            else:
                QtWidgets.QMessageBox.warning(self.remove_window, "Not Found", "Employee could not be found.")

        except RuntimeError as error:
            QtWidgets.QMessageBox.critical(self.remove_window, "Removal Error", str(error))

        finally:
            #Close removal window and return to search
            self.remove_window.close()
            self.show()

    def cancel_removal(self):
        """Cancel removal and return to the search window."""

        self.remove_window.close()
        self.show()

    def open_add_window(self, first_name, last_name):
        """Ask the user whether to register a new employee."""

        #Create Add Employee confirmation window
        self.add_window = QtWidgets.QMainWindow()
        self.add_ui = add_member.Ui_MainWindow()
        self.add_ui.setupUi(self.add_window)

        #Update confirmation message
        self.add_ui.label.setText("Employee not found. Add employee?")

        #Connect YES and NO buttons
        self.add_ui.pushButton.clicked.connect(lambda: self.confirm_addition(first_name, last_name))

        self.add_ui.pushButton_2.clicked.connect(self.cancel_addition)

        #Hide search window and display confirmation
        self.hide()
        self.add_window.show()

    def confirm_addition(self, first_name, last_name):
        """Open the employee information window."""

        from employee_info_logic import EmployeeInfo

        self.add_window.close()

        #Open employee information window
        self.info_window = EmployeeInfo(self.employee_manager, mode="add", first_name=first_name, last_name=last_name)

        self.info_window.show()

    def cancel_addition(self):
        """Cancel employee registration and return to search."""

        self.add_window.close()
        self.show()

    def cancel_search(self):
        """Close the employee search window."""

        self.close()
