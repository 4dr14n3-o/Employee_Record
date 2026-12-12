import sys
from PyQt6 import QtWidgets
from employee_manager import EmployeeManager


def main():
    """
    Start the Employee Management System.

    Initialize the employee manager and open the search window.
    """

    app = QtWidgets.QApplication(sys.argv)

    try:
        #Create the employee manager
        employee_manager = EmployeeManager("employees.csv")

        #Import the employee search logic
        from employee_search_logic import EmployeeSearch

        #Open the search window
        window = EmployeeSearch(employee_manager)
        window.show()

        #Start the application
        sys.exit(app.exec())

    except (RuntimeError, OSError) as error:
        QtWidgets.QMessageBox.critical(None, "Application Error", str(error))

if __name__ == "__main__":
    main()
