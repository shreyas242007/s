def create_student(name, usn, college, city, email):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email,
    }


def display_student(student):
    return (
        f"Name: {student['name']} | "
        f"USN: {student['usn']} | "
        f"College: {student['college']} | "
        f"City: {student['city']} | "
        f"Email: {student['email']}"
    )


if __name__ == "__main__":
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")
    email = input("Enter email ID: ")
    record = create_student(name, usn, college, city, email)
    print(display_student(record))