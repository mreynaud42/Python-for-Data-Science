from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing King Joffrey Baratheon with diamond inheritance."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a King character."""
        super().__init__(first_name, is_alive)

    def get_eyes(self):
        """Return the eye color of the King."""
        return self.eyes

    def set_eyes(self, value):
        """Set the eye color of the King."""
        self.eyes = value

    def get_hairs(self):
        """Return the hair color of the King."""
        return self.hairs

    def set_hairs(self, value):
        """Set the hair color of the King."""
        self.hairs = value
