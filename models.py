from pydantic import BaseModel, Field
from typing import Optional

class Student(BaseModel):
    student_id: Optional[str] = Field(None, description="Unique student identifier (auto-generated if not provided)")
    name: str = Field(..., description="Student name")
    email: str = Field(..., description="Student email")
    age: int = Field(..., ge=1, le=150, description="Student age")
    major: Optional[str] = Field(None, description="Student major")

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = Field(None, ge=1, le=150)
    major: Optional[str] = None
