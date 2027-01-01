from backend.database import connect_db  # استيراد الاتصال بقاعدة البيانات
from backend.security import hash_password  # استيراد دالة تشفير كلمة المرور


def create_doctor(doctor_name, password):  # إنشاء حساب دكتور

    password_hash = hash_password(password)  # تشفير كلمة المرور

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:
        cursor = connection.execute(  # إدخال بيانات الدكتور
            """
            INSERT INTO Doctors (doctor_name, password_hash)
            VALUES (?, ?)
            """,
            (doctor_name, password_hash)
        )

        connection.commit()  # حفظ البيانات

        return cursor.lastrowid  # إرجاع رقم الدكتور الجديد

    except Exception:
        connection.rollback()  # التراجع عند حدوث خطأ
        raise  # إظهار الخطأ

    finally:
        connection.close()  # إغلاق الاتصال


def get_doctor_by_id(doctor_id):  # البحث عن دكتور برقمه

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        return connection.execute(  # تنفيذ البحث
            """
            SELECT doctor_id, doctor_name, username
            FROM Doctors
            WHERE doctor_id = ?
            """,
            (doctor_id,)
        ).fetchone()  # إرجاع سجل واحد

    finally:

        connection.close()  # إغلاق الاتصال


def update_doctor(doctor_id, doctor_name, username):  # تعديل بيانات الدكتور

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        cursor = connection.execute(  # تنفيذ التعديل
            """
            UPDATE Doctors
            SET doctor_name = ?, username = ?
            WHERE doctor_id = ?
            """,
            (doctor_name, username, doctor_id)
        )

        connection.commit()  # حفظ التغييرات

        return cursor.rowcount > 0  # التحقق من وجود سجل تم تعديله

    except Exception:

        connection.rollback()  # التراجع عند حدوث خطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال


def delete_doctor(doctor_id):  # حذف حساب الدكتور

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        cursor = connection.execute(  # تنفيذ الحذف
            "DELETE FROM Doctors WHERE doctor_id = ?",
            (doctor_id,)
        )

        connection.commit()  # حفظ التغييرات

        return cursor.rowcount > 0  # إرجاع حالة الحذف

    except Exception:

        connection.rollback()  # التراجع عند حدوث خطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال