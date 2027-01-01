from backend.database import connect_db  # استيراد الاتصال


def add_course(course_name, doctor_id, credit_hours):  # إضافة مقرر

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        connection.execute(  # إضافة بيانات المقرر
            """
            INSERT INTO Courses
            (course_name, doctor_id, credit_hours)
            VALUES (?, ?, ?)
            """,
            (course_name, doctor_id, credit_hours)
        )

        connection.commit()  # حفظ التغييرات

        return True  # نجاح الإضافة

    except Exception:

        connection.rollback()  # التراجع عند الخطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال


def get_all_courses():  # عرض جميع المقررات

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        return connection.execute(  # جلب المقررات مع أسماء الدكاترة
            """
            SELECT Courses.*, Doctors.doctor_name
            FROM Courses
            JOIN Doctors
            ON Courses.doctor_id = Doctors.doctor_id
            """
        ).fetchall()

    finally:

        connection.close()  # إغلاق الاتصال


def get_course_by_id(course_id):  # البحث عن مقرر

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        return connection.execute(  # البحث عن المقرر
            """
            SELECT Courses.*, Doctors.doctor_name
            FROM Courses
            JOIN Doctors
            ON Courses.doctor_id = Doctors.doctor_id
            WHERE Courses.course_id = ?
            """,
            (course_id,)
        ).fetchone()

    finally:

        connection.close()  # إغلاق الاتصال


def update_course(course_id, course_name, doctor_id, credit_hours):  # تعديل مقرر

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        cursor = connection.execute(  # تنفيذ التعديل
            """
            UPDATE Courses
            SET course_name = ?, doctor_id = ?, credit_hours = ?
            WHERE course_id = ?
            """,
            (course_name, doctor_id, credit_hours, course_id)
        )

        connection.commit()  # حفظ التغييرات

        return cursor.rowcount > 0  # التحقق من التعديل

    except Exception:

        connection.rollback()  # التراجع عند الخطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال


def delete_course(course_id):  # حذف مقرر

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        cursor = connection.execute(  # تنفيذ الحذف
            "DELETE FROM Courses WHERE course_id = ?",
            (course_id,)
        )

        connection.commit()  # حفظ التغييرات

        return cursor.rowcount > 0  # إرجاع حالة الحذف

    except Exception:

        connection.rollback()  # التراجع عند الخطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال