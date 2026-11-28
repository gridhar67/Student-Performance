import uvicorn
import pickle
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from student import validate_student
app = FastAPI()
# Enable frontend-backend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://student-performance-five.vercel.app",
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
# Load trained ML model
with open("student_performance_model.pkl", "rb") as file:
    model = pickle.load(file)
# Student input structure
class StudentData(BaseModel):
    Gender: str
    AttendanceRate: float
    StudyHoursPerWeek: float
    PreviousGrade: float
# Test API
@app.get("/")
def home():
    return {
        "message": "Student Performance API is running"
    }
# Prediction API
@app.post("/predict")
def predict(data: StudentData):
    print("Received data:", data.dict())
    try:
        student_data = validate_student(data.dict())
        prediction = model.predict(student_data)
        return {
            "Predicted_FinalGrade": float(prediction[0])
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))