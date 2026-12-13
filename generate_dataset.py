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
    'Student_Name': student_names,
    'Age': ages,
    'Gender': genders,
    'Attendance_Percentage': attendance,
    'Assignment_Marks': assignment_marks,
    'Quiz_Marks': quiz_marks,
    'Midterm_Marks': midterm_marks,
    'Final_Exam_Marks': final_exam_marks,
    'Study_Hours_Per_Day': study_hours
})

# Whole-number columns must be decimal before they can hold missing values
df = df.astype({'Attendance_Percentage': float, 'Study_Hours_Per_Day': float})

# Missing values
df.loc[2, "Assignment_Marks"] = np.nan
df.loc[5, "Attendance_Percentage"] = np.nan
df.loc[20, "Quiz_Marks"] = np.nan
df.loc[35, "Midterm_Marks"] = np.nan
df.loc[60, "Study_Hours_Per_Day"] = np.nan

# Invalid values
df.loc[10, "Assignment_Marks"] = 120
df.loc[15, "Attendance_Percentage"] = 110
df.loc[25, "Quiz_Marks"] = -5

# Inconsistent gender spelling
df.loc[7, "Gender"] = "male"
df.loc[17, "Gender"] = "M"
df.loc[30, "Gender"] = "FEMALE"
df.loc[50, "Gender"] = "f"

# Duplicate rows (4 copies at the bottom)
df = pd.concat([df, df.iloc[[0, 1, 2, 3]]], ignore_index=True)

df.to_csv("data/students_performance.csv", index=False)