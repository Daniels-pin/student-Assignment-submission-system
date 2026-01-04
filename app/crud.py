import os
from fastapi import UploadFile
from sqlalchemy.orm import Session
from . import models, schemas
from typing import List
from .schemas import CommentCreate, StudentCreate





def create_student(db: Session, student: StudentCreate):
    existing = db.query(models.Student).filter(models.Student.name == student.name).first()
    if existing:
        return existing  # or raise HTTPException(status_code=400, detail="Student already exists")
    db_student = models.Student(name=student.name, email=student.email)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student



def create_teacher(db: Session, teacher: schemas.TeacherCreate):
    new_teacher = models.Teacher(
        name=teacher.name,
        email=teacher.email
    )
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher

UPLOAD_DIR = "app/uploads"

# Making sure the upload directory exists
os.makedirs(UPLOAD_DIR, exist_ok=True)


def create_assignment(db: Session, assignment: schemas.AssignmentCreate, file: UploadFile):
    # Find the student by name
    student = db.query(models.Student).filter(models.Student.name == assignment.student_name).first()
    if not student:
        raise ValueError("Student not found")

    # Save the uploaded file
    file_location = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_location, "wb") as f:
        f.write(file.file.read())

    # Create assignment record
    new_assignment = models.Assignment(
        subject=assignment.subject,
        description=assignment.description,
        file_path=file_location,
        student_id=student.id
    )
    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)
    return new_assignment

from typing import List
from sqlalchemy.orm import Session
from . import models

def get_all_assignments(db: Session) -> List[dict]:
    assignments = db.query(models.Assignment).all()
    result = []
    for a in assignments:
        result.append({
            "id": a.id,
            "subject": a.subject,
            "description": a.description,
            "file_path": a.file_path,
            "student_name": a.student.name
        })
    return result

def get_assignments_by_student(db: Session, student_name: str) -> List[dict]:
    student = db.query(models.Student).filter(models.Student.name == student_name).first()
    if not student:
        return []
    result = []
    for a in student.assignments:
        result.append({
            "id": a.id,
            "subject": a.subject,
            "description": a.description,
            "file_path": a.file_path,
            "student_name": student.name
        })
    return result

def add_comment(db: Session, assignment_id: int, comment_data: CommentCreate):
    # Find teacher
    teacher = db.query(models.Teacher).filter(models.Teacher.name == comment_data.teacher_name).first()
    if not teacher:
        raise ValueError("Teacher not found")

    # Find assignment
    assignment = db.query(models.Assignment).filter(models.Assignment.id == assignment_id).first()
    if not assignment:
        raise ValueError("Assignment not found")

    # Create comment
    new_comment = models.Comment(
        comment_text=comment_data.comment,
        assignment_id=assignment.id,
        teacher_id=teacher.id
    )
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment

