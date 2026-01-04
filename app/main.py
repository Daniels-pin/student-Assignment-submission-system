from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import engine, SessionLocal
from . import models, schemas, crud
from fastapi import File, Form, UploadFile, HTTPException
from typing import List
from .schemas import AssignmentResponse

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Assignment Submission System")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/students/")
def register_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


@app.post("/teachers/")
def register_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(get_db)):
    return crud.create_teacher(db, teacher)

@app.post("/assignments/")
def submit_assignment(
    student_name: str = Form(...),
    subject: str = Form(...),
    description: str = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    try:
        from schemas import AssignmentCreate
        assignment_data = AssignmentCreate(
            student_name=student_name,
            subject=subject,
            description=description
        )
        new_assignment = crud.create_assignment(db, assignment_data, file)
        return {
            "message": "Assignment submitted successfully",
            "assignment_id": new_assignment.id,
            "file_path": new_assignment.file_path
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.get("/assignments/", response_model=List[AssignmentResponse])
def list_all_assignments(db: Session = Depends(get_db)):
    """
    List all submitted assignments.
    """
    return crud.get_all_assignments(db)


@app.get("/students/{student_name}/assignments/", response_model=List[AssignmentResponse])
def list_student_assignments(student_name: str, db: Session = Depends(get_db)):
    """
    List all assignments submitted by a specific student.
    """
    assignments = crud.get_assignments_by_student(db, student_name)
    if not assignments:
        return []
    return assignments

from fastapi import Form

@app.post("/assignments/{assignment_id}/comment", response_model=schemas.CommentResponse)
def post_comment(
    assignment_id: int,
    teacher_name: str = Form(...),
    comment: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    Teacher adds a comment to an assignment.
    """
    from schemas import CommentCreate
    try:
        comment_data = CommentCreate(teacher_name=teacher_name, comment=comment)
        new_comment = crud.add_comment(db, assignment_id, comment_data)
        return new_comment
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
