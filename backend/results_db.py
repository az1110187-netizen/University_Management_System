from backend.database import connect_db  # استيراد الاتصال


def classify_grade(grade):  # تصنيف الدرجة بالحروف

    if not 0 <= grade <= 100:  # التحقق من نطاق الدرجة
        raise ValueError("Grade must be between 0 and 100")

    if grade >= 95:
        return "A+"
    elif grade >= 90:
        return "A"
    elif grade >= 85:
        return "B+"
    elif grade >= 80:
        return "B"
    elif grade >= 75:
        return "C+"
    elif grade >= 70:
        return "C"
    elif grade >= 65:
        return "D+"
    elif grade >= 60:
        return "D"
    else:
        return "F"


def grade_to_points(grade):  # تحويل الدرجة إلى نقاط من أربعة

    if grade >= 95:
        return 4.0
    elif grade >= 90:
        return 3.75
    elif grade >= 85:
        return 3.5
    elif grade >= 80:
        return 3.0
    elif grade >= 75:
        return 2.5
    elif grade >= 70:
        return 2.0
    elif grade >= 65:
        return 1.5
    elif grade >= 60:
        return 1.0
    else:
        return 0.0


def add_result(doctor_id, student_id, course_id, semester, grade):
    # إضافة درجة الطالب بواسطة الدكتور المسؤول عن المقرر

    if not 0 <= grade <= 100:
        raise ValueError("Grade must be between 0 and 100")

    letter_grade = classify_grade(grade)  # تحديد التقدير بالحروف

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:
        course = connection.execute(
            """
            SELECT course_id
            FROM Courses
            WHERE course_id = ? AND doctor_id = ?
            """,
            (course_id, doctor_id)
        ).fetchone()

        if course is None:
            raise PermissionError("This course is not assigned to this doctor")

        connection.execute(
            """
            INSERT INTO Results
            (student_id, course_id, semester, grade, letter_grade)
            VALUES (?, ?, ?, ?, ?)
            """,
            (student_id, course_id, semester, grade, letter_grade)
        )

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def get_student_results(student_id):  # عرض نتائج طالب

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        return connection.execute(  # جلب النتائج مع أسماء المقررات
            """
            SELECT Results.*, Courses.course_name, Courses.credit_hours,
                   Courses.doctor_id
            FROM Results
            JOIN Courses
            ON Results.course_id = Courses.course_id
            WHERE Results.student_id = ?
            ORDER BY Results.semester
            """,
            (student_id,)
        ).fetchall()

    finally:

        connection.close()  # إغلاق الاتصال


def get_course_results(course_id):  # عرض نتائج مقرر

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        return connection.execute(  # جلب نتائج المقرر
            """
            SELECT Results.*, student.student_name
            FROM Results
            JOIN student
            ON Results.student_id = student.student_id
            WHERE Results.course_id = ?
            """,
            (course_id,)
        ).fetchall()

    finally:

        connection.close()  # إغلاق الاتصال


def update_result(result_id, grade):
    connection = connect_db()

    try:
        # تصنيف الدرجة الجديدة تلقائياً
        letter_grade = classify_grade(grade)

        # تحديث الدرجة والتقدير معاً
        connection.execute(
            """
            UPDATE Results
            SET grade = ?, letter_grade = ?
            WHERE result_id = ?
            """,
            (grade, letter_grade, result_id)
        )

        # حفظ التعديلات
        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def delete_result(result_id):  # حذف نتيجة

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        cursor = connection.execute(  # تنفيذ الحذف
            "DELETE FROM Results WHERE result_id = ?",
            (result_id,)
        )

        connection.commit()  # حفظ التغييرات

        return cursor.rowcount > 0  # إرجاع حالة الحذف

    except Exception:

        connection.rollback()  # التراجع عند الخطأ
        raise  # إظهار الخطأ

    finally:

        connection.close()  # إغلاق الاتصال


def calculate_gpa(results):  # حساب المعدل الموزون من أربعة

    total_points = 0  # مجموع النقاط الموزونة
    total_hours = 0  # مجموع الساعات

    for result in results:  # المرور على نتائج الطالب

        hours = result["credit_hours"]  # قراءة ساعات المقرر

        points = grade_to_points(result["grade"])  # تحويل الدرجة إلى نقاط

        total_points += points * hours  # حساب النقاط الموزونة

        total_hours += hours  # جمع الساعات

    if total_hours == 0:  # منع القسمة على صفر
        return 0.0

    return round(total_points / total_hours, 2)  # إرجاع المعدل


def get_student_gpa(student_id, semester=None):  # حساب معدل الطالب

    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:

        if semester:  # إذا طلبنا معدل فصل محدد

            results = connection.execute(
                """
                SELECT Results.grade, Courses.credit_hours
                FROM Results
                JOIN Courses
                ON Results.course_id = Courses.course_id
                WHERE Results.student_id = ?
                AND Results.semester = ?
                """,
                (student_id, semester)
            ).fetchall()

        else:  # حساب المعدل التراكمي

            results = connection.execute(
                """
                SELECT Results.grade, Courses.credit_hours
                FROM Results
                JOIN Courses
                ON Results.course_id = Courses.course_id
                WHERE Results.student_id = ?
                """,
                (student_id,)
            ).fetchall()

        return calculate_gpa(results)  # حساب المعدل وإرجاعه

    finally:

        connection.close()  # إغلاق الاتصال