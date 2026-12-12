import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate and return a random 15-character lowercase string ID."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """Dataclass representing a student with auto-generated login and ID."""

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """Initialize non-init fields login and id after instantiation."""
        self.login = self.name[0].upper() + self.surname.lower()
        self.id = generate_id()
