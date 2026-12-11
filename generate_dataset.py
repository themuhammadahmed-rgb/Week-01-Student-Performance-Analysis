import numpy as np
import pandas as pd

np.random.seed(42)
n = 150

student_ids = np.arange(1, n + 1)
ages = np.random.randint(18,26,size=n)
genders = np.random.choice(['Male', 'Female'], size=n)
attendance = np.random.randint(40, 101, size=n)
assignment_marks = np.random.randint(0, 101, size=n)
quiz_marks = np.random.randint(0, 101, size=n)
midterm_marks = np.random.randint(0, 101, size=n)
final_exam_marks = np.random.randint(0, 101, size=n)