from dataclasses import dataclass
from typing import Optional, List
from .db import get_db

@dataclass
class Subject:
    subject_code: str
    name: str
    credits: int
    instructor: str
    prereq_code: Optional[str]
    max_seats: int
    current_enrolled: int

def get_all_available_for_student(student_id: str) -> List[Subject]:
    """
    ดึงรายวิชาที่ยังไม่ได้ลง โดยนักเรียนยังไม่เคยลงมาก่อน
    (ใช้ในหน้าลงทะเบียนเรียน)
    """
    db = get_db()
    rows = db.execute("""
        SELECT s.* FROM Subjects s
        WHERE s.subject_code NOT IN (
          SELECT subject_code FROM Enrollments WHERE student_id = ?
        )
        ORDER BY s.subject_code
    """, (student_id,)).fetchall()
    return [Subject(**dict(r)) for r in rows]

def get_by_code(code: str) -> Optional[Subject]:
    db = get_db()
    row = db.execute("SELECT * FROM Subjects WHERE subject_code = ?", (code,)).fetchone()
    return Subject(**dict(row)) if row else None

def has_capacity(subj: Subject) -> bool:
    """
    กรณี max_seats = -1 หมายถึงไม่จำกัด (ผ่านทันที)
    มิฉะนั้นต้อง current_enrolled < max_seats
    """
    return subj.max_seats == -1 or subj.current_enrolled < subj.max_seats

def increment_enrolled(code: str) -> None:
    db = get_db()
    db.execute("""
        UPDATE Subjects
        SET current_enrolled = current_enrolled + 1
        WHERE subject_code = ?
    """, (code,))
    db.commit()
