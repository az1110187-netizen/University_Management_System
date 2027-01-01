from backend.database import connect_db  # استيراد الاتصال
from backend.security import verify_password  # استيراد التحقق من كلمة المرور


def login_student(student_id, password):  # تسجيل دخول الطالب

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        student = connection.execute(  # البحث عن الطالب
            """
            SELECT * FROM student
            WHERE student_id = ?
            """,
            (student_id,)
        ).fetchone()

        if student and verify_password(password, student["password_hash"]):
            return {"role": "student", "id": student["student_id"]}

        return None  # بيانات الدخول غير صحيحة

    finally:

        connection.close()  # إغلاق الاتصال


def login_manager(username, password):  # تسجيل دخول المدير

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        manager = connection.execute(  # البحث عن المدير
            """
            SELECT * FROM Managers
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

        if manager and verify_password(password, manager["password_hash"]):
            return {"role": "manager", "id": manager["manager_id"]}

        return None  # بيانات الدخول غير صحيحة

    finally:

        connection.close()  # إغلاق الاتصال


def login_doctor(doctor_name, password):

    connection = connect_db()

    try:
        doctors = connection.execute(
            """
            SELECT * FROM Doctors
            WHERE doctor_name = ?
            """,
            (doctor_name,)
        ).fetchall()

        for doctor in doctors:
            if verify_password(password, doctor["password_hash"]):
                return {
                    "role": "doctor",
                    "id": doctor["doctor_id"]
                }

        return None

    finally:
        connection.close()