import pandas as pd
def validate_student(data):
    required_columns =[
        "Gender",
        "AttendanceRate",
        "StudyHoursPerWeek",
        "PreviousGrade"
    ]
    
    # Check missing columns
    for column in required_columns:
        if column not in data:
            raise ValueError(f"Missing field: {column}")
    # Create DataFrame
    df = pd.DataFrame([data])
    # Check missing values
    if df[required_columns].isnull().any().any():
        raise ValueError("Missing student information")
    # Validate attendance
    if not 0 <= data["AttendanceRate"] <= 100:
        raise ValueError("Attendance must be between 0 and 100")
    # Validate study hours
    if data["StudyHoursPerWeek"] < 0:
        raise ValueError("Study hours cannot be negative")
    # Validate previous grade
    if not 0 <= data["PreviousGrade"] <= 100:
        raise ValueError("Previous grade must be between 0 and 100")
    return df[required_columns]