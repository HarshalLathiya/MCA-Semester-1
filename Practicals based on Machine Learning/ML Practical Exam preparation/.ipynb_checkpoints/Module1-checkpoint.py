
# ============================================================
# STUDENT PERFORMANCE AND DATASET ANALYSIS SYSTEM
# Module I - Machine Learning Practical Examination
# Python + NumPy + Pandas
# ============================================================

import numpy as np
import pandas as pd
import os

# ============================================================
# 1. PYTHON LISTS, TUPLES AND DICTIONARIES
# ============================================================

student_names = ["Rahul", "Priya", "Amit", "Neha", "Karan"]

student_ages = (21, 22, 20, 21, 23)

student_marks = {
    "Rahul": 85,
    "Priya": 90,
    "Amit": 35,
    "Neha": 95,
    "Karan": 80
}

print("\n========== PYTHON DATA STRUCTURES ==========")

# List operations
student_names.append("Isha")
student_names.remove("Karan")

print("Student Names:", student_names)
print("First Student:", student_names[0])
print("First Three Students:", student_names[0:3])

# Tuple operations
print("Student Ages:", student_ages)
print("First Age:", student_ages[0])

# Dictionary operations
student_marks["Isha"] = 72

print("Student Marks:", student_marks)
print("Rahul's Marks:", student_marks["Rahul"])


# ============================================================
# 2. CONDITIONAL STATEMENTS AND LOOPS
# ============================================================

print("\n========== CONDITIONALS AND LOOPS ==========")

for name, marks in student_marks.items():

    if marks >= 90:
        grade = "A+"

    elif marks >= 80:
        grade = "A"

    elif marks >= 70:
        grade = "B"

    elif marks >= 50:
        grade = "C"

    else:
        grade = "Fail"

    print(name, ":", marks, "-", grade)


# While loop
count = 1

print("\nWhile Loop:")

while count <= 5:
    print("Count:", count)
    count += 1


# ============================================================
# 3. USER-DEFINED FUNCTIONS
# ============================================================

print("\n========== USER-DEFINED FUNCTIONS ==========")

def calculate_total(marks):

    total = sum(marks)

    return total


def calculate_average(marks):

    average = sum(marks) / len(marks)

    return average


def check_result(marks):

    if marks >= 40:
        return "Pass"

    else:
        return "Fail"


marks_list = list(student_marks.values())

print("Total Marks:", calculate_total(marks_list))
print("Average Marks:", calculate_average(marks_list))
print("Amit's Result:", check_result(student_marks["Amit"]))


# ============================================================
# 4. FUNCTION WITH MULTIPLE OPERATIONS
# ============================================================

print("\n========== MULTIPLE OPERATIONS FUNCTION ==========")

def student_analysis(marks):

    total = sum(marks)

    average = total / len(marks)

    highest = max(marks)

    lowest = min(marks)

    passed = 0
    failed = 0

    for mark in marks:

        if mark >= 40:
            passed += 1

        else:
            failed += 1

    result = {
        "Total": total,
        "Average": average,
        "Highest": highest,
        "Lowest": lowest,
        "Passed": passed,
        "Failed": failed
    }

    return result


analysis = student_analysis(marks_list)

for key, value in analysis.items():
    print(key, ":", value)


# ============================================================
# 5. NUMPY ARRAY CREATION AND MANIPULATION
# ============================================================

print("\n========== NUMPY ARRAYS ==========")

arr = np.array([10, 20, 30, 40, 50])

print("Original Array:", arr)

print("Zeros:", np.zeros(5))

print("Ones:", np.ones(5))

print("Range:", np.arange(1, 11))

print("Even Numbers:", np.arange(2, 11, 2))

print("Array Shape:", arr.shape)

print("Array Size:", arr.size)

print("Array Dimensions:", arr.ndim)

print("Array Data Type:", arr.dtype)


# ============================================================
# 6. NUMPY INDEXING, SLICING AND RESHAPING
# ============================================================

print("\n========== NUMPY INDEXING AND SLICING ==========")

print("First Element:", arr[0])

print("Last Element:", arr[-1])

print("First Three Elements:", arr[0:3])

print("Every Second Element:", arr[::2])

matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\n2D Array:")
print(matrix)

print("Element at Row 1, Column 2:", matrix[1, 2])

print("First Row:", matrix[0, :])

print("Second Column:", matrix[:, 1])

print("Reshaped Array:")
print(np.arange(1, 10).reshape(3, 3))

print("Flattened Array:", matrix.flatten())

print("Transposed Array:")
print(matrix.T)


# ============================================================
# 7. NUMPY VECTORIZATION AND BROADCASTING
# ============================================================

print("\n========== NUMPY OPERATIONS ==========")

numbers = np.array([10, 20, 30, 40, 50])

print("Addition:", numbers + 5)

print("Subtraction:", numbers - 5)

print("Multiplication:", numbers * 2)

print("Division:", numbers / 2)

print("Square:", numbers ** 2)

print("Mean:", np.mean(numbers))

print("Median:", np.median(numbers))

print("Maximum:", np.max(numbers))

print("Minimum:", np.min(numbers))

print("Sum:", np.sum(numbers))

print("Even Numbers:", numbers[numbers % 2 == 0])

print("Numbers Greater Than 25:", numbers[numbers > 25])

print("Using np.where:", np.where(numbers >= 30, "High", "Low"))

# Broadcasting
values = np.array([10, 20, 30])

print("Broadcasting:", values + 5)

