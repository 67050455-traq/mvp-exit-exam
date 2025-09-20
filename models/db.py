import sqlite3
from typing import Callable, Any
from flask import g, current_app

def get_db() -> sqlite3.Connection:
    """
    คืน connection ของ SQLite ต่อ request
    ใช้ row_factory = sqlite3.Row เพื่อเข้าถึงคอลัมน์แบบชื่อ
    """
    if "db_conn" not in g:
        conn = sqlite3.connect(current_app.config["DATABASE_PATH"])
        conn.row_factory = sqlite3.Row
        g.db_conn = conn
    return g.db_conn

def close_db(e=None) -> None:
    """
    ปิด connection เมื่อจบ request
    """
    conn = g.pop("db_conn", None)
    if conn is not None:
        conn.close()

def init_db() -> None:
    """
    รันสคริปต์ create_tables.sql เพื่อสร้าง schema
    """
    conn = get_db()
    with current_app.open_resource("db/create_tables.sql") as f:
        conn.executescript(f.read().decode("utf-8"))
    conn.commit()

def seed_db(hash_password: Callable[[str], str]) -> None:
    """
    เติมข้อมูลตัวอย่าง:
    - แทนที่ <HASHED> ใน seed_data.sql ด้วย hash_password("รหัสที่กำหนด")
    - เพื่อความง่าย เราตั้งรหัสผ่านเริ่มต้นของทุกคน = '123456'
    """
    conn = get_db()
    with current_app.open_resource("db/seed_data.sql") as f:
        sql = f.read().decode("utf-8")
    sql = sql.replace("<HASHED>", hash_password("123456"))
    conn.executescript(sql)
    conn.commit()
