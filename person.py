class Person:
    """Represent a person in the employee management system."""

    def __init__(self, first_name, last_name):
        """Initialize a person's first and last name."""

        self.__first_name = first_name
        self.__last_name = last_name

    def get_first_name(self):
        """Return the person's first name."""

        return self.__first_name

    def get_last_name(self):
        """Return the person's last name."""

        return self.__last_name
