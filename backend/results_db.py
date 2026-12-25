import sqlite3 
from backend.database import connect_db  


def add_result(student_id, course_id, semester, grade, semester_gpa, cumulative_gpa):  # تعريف دالة إضافة نتيجة
    connection = connect_db()  
    try: 
        connection.execute(  # تنفيذ أمر إضافة النتيجة
            """INSERT INTO Results (student_id, course_id, semester, grade, semester_gpa, cumulative_gpa) VALUES (?, ?, ?, ?, ?, ?)""",  # تحديد أعمدة الإدخال
            (student_id, course_id, semester, grade, semester_gpa, cumulative_gpa)  # تمرير القيم بأمان
        ) 
        connection.commit() 
    except sqlite3.IntegrityError:  
        connection.rollback()  
        raise 
    finally: 
        connection.close()  


def get_student_results(student_id):  # تعريف دالة عرض نتائج الطالب
    connection = connect_db() 
    try:  
        results = connection.execute(  
            """SELECT Courses.course_name, Courses.doctor_name, Results.semester, Results.grade, Results.semester_gpa, Results.cumulative_gpa FROM Results JOIN Courses ON Results.course_id = Courses.course_id WHERE Results.student_id = ? ORDER BY Results.semester""",  # ربط النتائج بالمقررات
            (student_id,)  
        ).fetchall() 
        return [dict(row) for row in results]  
    finally:  
        connection.close() 


def get_course_results(course_id):  # تعريف دالة عرض نتائج مقرر
    connection = connect_db() 
    try: 
        results = connection.execute(  
            """SELECT Students.student_id, Students.student_name, Results.semester, Results.grade, Results.semester_gpa, Results.cumulative_gpa FROM Results JOIN Students ON Results.student_id = Students.student_id WHERE Results.course_id = ? ORDER BY Students.student_name""",  
            (course_id,)  # تمرير رقم المقرر
        ).fetchall()  # جلب جميع النتائج
        return [dict(row) for row in results] 
    finally:  # تنفيذ الإغلاق دائماً
        connection.close()  # إغلاق الاتصال


def get_student_gpa(student_id):  # تعريف دالة جلب معدلات الطالب
    connection = connect_db() 
    try: 
        results = connection.execute(  # تنفيذ استعلام جلب المعدلات
            """SELECT semester, semester_gpa, cumulative_gpa FROM Results WHERE student_id = ? ORDER BY semester""",  
            (student_id,)  # تمرير الرقم الجامعي
        ).fetchall()  # جلب جميع السجلات
        return [dict(row) for row in results]  
    finally:  
        connection.close()  


def update_result(result_id, grade, semester_gpa, cumulative_gpa):  # تعريف دالة تعديل نتيجة
    connection = connect_db()  
    try:  
        cursor = connection.execute(  
            """UPDATE Results SET grade = ?, semester_gpa = ?, cumulative_gpa = ? WHERE result_id = ?""",  
            (grade, semester_gpa, cumulative_gpa, result_id)  
        )  
        connection.commit()  
        return cursor.rowcount > 0  
    finally: 
        connection.close()  


def delete_result(result_id):  # تعريف دالة حذف نتيجة
    connection = connect_db()  
    try: 
        cursor = connection.execute( 
            "DELETE FROM Results WHERE result_id = ?",  
            (result_id,) 
        )  
        connection.commit() 
        return cursor.rowcount > 0  
    finally:  
        connection.close()  