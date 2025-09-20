PRAGMA foreign_keys = ON;

-- Students: รหัส 8 หลัก ขึ้นต้นด้วย 69, อายุตรวจในฝั่งแอปตอนลงทะเบียน
CREATE TABLE IF NOT EXISTS Students (
  student_id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  first_name TEXT NOT NULL,
  last_name TEXT NOT NULL,
  dob TEXT NOT NULL, -- เก็บเป็น YYYY-MM-DD
  school TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,-- เก็บรหัสผ่าน hash
  is_admin INTEGER NOT NULL DEFAULT 0 CHECK(is_admin IN (0,1)),
  CHECK (length(student_id)=8 AND substr(student_id,1,2)='69')
);

-- Subjects: โค้ด 8 หลัก เริ่มต้น 0550... (วิชาคณะ) หรือ 9069... (วิชาทั่วไป),
-- credits > 0, max_seats > 0 หรือ -1 (ไม่จำกัด), current_enrolled >= 0
CREATE TABLE IF NOT EXISTS Subjects (
  subject_code TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  credits INTEGER NOT NULL CHECK (credits > 0),
  instructor TEXT NOT NULL,
  prereq_code TEXT,-- อาจว่าง (ไม่มีวิชาบังคับก่อน)
  max_seats INTEGER NOT NULL CHECK (max_seats = -1 OR max_seats > 0),
  current_enrolled INTEGER NOT NULL DEFAULT 0 CHECK (current_enrolled >= 0),
  CHECK (length(subject_code)=8 AND (
    substr(subject_code,1,4)='9069' OR substr(subject_code,1,4)='0550'
    OR substr(subject_code,1,5)='0550'-- เผื่อกรณีระบุ 0550xxxxx
  ))
);

-- Enrollments: การลงทะเบียน + เกรด (ถ้าเรียนจบแล้ว)
CREATE TABLE IF NOT EXISTS Enrollments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id TEXT NOT NULL,
  subject_code TEXT NOT NULL,
  grade TEXT CHECK (grade IN ('A','B+','B','C+','C','D+','D','F')),
  UNIQUE(student_id, subject_code),
  FOREIGN KEY(student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
  FOREIGN KEY(subject_code) REFERENCES Subjects(subject_code) ON DELETE CASCADE
);
