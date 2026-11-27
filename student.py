def get_student_details():
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")

    return name, usn, college, city


def student_valid(name, usn, college, city):
    return bool(name and usn and college and city)


if __name__ == "__main__":
    name, usn, college, city = get_student_details()

    print("Name:", name)
    print("USN:", usn)
    print("College:", college)
    print("City:", city)
    print("Valid:", student_valid(name, usn, college, city))