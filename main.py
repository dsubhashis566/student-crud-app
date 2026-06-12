from fastapi import FastAPI, HTTPException, status
from typing import List
from models import Student, StudentUpdate
import database as db
import uvicorn
import uuid

app = FastAPI(
    title="Student CRUD API",
    description="Simple student management system with DynamoDB",
    version="1.0.0"
)

@app.get("/")
def read_root():
    """Health check endpoint"""
    return {"message": "Student CRUD API is running!"}

@app.post("/students", response_model=Student, status_code=status.HTTP_201_CREATED)
def create_student(student: Student):
    """Create a new student"""
    # Auto-generate student_id if not provided
    if not student.student_id:
        student.student_id = str(uuid.uuid4())
    
    # Check if student already exists
    existing = db.get_student(student.student_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student with this ID already exists"
        )
    
    student_dict = student.model_dump()
    db.create_student(student_dict)
    return student

@app.get("/students", response_model=List[Student])
def get_all_students():
    """Get all students"""
    students = db.get_all_students()
    return students

@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: str):
    """Get a student by ID"""
    student = db.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return student

@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: str, student_update: StudentUpdate):
    """Update a student"""
    # Check if student exists
    existing = db.get_student(student_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    # Filter out None values
    updates = {k: v for k, v in student_update.model_dump().items() if v is not None}
    
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update"
        )
    
    updated_student = db.update_student(student_id, updates)
    return updated_student

@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: str):
    """Delete a student"""
    student = db.get_student(student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    db.delete_student(student_id)
    return None

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)
