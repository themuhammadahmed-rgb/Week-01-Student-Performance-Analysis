import numpy as np
import pandas as pd

np.random.seed(42)
n = 150

student_ids = np.arange(1, n + 1)
ages = np.random.randint(18,26,size=n)
genders = np.random.choice(['Male', 'Female'], size=n)
attendance = np.random.randint(40, 101, size=n)
study_hours = np.random.randint(1, 11, size=n)

performance = 0.5 * (attendance / 100) + 0.5 * (study_hours / 10)


noise = np.random.normal(0, 10, size=n)
assignment_marks = np.round(
    np.clip(performance * 100 + noise, 0, 100), 1
)

noise = np.random.normal(0, 10, size=n)
quiz_marks = np.round(
    np.clip(performance * 100 + noise, 0, 100), 1
)

noise = np.random.normal(0, 10, size=n)
midterm_marks = np.round(
    np.clip(performance * 100 + noise, 0, 100), 1
)

noise = np.random.normal(0, 10, size=n)
final_exam_marks = np.round(
    np.clip(performance * 100 + noise, 0, 100), 1
)

student_names = []

for i in student_ids:
    student_names.append(f"student_{i}")
    

df = pd.DataFrame({
    'Student_ID': student_ids,
    'Age': ages,
    'Gender': genders,
    'Attendance': attendance,
    'Assignment_Marks': assignment_marks,
    'Quiz_Marks': quiz_marks,
    'Midterm_Marks': midterm_marks,
    'Final_Exam_Marks': final_exam_marks,
    'Study_Hours': study_hours,
    'Student_Name': student_names
})

df["Total_Marks"] = (
    df["Assignment_Marks"] +
    df["Quiz_Marks"] +
    df["Midterm_Marks"] +
    df["Final_Exam_Marks"]
)
df["Average_Marks"] = df["Total_Marks"] / 4