import sqlite3  
import secrets  
import hashlib 
from backend.database import connect_db 

def hash_password(password):  
    salt = secrets.token_bytes(16) 
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 600000)  
    return f"{salt.hex()}:{hashed.hex()}"  

def create_student(student_id, student_name, password, college, major, phone_number, current_semester):  
    password_hash = hash_password(password)  

    connection = connect_db()  

    try:  
        connection.execute(  
            "INSERT INTO Students (student_id, student_name, password_hash, college, major, phone_number, current_semester) VALUES (?, ?, ?, ?, ?, ?, ?)",  # تحديد الأعمدة والقيم المطلوبة
            (student_id, student_name, password_hash, college, major, phone_number, current_semester)  
        ) 
        connection.commit() 

    except sqlite3.IntegrityError:  
        connection.rollback()  
        raise 

    finally: 
        connection.close() 
        