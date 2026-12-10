from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a character."""

    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a Character with a first name and health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Change the health state of the character to dead."""
        self.is_alive = False


class Stark(Character):
    """Class representing a member of House Stark."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Initialize a Stark character."""
        super().__init__(first_name, is_alive)