# Logical operations
print("Any Value Greater Than 25:", np.any(numbers > 25))

print("All Values Positive:", np.all(numbers > 0))


# ============================================================
# 8. PANDAS SERIES AND DATAFRAME
# ============================================================

print("\n========== PANDAS SERIES ==========")

series = pd.Series([85, 90, 35, 95, 80])

print(series)

print("First Element:", series[0])

print("Series Mean:", series.mean())

print("Series Maximum:", series.max())


# ============================================================
# 9. CREATE PANDAS DATAFRAME
# ============================================================

print("\n========== PANDAS DATAFRAME ==========")

data = {

    "Student_ID": [1001, 1002, 1003, 1004, 1005],

    "Name": ["Rahul", "Priya", "Amit", "Neha", "Karan"],

    "Age": [21, 22, 20, 21, 23],

    "Subject": ["Python", "Java", "Python", "Java", "C++"],

    "Marks": [85, 90, 35, 95, 80],

    "Attendance": [92, 96, 68, 98, 85]

}

df = pd.DataFrame(data)

print(df)

print("\nFirst Two Rows:")
print(df.head(2))

print("\nLast Two Rows:")
print(df.tail(2))


# ============================================================
# 10. DATAFRAME SELECTION AND FILTERING
# ============================================================

print("\n========== DATAFRAME SELECTION ==========")

print("Name Column:")
print(df["Name"])

print("\nMultiple Columns:")
print(df[["Name", "Marks"]])

print("\nUsing loc:")
print(df.loc[0:2, ["Name", "Marks"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

print("\nStudents With Marks Above 80:")
print(df[df["Marks"] > 80])

print("\nStudents With Marks Above 80 And Attendance Above 90:")
print(df[
    (df["Marks"] > 80) &
    (df["Attendance"] > 90)
])


# ============================================================
# 11. ADD, UPDATE, DROP AND SORT COLUMNS
# ============================================================

print("\n========== DATAFRAME MODIFICATION ==========")

# Add a new column
df["Grade"] = np.where(
    df["Marks"] >= 80, "A", "B"
)

print("After Adding Grade:")
print(df)

# Update a value
df.loc[0, "Marks"] = 88

print("\nAfter Updating Rahul's Marks:")
print(df)

# Sort by marks
print("\nSorted By Marks:")
print(df.sort_values(by="Marks", ascending=False))

# Drop a column
df_without_age = df.drop(columns=["Age"])

print("\nAfter Dropping Age Column:")
print(df_without_age)


# ============================================================
# 12. DATASET INSPECTION
# ============================================================

print("\n========== DATASET INSPECTION ==========")

print("Shape:", df.shape)

print("Rows:", df.shape[0])

print("Columns:", df.shape[1])

print("Column Names:", df.columns.tolist())

print("Data Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()

print("\nSummary Statistics:")
print(df.describe())

print("\nNumerical Columns:")
print(df.select_dtypes(include=np.number))

print("\nCategorical Columns:")
print(df.select_dtypes(include="object"))


# ============================================================
# 13. MISSING VALUES AND DUPLICATE CHECKING
# ============================================================

print("\n========== DATA QUALITY CHECK ==========")

print("Missing Values:")
print(df.isnull().sum())

print("Total Missing Values:")
print(df.isnull().sum().sum())

print("Duplicate Rows:")
print(df.duplicated().sum())

# Example of handling missing values
sample_df = df.copy()

sample_df.loc[0, "Marks"] = np.nan

print("\nBefore Filling Missing Values:")
print(sample_df["Marks"])

sample_df["Marks"] = sample_df["Marks"].fillna(
    sample_df["Marks"].mean()
)

print("\nAfter Filling Missing Values:")
print(sample_df["Marks"])


# ============================================================
# 14. IMPORT CSV AND EXCEL FILES
# ============================================================

print("\n========== FILE IMPORT ==========")

csv_file = "student_data.csv"

if os.path.exists(csv_file):

    csv_df = pd.read_csv(csv_file)

    print("CSV Imported Successfully!")

    print(csv_df.head())

else:

    print("CSV file not found:", csv_file)


excel_file = "student_data.xlsx"

if os.path.exists(excel_file):

    excel_df = pd.read_excel(excel_file)

    print("\nExcel Imported Successfully!")

    print(excel_df.head())

else:

    print("Excel file not found:", excel_file)


# ============================================================
# 15. EXPORT DATA TO CSV AND EXCEL
# ============================================================

print("\n========== FILE EXPORT ==========")

df.to_csv("student_output.csv", index=False)

print("CSV Exported Successfully!")

try:

    df.to_excel("student_output.xlsx", index=False)

    print("Excel Exported Successfully!")

except ImportError:

    print("Install openpyxl to export Excel files.")

except Exception as error:

    print("Excel Export Error:", error)


# ============================================================
# 16. FINAL STUDENT PERFORMANCE REPORT
# ============================================================

print("\n========== FINAL PERFORMANCE REPORT ==========")

print("Total Students:", len(df))

print("Average Marks:", df["Marks"].mean())

print("Highest Marks:", df["Marks"].max())

print("Lowest Marks:", df["Marks"].min())

print("Median Marks:", df["Marks"].median())

print("Total Marks:", df["Marks"].sum())

print("Passed Students:", (df["Marks"] >= 40).sum())

print("Failed Students:", (df["Marks"] < 40).sum())

print("\n========== PROGRAM COMPLETED SUCCESSFULLY ==========")
