from new_student import Student


def main() -> None:
    """Test the Student dataclass."""
    try:
        student = Student(name="Edward", surname="agle")
        print(student)
    except TypeError as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
