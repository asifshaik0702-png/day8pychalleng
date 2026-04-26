import math

ROLL_NUMBER_LAST_DIGIT = 7
num_students = max(10, ROLL_NUMBER_LAST_DIGIT)

seed = 12345

def custom_random(limit):
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed % limit

def generate_data(n):
    students = []

    for i in range(1, n + 1):
        student_id = "S" + str(i).zfill(3)

        marks = custom_random(101)
        attendance = custom_random(101)
        assignment = custom_random(51)

        performance_index = (marks * 0.6 + assignment * 0.4) * math.log(attendance + 1)

        students.append((student_id, marks, attendance, assignment, performance_index))

    return students

def classify_students(students):
    categories = {}

    for student in students:
        sid = student[0]
        marks = student[1]
        attendance = student[2]

        if marks < 40 or attendance < 50:
            category = "At Risk"
        elif marks > 90 and attendance > 80:
            category = "Top Performer"
        elif 71 <= marks <= 90:
            category = "Good"
        else:
            category = "Average"

        categories[sid] = category

    return categories

def analyze_data(students, categories):
    marks_list = [student[1] for student in students]
    attendance_list = [student[2] for student in students]

    mean_marks = sum(marks_list) / len(marks_list)

    sorted_marks = sorted(marks_list)
    n = len(sorted_marks)

    if n % 2 == 0:
        median_marks = (sorted_marks[n//2 - 1] + sorted_marks[n//2]) / 2
    else:
        median_marks = sorted_marks[n//2]

    variance = sum((x - mean_marks) ** 2 for x in marks_list) / len(marks_list)
    std_marks = math.sqrt(variance)

    max_marks = max(marks_list)
    min_marks = min(marks_list)

    normalized_marks = []

    for x in marks_list:
        if max_marks != min_marks:
            normalized = (x - min_marks) / (max_marks - min_marks)
        else:
            normalized = 0
        normalized_marks.append(normalized)

    mean_attendance = sum(attendance_list) / len(attendance_list)

    numerator = 0
    for i in range(len(students)):
        numerator += (marks_list[i] - mean_marks) * (attendance_list[i] - mean_attendance)

    denominator_marks = math.sqrt(sum((x - mean_marks) ** 2 for x in marks_list))
    denominator_attendance = math.sqrt(sum((x - mean_attendance) ** 2 for x in attendance_list))

    if denominator_marks != 0 and denominator_attendance != 0:
        correlation = numerator / (denominator_marks * denominator_attendance)
    else:
        correlation = 0

    consistent = std_marks < 15
    attendance_risk = len([x for x in attendance_list if x < 50]) > 3
    high_achievement = list(categories.values()).count("Top Performer") >= 2

    if consistent:
        system_insight = "Stable Academic System"
    elif attendance_risk:
        system_insight = "Critical Attention Required"
    else:
        system_insight = "Moderate Performance"

    summary_tuple = (mean_marks, std_marks, max_marks)

    return {
        "Mean Marks": mean_marks,
        "Median Marks": median_marks,
        "Standard Deviation": std_marks,
        "Correlation": correlation,
        "Normalized Marks": normalized_marks,
        "Consistency": consistent,
        "Attendance Risk": attendance_risk,
        "High Achievement": high_achievement,
        "Summary Tuple": summary_tuple,
        "System Insight": system_insight
    }

students_data = generate_data(num_students)

student_dict = {}

for student in students_data:
    student_dict[student[0]] = {
        "marks": student[1],
        "attendance": student[2],
        "assignment": student[3],
        "performance_index": student[4]
    }

student_ids = set([student[0] for student in students_data])

categories = classify_students(students_data)

statistics = analyze_data(students_data, categories)

print("STUDENT RECORDS")
for student in students_data:
    print(student)

print("\nSTUDENT DICTIONARY")
for key in student_dict:
    print(key, student_dict[key])

print("\nUNIQUE STUDENT IDS")
print(student_ids)

print("\nCLASSIFIED STUDENTS")
for key in categories:
    print(key, ":", categories[key])

print("\nSTATISTICAL SUMMARY")
for key in statistics:
    print(key, ":", statistics[key])