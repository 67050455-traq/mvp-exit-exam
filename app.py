from flask import Flask, g, session, redirect, url_for, render_template
from config import Config
from models.db import get_db, close_db, init_db, seed_db
from models.student import hash_password, find_by_id

from controllers.auth_controller import auth_bp
from controllers.subject_controller import subject_bp
from controllers.student_controller import student_bp

def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    @app.before_request
    def _before():
        # เปิด DB ต่อ request
        get_db()
        # โหลดผู้ใช้ปัจจุบันจาก session (ถ้ามี)
        user_id = session.get("user_id")
        g.current_user = find_by_id(user_id) if user_id else None

    @app.teardown_appcontext
    def _teardown(exception):
        close_db()

    @app.cli.command("init-db")
    def _init_db_cmd():
        init_db()
        print("✅ Database schema created.")

    @app.cli.command("seed-db")
    def _seed_db_cmd():
        seed_db(hash_password)
        print("✅ Seed data inserted.")

    # ใส่ตัวแปรลงทุก template
    @app.context_processor
    def inject_user():
        return {"current_user": getattr(g, "current_user", None)}

    # ลงทะเบียนเส้นทาง
    app.register_blueprint(auth_bp)
    app.register_blueprint(subject_bp)
    app.register_blueprint(student_bp)

    @app.get("/")
    def index():
        # ถ้าล็อกอินแล้ว ส่งไปหน้ารายวิชา
        if g.current_user:
            return redirect(url_for("subject.list_subjects"))
        # ถ้ายังไม่ล็อกอิน แสดงหน้าแรก
        return render_template("home.html") 

    return app
