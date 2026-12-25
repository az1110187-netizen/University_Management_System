import hashlib 
import hmac  
from backend.database import connect_db 

def verify_password(password, stored_hash): 
    try:  
        salt_hex, hash_hex = stored_hash.split(":") 
        salt = bytes.fromhex(salt_hex)  
        expected_hash = bytes.fromhex(hash_hex) 
    except (ValueError, AttributeError):  
        return False 

    actual_hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 600000) 
    return hmac.compare_digest(actual_hash, expected_hash)  

def login(student_id, password): 
    connection = connect_db() 

    try:  
        student = connection.execute(  
            "SELECT student_id, student_name, password_hash, college, major, phone_number, current_semester FROM Students WHERE student_id = ?",  # تحديد البيانات المطلوبة
            (student_id,) 
        ).fetchone()  

        if student is None:
            return None 

        if not verify_password(password, student["password_hash"]): 
            return None  

        return { 
            "student_id": student["student_id"], 
            "student_name": student["student_name"],  
            "college": student["college"],
            "major": student["major"], 
            "phone_number": student["phone_number"], 
            "current_semester": student["current_semester"]  
        }  

    finally:  
        connection.close() 