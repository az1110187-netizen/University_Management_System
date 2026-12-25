
import sqlite3 
from backend.database import connect_db  


def add_course(course_name, doctor_name):  # تعريف دالة إضافة مقرر جديد
    connection = connect_db() 
    try: 
        connection.execute(  
            "INSERT INTO Courses (course_name, doctor_name) VALUES (?, ?)",  
            (course_name, doctor_name)  
        )  
        connection.commit() 
    except sqlite3.IntegrityError:  
        connection.rollback()  
        raise  
    finally:  
        connection.close()  


def get_all_courses():  # تعريف دالة جلب جميع المقررات
    connection = connect_db()  
    try:  
        courses = connection.execute(  
            "SELECT course_id, course_name, doctor_name FROM Courses ORDER BY course_name"  
        ).fetchall()  
        return [dict(row) for row in courses]  
    finally:  
        connection.close()  # إغلاق الاتصال


def get_course_by_id(course_id):  
    connection = connect_db() 
    try:  
        course = connection.execute(  
            "SELECT course_id, course_name, doctor_name FROM Courses WHERE course_id = ?",  
            (course_id,)  
        ).fetchone()  
        return dict(course) if course else None  
    finally:  
        connection.close() 


def update_course(course_id, course_name, doctor_name):  # تعريف دالة تعديل مقرر
    connection = connect_db()  
    try:  
        cursor = connection.execute(  
            "UPDATE Courses SET course_name = ?, doctor_name = ? WHERE course_id = ?",  
            (course_name, doctor_name, course_id)  
        ) 
        connection.commit()  
        return cursor.rowcount > 0  
    finally:  
        connection.close()  


def delete_course(course_id):  # تعريف دالة حذف مقرر
    connection = connect_db() 
    try:  
        cursor = connection.execute(  
            "DELETE FROM Courses WHERE course_id = ?",  
            (course_id,)  
        )  
        connection.commit() 
        return cursor.rowcount > 0  
    finally:  
        connection.close()  
