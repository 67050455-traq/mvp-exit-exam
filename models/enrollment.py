from typing import Optional, List, Tuple
from .db import get_db

def already_enrolled(student_id: str, subject_code: str) -> bool:
    db = get_db()
    row = db.execute("""
        SELECT 1 FROM Enrollments
        WHERE student_id = ? AND subject_code = ?
        LIMIT 1
    """, (student_id, subject_code)).fetchone()
    return row is not None

def has_passed_prereq(student_id: str, prereq_code: Optional[str]) -> bool:
    """
    เงื่อนไขจากโจทย์:
    - ถ้าวิชามี prereq → นักเรียนต้อง "ได้เกรดแล้ว" (ไม่ใช่แค่ลง)
    - เราถือว่าได้เกรดก็ต่อเมื่อ grade ไม่เป็น NULL (F ก็ถือว่า 'ได้เกรดแล้ว' ตามตัวอักษรข้อสอบ)
      ถ้าต้องการบังคับ 'ผ่าน' จริง ๆ สามารถเปลี่ยนเงื่อนไขให้ไม่รวม F ได้
    """
    if not prereq_code:
        return True
    db = get_db()
    row = db.execute("""
        SELECT grade FROM Enrollments
        WHERE student_id = ? AND subject_code = ? AND grade IS NOT NULL
        LIMIT 1
    """, (student_id, prereq_code)).fetchone()
    return row is not None

def enroll(student_id: str, subject_code: str) -> None:
    db = get_db()
    db.execute("""
        INSERT INTO Enrollments (student_id, subject_code, grade)
        VALUES (?, ?, NULL)
    """, (student_id, subject_code))
    db.commit()

def list_student_enrollments(student_id: str) -> List[Tuple]:
    """
    ใช้แสดงในหน้าโปรไฟล์นักเรียน: รายวิชาที่ลงแล้ว + เกรด (ถ้ามี)
    """
    db = get_db()
    rows = db.execute("""
        SELECT e.subject_code, s.name, e.grade
        FROM Enrollments e
        JOIN Subjects s ON s.subject_code = e.subject_code
        WHERE e.student_id = ?
        ORDER BY e.subject_code
    """, (student_id,)).fetchall()
    return [tuple(r) for r in rows]
