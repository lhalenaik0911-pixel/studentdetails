def get_student_details():
    name = "Laxmi"
    usn = "01fe25ica024"
    college = "KLE Institute of Technology"
    city = "Hubli"

    return name, usn, college, city


name, usn, college, city = get_student_details()

print("Student Details")
print("-------------------")
print("Name:", name)
print("USN:", usn)
print("College:", college)
print("City:", city)