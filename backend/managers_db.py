from backend.database import connect_db  # استيراد الاتصال
from backend.security import hash_password  # استيراد التشفير


def create_manager(username, password):  # إنشاء حساب مدير

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        password_hash = hash_password(password)  # تشفير كلمة المرور

        connection.execute(  # إضافة المدير
            """
            INSERT INTO Managers (username, password_hash)
            VALUES (?, ?)
            """,
            (username, password_hash)
        )

        connection.commit()  # حفظ التغييرات

        return True  # نجاح العملية

    except Exception:

        connection.rollback()  # التراجع عن التغييرات
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال


def get_all_managers():  # عرض المديرين

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        return connection.execute(  # تنفيذ الاستعلام
            """
            SELECT manager_id, username
            FROM Managers
            """
        ).fetchall()  # إرجاع جميع المديرين

    finally:

        connection.close()  # إغلاق الاتصال


def delete_manager(manager_id):  # حذف حساب مدير

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        cursor = connection.execute(  # تنفيذ الحذف
            "DELETE FROM Managers WHERE manager_id = ?",
            (manager_id,)
        )

        connection.commit()  # حفظ التغييرات

        return cursor.rowcount > 0  # التحقق من نجاح الحذف

    except Exception:

        connection.rollback()  # التراجع عند الخطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال