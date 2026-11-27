from student import student_valid

def test_valid_student():
    assert student_valid(
        "Laxmi",
        "01fe25ica024",
        "KLE Institute of Technology",
        "Hubli"
    ) == True

def test_empty_name():
    assert student_valid(
        "",
        "01fe25ica024",
        "KLE",
        "Hubli"
    ) == False