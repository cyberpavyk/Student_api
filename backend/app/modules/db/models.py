from datetime import date
from typing import Optional

from sqlalchemy import (
    CheckConstraint,
    Column,
    Date,
    ForeignKey,
    SmallInteger,
    String,
    Table,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship, configure_mappers

from .mixins import TimestampMixin, PersonMixin, SoftDeleteMixin
from ..enums.db import StudentStatus, ProfessorStatus
from .database import Base

# Student subjects table
student_subject = Table(
    "student_subject",
    Base.metadata,
    Column(
        "student_id", ForeignKey("students.id", ondelete="CASCADE"), primary_key=True
    ),
    Column(
        "subject_id", ForeignKey("subjects.id", ondelete="CASCADE"), primary_key=True
    ),
)


class Student(TimestampMixin, SoftDeleteMixin, PersonMixin, Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)

    status: Mapped[StudentStatus]
    group_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("groups.id", ondelete="SET NULL"), index=True
    )

    group: Mapped[Optional["Group"]] = relationship(
        back_populates="students", lazy="raise"
    )
    subjects: Mapped[list["Subject"]] = relationship(
        secondary=student_subject,
        back_populates="students",
        lazy="raise",
        passive_deletes=True,
    )
    grades: Mapped[list["Grade"]] = relationship(
        back_populates="student", lazy="raise", passive_deletes=True
    )

    def __repr__(self) -> str:
        return f"Student(id={self.id}, username={self.username!r})"


class Group(TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "groups"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(64), unique=True)
    faculty_id: Mapped[int] = mapped_column(ForeignKey("faculties.id"), index=True)
    faculty: Mapped["Faculty"] = relationship(
        back_populates="groups",
        lazy="raise",
    )
    students: Mapped[list["Student"]] = relationship(
        back_populates="group", lazy="raise", passive_deletes=True
    )


class Professor(PersonMixin, TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "professors"

    id: Mapped[int] = mapped_column(primary_key=True)

    subjects: Mapped[list["Subject"]] = relationship(
        back_populates="professor", lazy="raise"
    )
    status: Mapped[ProfessorStatus]


class Faculty(TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "faculties"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(128), unique=True)
    groups: Mapped[list["Group"]] = relationship(back_populates="faculty", lazy="raise")


class Subject(TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "subjects"

    __table_args__ = (CheckConstraint("hours_per_semester > 0", name="hours_positive"),)

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(256), unique=True)
    hours_per_semester: Mapped[int]

    professor_id: Mapped[int] = mapped_column(ForeignKey("professors.id"), index=True)
    professor: Mapped["Professor"] = relationship(back_populates="subjects")
    students: Mapped[list["Student"]] = relationship(
        secondary=student_subject,
        back_populates="subjects",
        lazy="raise",
        passive_deletes=True,
    )

    grades: Mapped[list["Grade"]] = relationship(
        back_populates="subject", lazy="raise", passive_deletes=True
    )


class Grade(TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "grades"
    __table_args__ = (CheckConstraint("value BETWEEN 1 AND 5", name="value_range"),)

    id: Mapped[int] = mapped_column(primary_key=True)

    value: Mapped[int] = mapped_column(SmallInteger)
    graded_at: Mapped[date] = mapped_column(Date, default=func.current_date())
    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id", ondelete="CASCADE"), index=True
    )
    subject_id: Mapped[int] = mapped_column(
        ForeignKey("subjects.id", ondelete="CASCADE"), index=True
    )

    student: Mapped["Student"] = relationship(back_populates="grades", lazy="raise")
    subject: Mapped["Subject"] = relationship(back_populates="grades", lazy="raise")


configure_mappers()
