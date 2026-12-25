import hashlib 
import hmac  
from backend.database import connect_db  


def verify_password(password, stored_hash):  
    try:
        salt_hex, hash_hex = stored_hash.split(":")  
        salt = bytes.fromhex(salt_hex)  
        expected_hash = bytes.fromhex(hash_hex)  # تحويل التجزئة إلى bytes

    except (ValueError, AttributeError):
        return False  # رفض البيانات غير الصحيحة

    actual_hash = hashlib.pbkdf2_hmac(  # حساب التجزئة لكلمة المرور المدخلة
        "sha256", password.encode("utf-8"), salt, 600000
    )

    return hmac.compare_digest(actual_hash, expected_hash)  # مقارنة آمنة


def admin_login(username, password):  # تسجيل دخول الأدمن
    connection = connect_db()  # الاتصال بقاعدة البيانات

    try:
        admin = connection.execute(  # البحث عن حساب الأدمن
            """
            SELECT admin_id, username, password_hash
            FROM Admins
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

        if admin is None:  # التحقق من وجود الحساب
            return None

        if not verify_password(password, admin["password_hash"]):  # التحقق من كلمة المرور
            return None

        return {  # إرجاع بيانات الأدمن دون كلمة المرور
            "admin_id": admin["admin_id"],
            "username": admin["username"]
        }

    finally:
        connection.close()  # إغلاق الاتصال