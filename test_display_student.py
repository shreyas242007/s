from display_student import create_student, display_student


def test_create_student():
    student = create_student(
        "Shreyas Naik",
        "2KL24BCA001",
        "KLE Tech",
        "Dharwad",
        "shreyas@example.com",
    )
    assert student["name"] == "Shreyas Naik"
    assert student["usn"] == "2KL24BCA001"
    assert student["college"] == "KLE Tech"
    assert student["city"] == "Dharwad"
    assert student["email"] == "shreyas@example.com"


def test_display_student():
    student = create_student(
        "Asha Rao",
        "2KL24BCA002",
        "KLE Tech",
        "Hubballi",
        "asha@example.com",
    )
    output = display_student(student)
    assert "Name: Asha Rao" in output
    assert "USN: 2KL24BCA002" in output
    assert "College: KLE Tech" in output
    assert "City: Hubballi" in output
    assert "Email: asha@example.com" in output