from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    assignments = relationship("Assignment", back_populates="student")  # link to assignments


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    


class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, nullable=False)
    description = Column(String, nullable=True)
    file_path = Column(String, nullable=False)

    student_id = Column(Integer, ForeignKey("students.id"))
    student = relationship("Student", back_populates="assignments")

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    comment_text = Column(String, nullable=False)

    assignment_id = Column(Integer, ForeignKey("assignments.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))

    assignment = relationship("Assignment", back_populates="comments")
    teacher = relationship("Teacher", back_populates="comments")


# Update relationships
Assignment.comments = relationship("Comment", back_populates="assignment", cascade="all, delete-orphan")
Teacher.comments = relationship("Comment", back_populates="teacher", cascade="all, delete-orphan")
