# controllers/subject_controller.py
from flask import Blueprint, render_template, g, redirect, url_for, flash, request
from controllers.auth_controller import login_required
from models.subject import get_all_available_for_student, get_by_code, has_capacity, increment_enrolled
from models.enrollment import already_enrolled, has_passed_prereq, enroll

subject_bp = Blueprint("subject", __name__, url_prefix="/subjects")

@subject_bp.get("/")
@login_required
def list_subjects():
    # แสดงรายวิชาที่ "ยังไม่ได้ลง" ของผู้ใช้คนนี้
    subs = get_all_available_for_student(g.current_user.student_id)
    return render_template("subject.html", subjects=subs)

@subject_bp.get("/<code>")
@login_required
def subject_detail(code: str):
    sub = get_by_code(code)
    if not sub:
        flash("ไม่พบรายวิชา", "danger")
        return redirect(url_for("subject.list_subjects"))
    return render_template("subject_detail.html", sub=sub)

@subject_bp.post("/<code>/enroll")
@login_required
def subject_enroll(code: str):
    sub = get_by_code(code)
    if not sub:
        flash("ไม่พบรายวิชา", "danger")
        return redirect(url_for("subject.list_subjects"))

    # (1) อายุ >= 15
    if g.current_user.age_years() < 15:
        flash("อายุต่ำกว่า 15 ปี ไม่สามารถลงทะเบียนได้", "danger")
        return redirect(url_for("subject.subject_detail", code=code))

    # (2) ห้ามลงซ้ำ
    if already_enrolled(g.current_user.student_id, sub.subject_code):
        flash("คุณได้ลงวิชานี้ไปแล้ว", "warning")
        return redirect(url_for("subject.subject_detail", code=code))

    # (3) prereq: ต้องได้เกรดแล้ว
    if not has_passed_prereq(g.current_user.student_id, sub.prereq_code):
        if sub.prereq_code:
            flash(f"ยังไม่ผ่านวิชาบังคับก่อน ({sub.prereq_code})", "danger")
        else:
            flash("เกิดข้อผิดพลาดในการตรวจวิชาบังคับก่อน", "danger")
        return redirect(url_for("subject.subject_detail", code=code))

    # (4) ความจุที่นั่ง
    if not has_capacity(sub):
        flash("วิชานี้เต็มแล้ว ไม่สามารถลงเพิ่มได้", "danger")
        return redirect(url_for("subject.subject_detail", code=code))

    # ผ่านทุกเงื่อนไข → ลงทะเบียน + เพิ่มตัวนับ แล้วกลับโปรไฟล์
    enroll(g.current_user.student_id, sub.subject_code)
    increment_enrolled(sub.subject_code)

    flash(f"ลงทะเบียน {sub.subject_code} สำเร็จ", "success")
    # (5) กลับหน้าประวัตินักเรียน (ตามกติกา)
    return redirect(url_for("student.profile"))
