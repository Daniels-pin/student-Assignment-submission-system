from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str


class TeacherCreate(BaseModel):
    name: str
    email: str

class AssignmentCreate(BaseModel):
    student_name: str
    subject: str
    description: str | None = None

class AssignmentResponse(BaseModel):
    id: int
    subject: str
    description: str | None = None
    file_path: str
    student_name: str

    model_config = {
        "from_attributes": True
    }

class CommentCreate(BaseModel):
    teacher_name: str
    comment: str

class CommentResponse(BaseModel):
    id: int
    teacher_name: str
    comment: str
    assignment_id: int

    model_config = {"from_attributes": True}
