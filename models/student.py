from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional
from werkzeug.security import check_password_hash, generate_password_hash
from .db import get_db

@dataclass
class Student:
    student_id: str
    title: str
    first_name: str
    last_name: str
    dob: str
    school: str
    email: str
    password_hash: str
    is_admin: int

    @property
    def full_name(self) -> str:
        return f"{self.title} {self.first_name} {self.last_name}".strip()

    def age_years(self) -> int:
        # dob เก็บเป็น "YYYY-MM-DD"
        y, m, d = map(int, self.dob.split("-"))
        born = date(y, m, d)
        today = date.today()
        return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def find_by_email(email: str) -> Optional[Student]:
    db = get_db()
    row = db.execute("SELECT * FROM Students WHERE email = ?", (email,)).fetchone()
    if not row: return None
    return Student(**dict(row))

def find_by_id(student_id: str) -> Optional[Student]:
    db = get_db()
    row = db.execute("SELECT * FROM Students WHERE student_id = ?", (student_id,)).fetchone()
    if not row: return None
    return Student(**dict(row))

def verify_password(password_hash: str, raw_password: str) -> bool:
    return check_password_hash(password_hash, raw_password)

def hash_password(raw_password: str) -> str:
    return generate_password_hash(raw_password)
