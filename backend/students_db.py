import sqlite3  # مكتبة التعامل مع SQLite
import secrets  # إنشاء Salt عشوائي
import hashlib  # تشفير كلمات المرور
from backend.database import connect_db  # استيراد دالة الاتصال بقاعدة البيانات


def hash_password(password):  # تشفير كلمة المرور
    salt = secrets.token_bytes(16)  # إنشاء Salt عشوائي
    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )  # اشتقاق قيمة مشفرة باستخدام PBKDF2
    return f"{salt.hex()}:{hashed.hex()}"  # إرجاع Salt مع Hash


def create_student(student_id, student_name, password, major, phone_number, current_semester, college=None):
    password_hash = hash_password(password)  # تشفير كلمة المرور

    connection = connect_db()  # فتح الاتصال بقاعدة البيانات

    try:
        connection.execute(
            """
            INSERT INTO student
            (student_id, student_name, password_hash, college, major, phone_number, current_semester)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                student_id,
                student_name,
                password_hash,
                college,
                major,
                phone_number,
                current_semester
            )
        )  # إضافة الطالب إلى قاعدة البيانات

        connection.commit()  # حفظ التغييرات

    except sqlite3.IntegrityError:
        connection.rollback()  # التراجع عند وجود مخالفة للقيود
        raise  # إعادة إظهار الخطأ

    finally:
        connection.close()  # إغلاق الاتصال


def get_student(student_id):  # جلب بيانات طالب محدد
    connection = connect_db()

    try:
        student = connection.execute(
            """
            SELECT student_id, student_name, college, major,
                   phone_number, current_semester
            FROM student
            WHERE student_id = ?
            """,
            (student_id,)
        ).fetchone()

        return dict(student) if student else None  # إرجاع بيانات الطالب

    finally:
        connection.close()


def update_student(student_id, student_name, college, major, phone_number, current_semester):
    connection = connect_db()

    try:
        cursor = connection.execute(
            """
            UPDATE student
            SET student_name = ?, college = ?, major = ?,
                phone_number = ?, current_semester = ?
            WHERE student_id = ?
            """,
            (
                student_name,
                college,
                major,
                phone_number,
                current_semester,
                student_id
            )
        )

        connection.commit()
        return cursor.rowcount > 0  # التحقق من نجاح التعديل

    finally:
        connection.close()


def delete_student(student_id):  # حذف حساب طالب
    connection = connect_db()

    try:
        cursor = connection.execute(
            "DELETE FROM student WHERE student_id = ?",
            (student_id,)
        )

        connection.commit()
        return cursor.rowcount > 0  # التحقق من نجاح الحذف

    except sqlite3.IntegrityError:
        connection.rollback()  # منع الحذف إذا كانت هناك نتائج مرتبطة
        raise

    finally:
        connection.close()