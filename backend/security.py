import hashlib  # استيراد مكتبة خوارزميات التشفير
import secrets  # استيراد مكتبة إنشاء قيم عشوائية آمنة
import hmac  # استيراد مكتبة المقارنة الآمنة


def hash_password(password):  # دالة تشفير كلمة المرور

    salt = secrets.token_bytes(16)  # إنشاء ملح عشوائي بطول 16 بايت

    password_hash = hashlib.pbkdf2_hmac(  # إنشاء تجزئة آمنة لكلمة المرور
        "sha256",  # استخدام خوارزمية SHA256
        password.encode("utf-8"),  # تحويل كلمة المرور إلى bytes
        salt,  # استخدام الملح العشوائي
        600000  # عدد دورات التشفير
    )

    return salt.hex() + ":" + password_hash.hex()  # حفظ الملح والتجزئة معاً


def verify_password(password, stored_hash):  # دالة التحقق من كلمة المرور

    try:  # محاولة قراءة بيانات كلمة المرور المحفوظة

        salt_hex, hash_hex = stored_hash.split(":")  # فصل الملح عن التجزئة

        salt = bytes.fromhex(salt_hex)  # تحويل الملح من نص إلى bytes

        new_hash = hashlib.pbkdf2_hmac(  # إعادة إنشاء التجزئة
            "sha256",  # استخدام SHA256
            password.encode("utf-8"),  # تحويل كلمة المرور المدخلة
            salt,  # استخدام الملح الأصلي
            600000  # استخدام عدد الدورات نفسه
        )

        return hmac.compare_digest(  # مقارنة آمنة بين التجزئتين
            new_hash.hex(),  # التجزئة الجديدة
            hash_hex  # التجزئة المخزنة
        )

    except (ValueError, AttributeError):  # التعامل مع البيانات غير الصحيحة
        return False  # اعتبار كلمة المرور غير صحيحة