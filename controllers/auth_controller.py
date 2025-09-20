# controllers/auth_controller.py
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, g
from functools import wraps
from models.student import find_by_email, verify_password

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

def login_required(view):
    """Decorator บังคับให้ต้องล็อกอินก่อนถึงเข้าได้"""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("กรุณาเข้าสู่ระบบก่อน", "warning")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped

def admin_required(view):
    """(มีไว้เผื่อใช้) เฉพาะแอดมิน"""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("กรุณาเข้าสู่ระบบก่อน", "warning")
            return redirect(url_for("auth.login"))
        if not session.get("is_admin"):
            flash("ต้องเป็นแอดมินเท่านั้น", "danger")
            return redirect(url_for("subject.list_subjects"))
        return view(*args, **kwargs)
    return wrapped

@auth_bp.get("/login")
def login():
    # ถ้าล็อกอินแล้วส่งไปหน้า subjects
    if g.get("current_user"):
        return redirect(url_for("subject.list_subjects"))
    return render_template("login.html")

@auth_bp.post("/login")
def login_post():
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    user = find_by_email(email)
    if not user or not verify_password(user.password_hash, password):
        flash("อีเมลหรือรหัสผ่านไม่ถูกต้อง", "danger")
        return redirect(url_for("auth.login"))

    # เก็บสถานะลง session
    session["user_id"] = user.student_id
    session["is_admin"] = bool(user.is_admin)
    flash(f"ยินดีต้อนรับ {user.full_name}", "success")
    # ไปหน้า subjects
    return redirect(url_for("subject.list_subjects"))

@auth_bp.get("/logout")
def logout():
    session.clear()
    flash("ออกจากระบบแล้ว", "info")
    return redirect(url_for("auth.login"))
