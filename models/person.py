"""
person.py

Defines the Person base class for the Project Management CLI.
"""

class Person:
    """Represents a generic person."""

    id_counter = 1

    def __init__(self, name, email):
        """
        Initialize a Person object.

        Args:
            name (str): Person's name.
            email (str): Person's email.
        """
        self._id = Person.id_counter
        Person.id_counter += 1

        self.name = name
        self.email = email

    @property
    def id(self):
        """Return the person's unique ID."""
        return self._id

    @property
    def name(self):
        """Get the person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Set the person's name."""
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value

    @property
    def email(self):
        """Get the person's email."""
        return self._email

    @email.setter
    def email(self, value):
        """Set the person's email."""
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value

    def to_dict(self):
        """Convert the object to a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    def __str__(self):
        """Readable string representation."""
        return f"{self.id} | {self.name} | {self.email}"