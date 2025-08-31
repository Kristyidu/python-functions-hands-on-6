"""
Task: School Attendance Tracker

Write a function check_attendance(students, present_list) that takes:
students: a list of all student names
present_list: a list of students who are present today
Return a dictionary with students as keys and "Present" or "Absent" as values

students = ["John", "Mary", "Peter", "Alice"]
present_list = ["John", "Alice"]
print(check_attendance(students, present_list))
Expected Output:

{'John': 'Present', 'Mary': 'Absent', 'Peter': 'Absent', 'Alice': 'Present'}

"""
students = ["John", "Mary", "Peter", "Alice"]
present_list = ["John", "Alice"]

def check_attendance(students, present_list):
	present_student = {}	
	if len(present_list) != 0 and len(students) != 0:
		for student in students:
			if student in present_list:
				present_student[student] = "Present"
			else:
				present_student[student] = "Absent"
		return present_student
	else:
		return "Student list is Empty"

print(check_attendance(students, present_list))
