## วิธีรัน ( Windows / Git Bash หรือ PowerShell )

```bash
python -m venv .venv
# เปิดใช้ venv:
# - PowerShell:  . .venv\Scripts\Activate.ps1
# - Git Bash:    source .venv/Scripts/activate

# ติดตั้งตาม requirements
python -m pip install -r requirements.txt

# สร้าง DB เด้อ
python -m flask --app app:create_app init-db

# ใส่ข้อมูล
python -m flask --app app:create_app seed-db

# รันเลยจ้า
python -m flask --app app:create_app run --debug