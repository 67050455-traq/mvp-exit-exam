# controllers/student_controller.py
from flask import Blueprint, render_template, g
from controllers.auth_controller import login_required
from models.enrollment import list_student_enrollments

student_bp = Blueprint("student", __name__, url_prefix="/me")

@student_bp.get("/")
@login_required
def profile():
    # g.current_user ถูกตั้งใน app.before_request
    enrolls = list_student_enrollments(g.current_user.student_id)
    return render_template("student_profile.html", enrollments=enrolls)
